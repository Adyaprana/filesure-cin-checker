import asyncio
import unittest
from fastapi.testclient import TestClient
from app.main import app
from app.constants.limits import MAX_BODY_BYTES, MAX_IDENTIFIERS
from tests.test_validator import GOOD_CIN, GOOD_LLP


class APITests(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    def post(self, ids):
        return self.client.post("/api/v1/validate", json={"identifiers": ids})

    def test_home(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn("text/html", response.headers["content-type"])

    def test_health(self):
        self.assertEqual(self.client.get("/health").json(), {"status": "ok"})

    def test_docs_openapi(self):
        self.assertEqual(self.client.get("/docs").status_code, 200)
        self.assertIn("/api/v1/validate", self.client.get("/openapi.json").json()["paths"])

    def test_success_response(self):
        response = self.post([GOOD_CIN, GOOD_LLP, "bad"])
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["summary"]["valid"], 2)
        self.assertEqual(len(response.json()["results"]), 3)
        self.assertEqual(response.headers["cache-control"], "no-store")
        self.assertEqual(response.json()["results"][0]["verification_status"], "not_verified")

    def test_empty(self):
        self.assertEqual(self.post([]).status_code, 422)

    def test_blank(self):
        self.assertEqual(self.post(["  ", "\t"]).status_code, 422)

    def test_wrong_schema(self):
        for body in ({}, {"identifiers": "AAA-1234"}, {"identifiers": [1]}, {"identifiers": [None]},
                     {"identifiers": [GOOD_LLP], "unrecognized": True}):
            with self.subTest(body=body):
                self.assertEqual(self.client.post("/api/v1/validate", json=body).status_code, 422)

    def test_too_many(self):
        self.assertEqual(self.post([GOOD_LLP] * (MAX_IDENTIFIERS + 1)).status_code, 422)

    def test_line_too_long(self):
        self.assertEqual(self.post(["x" * 129]).status_code, 422)

    def test_body_limit(self):
        response = self.client.post("/api/v1/validate", content=b"x" * (MAX_BODY_BYTES + 1))
        self.assertEqual(response.status_code, 413)
        self.assertEqual(response.headers["cache-control"], "no-store")

    def test_streaming_body_limit_without_content_length(self):
        async def run():
            sent = []
            parts = iter([
                {"type": "http.request", "body": b"x" * MAX_BODY_BYTES, "more_body": True},
                {"type": "http.request", "body": b"x", "more_body": False},
            ])
            async def receive():
                return next(parts, {"type": "http.disconnect"})
            async def send(message):
                sent.append(message)
            scope = {"type": "http", "asgi": {"version": "3.0", "spec_version": "2.4"},
                     "http_version": "1.1", "method": "POST", "scheme": "http",
                     "path": "/api/v1/validate", "raw_path": b"/api/v1/validate", "query_string": b"",
                     "root_path": "", "headers": [(b"content-type", b"application/json")],
                     "client": ("127.0.0.1", 12345), "server": ("localhost", 8000)}
            await app(scope, receive, send)
            return sent
        messages = asyncio.run(run())
        self.assertEqual(next(m["status"] for m in messages if m["type"] == "http.response.start"), 413)

    def test_malformed_json_does_not_echo(self):
        response = self.client.post("/api/v1/validate", content='{"private":"DO_NOT_ECHO"',
                                    headers={"content-type": "application/json"})
        self.assertEqual(response.status_code, 422)
        self.assertNotIn("DO_NOT_ECHO", response.text)

    def test_max_batch(self):
        response = self.post([GOOD_LLP] * MAX_IDENTIFIERS)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["summary"]["total"], MAX_IDENTIFIERS)

    def test_invalid_identifier_is_not_invalid_request(self):
        self.assertEqual(self.post(["AAA1234"]).status_code, 200)
        self.assertFalse(self.post(["AAA1234"]).json()["results"][0]["format_valid"])

    def test_order_and_duplicates(self):
        response = self.post(["", GOOD_LLP, GOOD_CIN, GOOD_LLP.lower()]).json()
        self.assertEqual([r["index"] for r in response["results"]], [2, 3, 4])
        self.assertEqual(response["results"][2]["duplicate_of"], 2)

    def test_static_assets(self):
        for path in ("/static/css/style.css", "/static/js/app.js"):
            self.assertEqual(self.client.get(path).status_code, 200)
