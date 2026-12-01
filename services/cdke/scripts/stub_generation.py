"""K3s-only synthetic gateway for the pre-GKE integration smoke."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ALIAS = "qwen3-14b-awq"
IDENTITY = json.loads(Path("/app/models/generation-gateway.json").read_bytes())[ALIAS]


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *_args):
        pass

    def response(self, status, payload, request_id=None):
        data = json.dumps(payload).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        if request_id:
            self.send_header("X-Request-ID", request_id)
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == "/v1/models" and self.headers.get("Authorization") == "Bearer fixture":
            self.response(200, {"data": [{"id": ALIAS, "cdke": IDENTITY}]})
        else:
            self.response(401, {"error": {"code": "unauthorized"}})

    def do_POST(self):
        if self.path != "/v1/chat/completions" or self.headers.get("Authorization") != "Bearer fixture":
            self.response(401, {"error": {"code": "unauthorized"}})
            return
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        request_id = self.headers["X-Request-ID"]
        if body["model"] != ALIAS or body["stream"] is not False or "[1]" not in body["messages"][1]["content"]:
            self.response(400, {"error": {"code": "invalid_request"}})
            return
        self.response(200, {
            "model": ALIAS, "cdke": {**IDENTITY, "request_id": request_id},
            "choices": [{"finish_reason": "stop", "message": {"content": "Biblioteca [1]"}}],
            "usage": {"prompt_tokens": 30, "completion_tokens": 5, "total_tokens": 35},
        }, request_id)


ThreadingHTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
