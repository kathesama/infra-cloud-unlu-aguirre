import base64
import json
import os
import re
import tempfile
from pathlib import Path
from urllib.request import HTTPRedirectHandler, ProxyHandler, Request, build_opener

METADATA = "http://metadata.google.internal/computeMetadata/v1/instance/service-accounts/default/token"
SECRET_MANAGER = "https://secretmanager.googleapis.com/v1"
SECRET_FILES = {
    "inference": {
        "cdke-inference-access-id": "access-id",
        "cdke-inference-access-secret": "access-secret",
        "cdke-gateway-bearer": "bearer",
    },
    "monitoring": {
        "cdke-monitor-access-id": "access-id",
        "cdke-monitor-access-secret": "access-secret",
    },
}
DIRECTORIES = {"inference": "/run/generation", "monitoring": "/run/monitoring"}


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, request, fp, code, msg, headers, newurl):
        return None


def fetch_json(opener, url, headers):
    with opener.open(Request(url, headers=headers), timeout=10) as response:
        return json.loads(response.read(16384))


def load_credentials(project, directory, profile="inference"):
    if not re.fullmatch(r"[a-z][a-z0-9-]{4,28}[a-z0-9]", project):
        raise ValueError("Invalid project")
    opener = build_opener(ProxyHandler({}), NoRedirect())
    token = fetch_json(opener, METADATA, {"Metadata-Flavor": "Google"})["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    values = {}
    for secret, filename in SECRET_FILES[profile].items():
        url = f"{SECRET_MANAGER}/projects/{project}/secrets/{secret}/versions/latest:access"
        data = fetch_json(opener, url, headers)["payload"]["data"]
        value = base64.b64decode(data, validate=True).strip()
        if not re.fullmatch(rb"[\x21-\x7e]{1,1024}", value):
            raise ValueError("Invalid credential")
        values[filename] = value

    for filename, value in values.items():
        with tempfile.NamedTemporaryFile(dir=directory, delete=False) as output:
            output.write(value)
        Path(output.name).replace(directory / filename)


if __name__ == "__main__":
    try:
        profile = os.environ.get("CDKE_CREDENTIAL_PROFILE", "inference")
        load_credentials(os.environ["CDKE_GCP_PROJECT"], Path(DIRECTORIES[profile]), profile)
    except (OSError, ValueError, KeyError, TypeError):
        raise SystemExit("CDKE credentials unavailable") from None
