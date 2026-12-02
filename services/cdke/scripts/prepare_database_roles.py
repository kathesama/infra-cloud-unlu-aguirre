"""Provision restricted PostgreSQL logins in an existing CDKE namespace."""

import argparse
import base64
import json
import re
import secrets
import subprocess
from pathlib import Path

MIGRATION = Path(__file__).resolve().parents[1] / "db/migrations/003_runtime_roles.sql"
SECRET = "cdke-postgres-runtime"
ROLES = {"app": "cdke_app", "eval-v0": "cdke_eval_v0", "eval-v1": "cdke_eval_v1"}


def kubectl(command, args, *, data=None):
    result = subprocess.run([*command, *args], input=data, capture_output=True, timeout=120)
    if result.returncode:
        raise RuntimeError("CDKE role setup failed during " + args[0])
    return result.stdout


def credentials(command):
    raw = kubectl(command, ["get", "secret", SECRET, "--ignore-not-found", "-o", "json"])
    if raw:
        values = json.loads(raw)["data"]
    else:
        values = {key: base64.b64encode(secrets.token_hex(32).encode()).decode() for key in ROLES}
        declaration = {"apiVersion": "v1", "kind": "Secret", "type": "Opaque",
                       "metadata": {"name": SECRET}, "data": values}
        kubectl(command, ["create", "-f", "-"], data=json.dumps(declaration).encode())
    passwords = {key: base64.b64decode(values[key], validate=True).decode("ascii") for key in ROLES}
    if any(not re.fullmatch(r"[0-9a-f]{64}", value) for value in passwords.values()):
        raise ValueError("Existing CDKE database login credentials differ from the managed format")
    return passwords


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--kubeconfig", type=Path, required=True)
    parser.add_argument("--context", required=True)
    parser.add_argument("--namespace", default="cdke")
    args = parser.parse_args()
    command = ["kubectl", "--kubeconfig", str(args.kubeconfig.resolve()), "--context", args.context,
               "-n", args.namespace]
    passwords = credentials(command)
    # Use only fixed identifiers and generated hex values. Never pass passwords as argv.
    sql = MIGRATION.read_text(encoding="utf-8") + "\nBEGIN;\n" + "".join(
        f"ALTER ROLE {role} LOGIN PASSWORD '{passwords[key]}';\n" for key, role in ROLES.items()
    ) + "COMMIT;\n"
    kubectl(command, ["exec", "-i", "cdke-postgres-0", "--", "sh", "-ec",
                      'psql -X -q -v ON_ERROR_STOP=1 -U "$POSTGRES_USER" -d "$POSTGRES_DB"'],
            data=sql.encode())
    print("CDKE application and corpus-specific evaluation roles are ready.")


if __name__ == "__main__":
    main()
