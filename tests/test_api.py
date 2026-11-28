import unittest
import httpx
from fastapi.testclient import TestClient
from app.config import Settings
from app.main import create_app
from app.meta import MetaClient

class ApiTests(unittest.TestCase):
    def setUp(self):
        self.settings=Settings(api_key="test-only",page_id="123",page_token="not-real")
        self.headers={"X-API-Key":"test-only"}
        def handler(request):
            self.assertEqual(request.headers["Authorization"],"Bearer not-real")
            self.assertEqual(request.method,"GET")
            if request.url.path.endswith("/feed"):
                return httpx.Response(200,json={"data":[{"id":"123_1","message":"Test"}]})
            return httpx.Response(200,json={"id":"123","name":"Test Page"})
        self.client=TestClient(create_app(self.settings,MetaClient(self.settings,httpx.MockTransport(handler))))

    def test_health(self): self.assertEqual(self.client.get("/health").status_code,200)
    def test_auth(self): self.assertEqual(self.client.get("/v1/meta/status").status_code,401)
    def test_page(self):
        self.assertEqual(self.client.get("/v1/meta/page",headers=self.headers).json()["id"],"123")
    def test_feed(self):
        self.assertEqual(len(self.client.get("/v1/meta/feed",headers=self.headers).json()["data"]),1)
    def test_simulation(self):
        r=self.client.post("/v1/drafts",json={"message":"Teste"},headers=self.headers)
        self.assertEqual(r.status_code,201)
        result=self.client.post(f"/v1/drafts/{r.json()['id']}/simulate",headers=self.headers).json()
        self.assertFalse(result["published"])
    def test_missing_config(self):
        client=TestClient(create_app(Settings(api_key="test-only")))
        self.assertEqual(client.get("/v1/meta/page",headers=self.headers).status_code,503)
    def test_provider_failure(self):
        meta=MetaClient(self.settings,httpx.MockTransport(lambda req:httpx.Response(401,json={"error":{"message":"secret details"}})))
        r=TestClient(create_app(self.settings,meta)).get("/v1/meta/page",headers=self.headers)
        self.assertEqual(r.status_code,502)
        self.assertNotIn("secret details",r.text)
    def test_docs(self): self.assertEqual(self.client.get("/openapi.json").status_code,200)

if __name__=="__main__":unittest.main()
