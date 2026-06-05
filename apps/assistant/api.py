from __future__ import annotations

import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from typing import Any

from apps.assistant.behavior import Assistant


class AssistantRequestHandler(BaseHTTPRequestHandler):
    assistant = Assistant()

    def _set_headers(self, status: int = 200, content_type: str = "text/html") -> None:
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.end_headers()

    def do_GET(self) -> None:
        if self.path == "/":
            self._serve_static("index.html")
            return
        if self.path.startswith("/static/"):
            self._serve_static(self.path.lstrip("/"))
            return
        if self.path == "/health":
            self._set_headers(200, "application/json")
            self.wfile.write(json.dumps({"status": "ok"}).encode())
            return
        self._set_headers(404, "application/json")
        self.wfile.write(json.dumps({"error": "Not found"}).encode())

    def do_POST(self) -> None:
        if self.path != "/api/respond":
            self._set_headers(404, "application/json")
            self.wfile.write(json.dumps({"error": "Not found"}).encode())
            return

        length = int(self.headers.get("Content-Length", 0))
        data = self.rfile.read(length).decode("utf-8")
        payload = json.loads(data or "{}")
        message = payload.get("message", "")
        response = self.assistant.get_response(str(message))

        self._set_headers(200, "application/json")
        self.wfile.write(json.dumps({"message": response}).encode())

    def _serve_static(self, relative_path: str) -> None:
        root = Path(__file__).resolve().parent / "static"
        file_path = root / relative_path
        if not file_path.exists() or not file_path.is_file():
            self._set_headers(404, "text/plain")
            self.wfile.write(b"File not found")
            return

        if file_path.suffix == ".css":
            self._set_headers(200, "text/css")
        elif file_path.suffix == ".js":
            self._set_headers(200, "application/javascript")
        else:
            self._set_headers(200, "text/html")
        self.wfile.write(file_path.read_bytes())

    def log_message(self, format: str, *args: Any) -> None:
        return


def main() -> int:
    port = 8000
    server_address = ("", port)
    httpd = HTTPServer(server_address, AssistantRequestHandler)
    print(f"Assistant API server running at http://localhost:{port}")
    print("Open the web interface in your browser or POST to /api/respond.")
    httpd.serve_forever()


if __name__ == "__main__":
    raise SystemExit(main())
