"""Read-only metadata fetches from the authorized, frozen CKAN catalog."""

from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import HTTPRedirectHandler, Request, build_opener


from cdke.request_deadline import time_left


BASE = "https://datos.gob.ar/api/3/action/package_show?"
MAX_BODY_BYTES = 16 * 1024 * 1024
LICENSE = "Creative Commons Attribution 4.0"
SNAPSHOT_FIELDS = (
    "id", "name", "title", "private", "state", "license_id", "license_title",
    "metadata_modified", "dataset_publisher_name", "dataset_accrualPeriodicity", "notes",
)


class SourceUnavailable(RuntimeError):
    """CKAN failed to return reliable metadata."""


class SourceNotFound(ValueError):
    """The frozen source inventory or CKAN reported absence."""


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, request, fp, code, msg, headers, newurl):
        raise SourceUnavailable("CKAN redirect is not authorized")


def package_url(name: str) -> str:
    return BASE + urlencode({"id": name})


def _reports_absence(payload) -> bool:
    if not isinstance(payload, dict) or payload.get("success") is not False:
        return False
    detail = payload.get("error")
    return isinstance(detail, dict) and detail.get("__type") == "Not Found Error"


def read_ckan(url: str, timeout_s: float) -> bytes:
    if not url.startswith(BASE):
        raise ValueError("CKAN source URL is outside the authorized endpoint")
    request = Request(url, headers={"User-Agent": "CDKE-source-snapshot/1.0"}, method="GET")
    try:
        with build_opener(NoRedirect()).open(request, timeout=timeout_s) as response:
            if response.status != 200:
                raise SourceUnavailable(f"CKAN HTTP {response.status}")
            raw = response.read(MAX_BODY_BYTES + 1)
    except HTTPError as error:
        with error:
            if error.code == 404:
                try:
                    payload = json.loads(error.read(64 * 1024))
                except (ValueError, UnicodeError):
                    payload = None
                if _reports_absence(payload):
                    raise SourceNotFound("CKAN package does not exist") from error
            raise SourceUnavailable(f"CKAN HTTP {error.code}") from error
    if len(raw) > MAX_BODY_BYTES:
        raise SourceUnavailable("CKAN metadata response exceeds 16 MiB")
    return raw


def canonical_bytes(record: dict[str, object]) -> bytes:
    return (json.dumps(record, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n").encode()


class CkanClient:
    def __init__(self, catalog, *, fetch_bytes=read_ckan, now=None):
        if not catalog or any(not isinstance(row.get(f), str) or not row[f] for row in catalog for f in ("id", "name", "title")):
            raise ValueError("Frozen catalog is empty or has incomplete identities")
        if any(len({row[f] for row in catalog}) != len(catalog) for f in ("id", "name")):
            raise ValueError("Frozen catalog has duplicate identities")
        self.catalog = {row["name"]: row for row in catalog}
        self.fetch_bytes = fetch_bytes
        self.now = now or (lambda: datetime.now(timezone.utc).isoformat())

    def fetch(self, name: str) -> dict[str, object]:
        if name not in self.catalog:
            raise SourceNotFound("Package name is absent from the frozen catalog")
        catalog_row = self.catalog[name]
        url = package_url(name)
        try:
            raw = self.fetch_bytes(url, time_left(30.0))
        except OSError as error:
            raise SourceUnavailable("CKAN request failed") from error
        try:
            payload = json.loads(raw)
        except (ValueError, UnicodeError) as error:
            raise SourceUnavailable("CKAN response failed to parse") from error
        if _reports_absence(payload):
            raise SourceNotFound("CKAN package does not exist")
        if not isinstance(payload, dict) or payload.get("success") is not True or not isinstance(payload.get("result"), dict):
            raise SourceUnavailable("CKAN response was unsuccessful")
        result = payload["result"]
        if (result.get("id"), result.get("name"), result.get("title")) != (
            catalog_row["id"], name, catalog_row["title"]
        ):
            raise SourceUnavailable("CKAN source identity changed from the frozen catalog")
        snapshot = {field: result.get(field) for field in SNAPSHOT_FIELDS}
        exclusion = None
        if snapshot["license_id"] != LICENSE:
            exclusion = "license_not_accepted"
        elif snapshot["private"] is not False or snapshot["state"] != "active" or not snapshot["metadata_modified"]:
            exclusion = "not_public_active_or_missing_time"
        return {
            "source_id": result["id"], "source_name": name, "source_url": url,
            "license_id": snapshot["license_id"], "license_title": snapshot["license_title"],
            "metadata_modified": snapshot["metadata_modified"],
            "retrieved_at_utc": self.now(),
            "source_sha256": hashlib.sha256(canonical_bytes(snapshot)).hexdigest(),
            "snapshot": snapshot, "eligible": exclusion is None, "exclusion_reason": exclusion,
        }
