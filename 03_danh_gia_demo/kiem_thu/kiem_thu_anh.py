"""Chạy bằng python kiem_thu_anh.py. Không gửi dữ liệu ra Internet."""
import json
import sys
from io import BytesIO
from pathlib import Path
from threading import Thread
from unittest import TestCase, main
from unittest.mock import patch
from urllib.request import Request, urlopen
from urllib.error import HTTPError

HERE = Path(__file__).resolve().parent
DEMO = HERE if (HERE / "doc_anh.py").is_file() else HERE.parent / "demo"
sys.path.insert(0, str(DEMO))
import doc_anh as app

IMAGE = (HERE / "mau_ocr.jpg").read_bytes()


class TestOCR(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = app.ThreadingHTTPServer(("127.0.0.1", 0), app.Handler)
        cls.server.host = "127.0.0.1:" + str(cls.server.server_port)
        cls.url = "http://" + cls.server.host
        Thread(target=cls.server.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def setUp(self):
        self.server.key = ""

    def post(self, mode="gemini", image=IMAGE, origin=None):
        req = Request(self.url + "/ocr/" + mode, image, {
            "Content-Type": "image/jpeg", "Origin": origin or self.url})
        try:
            with urlopen(req, timeout=40) as response:
                return response.status, json.load(response)
        except HTTPError as exc:
            return exc.code, json.load(exc)

    def test_unknown_route(self):
        self.assertEqual(self.post("local", image=b"")[0], 403)

    @patch("doc_anh.urlopen", side_effect=app.URLError(TimeoutError()))
    def test_network_timeout(self, _):
        self.server.key = "test-only"
        self.assertEqual(self.post("gemini")[0], 504)

    @patch("doc_anh.urlopen", side_effect=TimeoutError())
    def test_timeout(self, _):
        self.server.key = "test-only"
        self.assertEqual(self.post("gemini")[0], 504)

    def test_bad_image(self):
        self.assertEqual(self.post(image=b"broken")[0], 422)

    def test_origin(self):
        self.assertEqual(self.post(image=b"", origin="https://example.org")[0], 403)

    def test_missing_key(self):
        self.assertEqual(self.post("gemini")[0], 400)

    @patch("doc_anh.urlopen")
    def test_response(self, send):
        self.server.key = "test-only"
        text = json.dumps({"title": "NodeJS Developer", "en": 1, "other": "skip", "salary": "0 triệu"})
        send.return_value = BytesIO(json.dumps({"candidates": [{"content": {
            "parts": [{"text": text}]}}]}).encode())
        self.assertEqual(self.post("gemini"), (200, {"title": "NodeJS Developer", "en": "1", "salary": ""}))
        req = send.call_args.args[0]
        self.assertNotIn("test-only", req.full_url)
        self.assertEqual(req.get_header("X-goog-api-key"), "test-only")

    @patch("doc_anh.urlopen")
    def test_bad_response(self, send):
        self.server.key = "test-only"
        send.return_value = BytesIO(b'{"candidates":[]}')
        self.assertEqual(self.post("gemini")[0], 422)

    def test_empty_response(self):
        self.server.key = "test-only"
        with patch("doc_anh.gemini", return_value={}):
            self.assertEqual(self.post()[0], 422)


if __name__ == "__main__":
    main(verbosity=2)
