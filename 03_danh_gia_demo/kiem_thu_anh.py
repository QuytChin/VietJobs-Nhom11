"""Chạy bằng python kiem_thu_anh.py. Không gửi dữ liệu ra Internet."""
import json
from io import BytesIO
from threading import Thread
from unittest import TestCase, main
from unittest.mock import patch
from urllib.request import Request, urlopen
from urllib.error import HTTPError
import doc_anh as app

IMAGE = (app.ROOT / "mau_ocr.jpg").read_bytes()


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

    def post(self, mode="local", image=IMAGE, origin=None):
        req = Request(self.url + "/ocr/" + mode, image, {
            "Content-Type": "image/jpeg", "Origin": origin or self.url})
        try:
            with urlopen(req, timeout=40) as response:
                return response.status, json.load(response)
        except HTTPError as exc:
            return exc.code, json.load(exc)

    def test_local_image(self):
        status, data = self.post()
        self.assertEqual(status, 200, data)
        for word in ("NodeJS", "SQL", "2 years", "15", "25"):
            self.assertIn(word, data["desc"])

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
        self.assertEqual(self.post(origin="https://example.org")[0], 403)

    def test_missing_key(self):
        self.assertEqual(self.post("gemini")[0], 400)

    @patch("doc_anh.urlopen")
    def test_response(self, send):
        self.server.key = "test-only"
        text = json.dumps({"title": "NodeJS Developer", "en": 1, "other": "skip"})
        send.return_value = BytesIO(json.dumps({"candidates": [{"content": {
            "parts": [{"text": text}]}}]}).encode())
        self.assertEqual(self.post("gemini"), (200, {"title": "NodeJS Developer", "en": "1"}))
        req = send.call_args.args[0]
        self.assertNotIn("test-only", req.full_url)
        self.assertEqual(req.get_header("X-goog-api-key"), "test-only")

    @patch("doc_anh.urlopen")
    def test_bad_response(self, send):
        self.server.key = "test-only"
        send.return_value = BytesIO(b'{"candidates":[]}')
        self.assertEqual(self.post("gemini")[0], 422)

    @patch("doc_anh.shutil.which", return_value=None)
    def test_missing_engine(self, _):
        self.assertEqual(self.post()[0], 400)


if __name__ == "__main__":
    main(verbosity=2)
