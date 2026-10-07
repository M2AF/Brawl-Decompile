"""Exercise the actual HTTP refresh boundary with a temporary status page."""
import json
from pathlib import Path
import tempfile
import threading
import unittest
from urllib.error import HTTPError
from urllib.request import Request, urlopen

from .status_server import StatusServer


class StatusViewerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.page = Path(self.temp.name) / "status.html"
        self.page.write_text("<html><head></head><body>before</body></html>")
        self.calls = 0

        def refresh():
            self.calls += 1
            self.page.write_text("<html><head></head><body>after</body></html>")

        self.server = StatusServer(("127.0.0.1", 0), self.page, refresh)
        self.url = f"http://127.0.0.1:{self.server.server_port}"
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join()
        self.temp.cleanup()

    def request(self, path="/", method="GET", headers=None):
        request = Request(self.url + path, method=method, headers=headers or {})
        try:
            response = urlopen(request, timeout=3)
        except HTTPError as response:
            return response.code, response.read(), response.headers
        with response:
            return response.status, response.read(), response.headers

    def refresh_headers(self):
        return {"Origin": self.url, "X-Brawl-Token": self.server.token}

    def test_page_is_uncached_and_contains_refresh_token(self):
        code, body, headers = self.request()
        self.assertEqual(code, 200)
        self.assertIn(self.server.token.encode(), body)
        self.assertEqual(headers["Cache-Control"], "no-store")
        self.assertEqual(self.calls, 0)

    def test_refresh_regenerates_and_next_get_is_updated(self):
        code, body, _ = self.request("/api/refresh", "POST", self.refresh_headers())
        self.assertEqual(code, 200)
        self.assertTrue(json.loads(body)["ok"])
        self.assertEqual(self.calls, 1)
        self.assertIn(b"after", self.request()[1])

    def test_foreign_origin_is_rejected(self):
        headers = self.refresh_headers(); headers["Origin"] = "https://example.com"
        self.assertEqual(self.request("/api/refresh", "POST", headers)[0], 403)
        self.assertEqual(self.calls, 0)

    def test_missing_token_is_rejected(self):
        self.assertEqual(self.request("/api/refresh", "POST", {"Origin": self.url})[0], 403)
        self.assertEqual(self.calls, 0)

    def test_foreign_host_is_rejected(self):
        self.assertEqual(self.request(headers={"Host": "example.com"})[0], 403)

    def test_arbitrary_paths_and_get_refresh_cannot_run_commands(self):
        for path in ("/../PROJECT_STATE.md", "/api/refresh", "/orig/main.dol"):
            self.assertEqual(self.request(path)[0], 404)
        self.assertEqual(self.request("/api/build", "POST", self.refresh_headers())[0], 404)
        self.assertEqual(self.calls, 0)

    def test_busy_refresh_is_rejected(self):
        self.server.refresh_lock.acquire()
        try:
            self.assertEqual(self.request("/api/refresh", "POST", self.refresh_headers())[0], 409)
            self.assertEqual(self.calls, 0)
        finally:
            self.server.refresh_lock.release()

    def test_failed_refresh_reports_error_and_releases_lock(self):
        def fail():
            raise RuntimeError("intentional generator failure")
        self.server.refresh = fail
        code, body, _ = self.request("/api/refresh", "POST", self.refresh_headers())
        self.assertEqual(code, 500)
        self.assertIn(b"intentional generator failure", body)
        self.assertFalse(self.server.refresh_lock.locked())
        self.assertIn(b"before", self.request()[1])


if __name__ == "__main__":
    unittest.main()
