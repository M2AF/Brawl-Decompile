"""Loopback-only status viewer: serves one page and regenerates it on refresh."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import secrets
import subprocess
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.error import URLError
from urllib.request import urlopen
import webbrowser

WORKSPACE = Path(__file__).resolve().parents[2]
RESEARCH = WORKSPACE / "research"
PAGE = RESEARCH / "status/brawl_status.html"
PORT = 8767
URL = f"http://127.0.0.1:{PORT}"
APP = "brawl-status-v1"


def regenerate():
    """Exactly the existing status operation, without opening another tab."""
    result = subprocess.run(
        [sys.executable, "-m", "brawltool", "--repo", str(WORKSPACE / "brawl"),
         "status", "--no-open"], cwd=RESEARCH, capture_output=True, text=True,
        timeout=60, creationflags=subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0)
    if result.returncode:
        raise RuntimeError((result.stdout + result.stderr)[-2000:])


class StatusServer(ThreadingHTTPServer):
    daemon_threads = True

    def __init__(self, address, page=PAGE, refresh=regenerate):
        self.page = Path(page)
        self.refresh = refresh
        self.token = secrets.token_urlsafe(32)
        self.refresh_lock = threading.Lock()
        super().__init__(address, StatusHandler)


class StatusHandler(BaseHTTPRequestHandler):
    def log_message(self, *_):
        pass

    @property
    def origin(self):
        return f"http://127.0.0.1:{self.server.server_port}"

    def allowed_host(self):
        return self.headers.get("Host") == self.origin.removeprefix("http://")

    def reply(self, code, body, content_type="application/json"):
        if isinstance(body, dict):
            body = json.dumps(body)
        body = body.encode("utf-8") if isinstance(body, str) else body
        self.send_response(code)
        self.send_header("Content-Type", content_type + "; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if not self.allowed_host():
            return self.reply(403, {"error": "Invalid host"})
        if self.path == "/api/info":
            return self.reply(200, {"app": APP, "workspace": str(WORKSPACE)})
        if self.path not in ("/", "/brawl_status.html"):
            return self.reply(404, {"error": "Not found"})
        try:
            page = self.server.page.read_text(encoding="utf-8")
            page = page.replace("</head>", f'<meta name="brawl-refresh-token" content="{self.server.token}"></head>', 1)
            self.reply(200, page, "text/html")
        except OSError:
            self.reply(503, {"error": "Status page unavailable; reopen Brawl Status.bat"})

    def do_POST(self):
        if not self.allowed_host() or self.headers.get("Origin") != self.origin or not secrets.compare_digest(
                self.headers.get("X-Brawl-Token", ""), self.server.token):
            return self.reply(403, {"error": "Refresh must come from this status page"})
        if self.path != "/api/refresh":
            return self.reply(404, {"error": "Not found"})
        if not self.server.refresh_lock.acquire(blocking=False):
            return self.reply(409, {"error": "Refresh already in progress; try again shortly"})
        try:
            self.server.refresh()
            self.reply(200, {"ok": True})
        except (RuntimeError, OSError, subprocess.TimeoutExpired) as exc:
            self.reply(500, {"error": str(exc)})
        finally:
            self.server.refresh_lock.release()


def running():
    try:
        with urlopen(URL + "/api/info", timeout=1) as response:
            info = json.load(response)
        return info.get("app") == APP and info.get("workspace") == str(WORKSPACE)
    except (OSError, ValueError, URLError):
        return False


def launch():
    if running():
        regenerate()
    else:
        log_path = RESEARCH / "status/viewer.log"
        log_path.parent.mkdir(parents=True, exist_ok=True)
        with log_path.open("a", encoding="utf-8") as log:
            process = subprocess.Popen([sys.executable, "-m", "brawltool.status_server", "--run"],
                cwd=RESEARCH, stdout=log, stderr=log,
                creationflags=subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0)
        deadline = time.monotonic() + 12
        while not running():
            if process.poll() is not None or time.monotonic() >= deadline:
                raise RuntimeError(f"Could not start status viewer. See {log_path}")
            time.sleep(.15)
    webbrowser.open(URL + "/")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", action="store_true", help="run the local viewer service")
    args = parser.parse_args()
    if args.run:
        with StatusServer(("127.0.0.1", PORT)) as server:
            regenerate()
            server.serve_forever()
    else:
        launch()


if __name__ == "__main__":
    main()
