"""Synthetic credential-consumer demo, not a production authentication service."""
from hmac import compare_digest
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import os
from pathlib import Path

CURRENT = Path("/mnt/rotating/password")
FROZEN = Path("/mnt/frozen/password")


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *_):
        # Never log Authorization headers or credential values.
        pass

    def do_GET(self):
        current = CURRENT.read_text(encoding="utf-8")
        if self.path == "/state":
            data = {"file_nonempty": bool(current),
                    "env_matches_file": os.environ["LAB_CREDENTIAL"] == current,
                    "subpath_matches_file": FROZEN.read_text(encoding="utf-8") == current}
            status = 200
        elif self.path == "/auth":
            status = 200 if compare_digest(self.headers.get("Authorization", ""), "Bearer " + current) else 401
            data = {"accepted": status == 200}
        else:
            status, data = 404, {"error": "unknown route"}
        payload = json.dumps(data).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
