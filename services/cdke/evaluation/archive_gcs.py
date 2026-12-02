"""Create and independently verify only the approved DEI-9 archive objects."""
from __future__ import annotations

import argparse
import base64
import hashlib
import json
import re
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import quote, urlencode
from urllib.request import HTTPRedirectHandler, ProxyHandler, Request, build_opener

METADATA = "http://metadata.google.internal/computeMetadata/v1/instance/service-accounts/default/token"
STORAGE = "https://storage.googleapis.com"
PREFIX = r"freeze-[a-f0-9]{12}"
RUN = r"dei9-[0-9]{8}T[0-9]{6}Z"
MODELS = ("qwen3-14b-awq", "gemma-3-12b-gptq-4b-128g")
RESTRICTED_FIELDS = {"question", "questions", "expected_answer", "expected_answers", "answer",
                     "raw_response", "response_body", "rationale", "authorization", "bearer", "secret", "token"}


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, request, fp, code, msg, headers, newurl):
        return None


def inspect_artifact(document):
    if isinstance(document, dict):
        if any(key.casefold() in RESTRICTED_FIELDS for key in document):
            raise ValueError("Archive artifact contains a restricted field")
        for content in document.values():
            inspect_artifact(content)
    elif isinstance(document, list):
        for content in document:
            inspect_artifact(content)


def objects(bundle):
    if not re.fullmatch(r"[a-z0-9][a-z0-9.-]{2,62}", bundle["bucket"]):
        raise ValueError("Invalid private archive bucket")
    version, run_id = bundle["version"], bundle["run_id"]
    if not re.fullmatch(PREFIX, version) or not re.fullmatch(RUN, run_id):
        raise ValueError("Archive version or run identity differs")
    runs = f"runs/{version}/{run_id}"
    expected = {f"configurations/{version}/configuration.json", f"{runs}/results.json"}
    expected.update(f"{runs}/{model}/{corpus}/metadata.json" for model in MODELS for corpus in ("v0", "v1"))
    entries = bundle["artifacts"]
    names = [entry["key"] for entry in entries]
    if len(names) != len(expected) or set(names) != expected:
        raise ValueError("Expected one configuration, one result and four metadata objects")
    for item in entries:
        data = base64.b64decode(item["data"], validate=True)
        if len(data) > 100_000 or hashlib.sha256(data).hexdigest() != item["sha256"]:
            raise ValueError("Archive object integrity differs")
        inspect_artifact(json.loads(data))
        yield item, data


def run(bundle, mode):
    entries = list(objects(bundle))
    opener = build_opener(ProxyHandler({}), NoRedirect())
    with opener.open(Request(METADATA, headers={"Metadata-Flavor": "Google"}), timeout=10) as result:
        token = json.load(result)["access_token"]
    headers = {"Authorization": "Bearer " + token, "Content-Type": "application/json"}
    bucket = bundle["bucket"]

    def exchange(url, method="GET", data=None):
        with opener.open(Request(url, headers=headers, method=method, data=data), timeout=12) as response:
            return response.read()

    receipts = []
    if mode == "writer":
        for item, data in entries:
            params = urlencode({"uploadType": "media", "name": item["key"], "ifGenerationMatch": "0"})
            url = f"{STORAGE}/upload/storage/v1/b/{bucket}/o?{params}"
            try:
                info = json.loads(exchange(url, "POST", data))
            except HTTPError as error:
                if error.code != 412:
                    raise
                receipts.append({"key": item["key"], "create_only_status": 412})
                continue
            md5_hash = base64.b64encode(hashlib.md5(data, usedforsecurity=False).digest()).decode()
            if info["name"] != item["key"] or info.get("md5Hash") != md5_hash:
                raise ValueError("Cloud Storage create checksum differs")
            receipts.append({"key": info["name"], "generation": info["generation"], "crc32c": info["crc32c"],
                             "create_only_status": 200, "sha256": item["sha256"]})
        first, data = entries[0]
        params = urlencode({"uploadType": "media", "name": first["key"], "ifGenerationMatch": "0"})
        try:
            exchange(f"{STORAGE}/upload/storage/v1/b/{bucket}/o?{params}", "POST", data)
        except HTTPError as error:
            if error.code != 412:
                raise
            duplicate_status = 412
        else:
            raise ValueError("Unconditional overwrite protection was not observed")
        return {"identity_role": mode, "objects": receipts, "duplicate_status": duplicate_status}

    for item, data in entries:
        url = f"{STORAGE}/storage/v1/b/{bucket}/o/{quote(item['key'], safe='')}"
        info = json.loads(exchange(url))
        params = urlencode({"alt": "media", "generation": info["generation"]})
        observed = exchange(url + "?" + params)
        if data != observed or hashlib.sha256(observed).hexdigest() != item["sha256"]:
            raise ValueError("Reader found different archived bytes")
        receipts.append({"key": item["key"], "generation": info["generation"], "crc32c": info["crc32c"],
                         "sha256": item["sha256"]})
    return {"identity_role": mode, "objects": receipts}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("writer", "reader"))
    parser.add_argument("bundle", type=Path)
    args = parser.parse_args()
    try:
        print("DEI9_ARCHIVE " + json.dumps(run(json.loads(args.bundle.read_bytes()), args.mode)))
    except (HTTPError, OSError, ValueError, KeyError) as error:
        category = f"HTTP_{error.code}" if isinstance(error, HTTPError) else type(error).__name__
        raise SystemExit("Archive verification failed: " + category) from None


if __name__ == "__main__":
    main()
