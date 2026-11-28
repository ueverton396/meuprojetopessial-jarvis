import httpx
from .config import Settings

class MetaError(Exception):
    def __init__(self, message: str, status: int = 502):
        super().__init__(message)
        self.status = status

class MetaClient:
    def __init__(self, settings: Settings, transport=None):
        self.settings = settings
        self.transport = transport

    def request(self, method, edge="", *, params=None, data=None):
        config = self.settings
        if not config.page_id.isdecimal() or not config.page_token:
            raise MetaError("Meta ainda não configurada: Page ID e Page Access Token necessários.", 503)
        url = f"https://graph.facebook.com/{config.graph_version}/{config.page_id}{edge}"
        try:
            with httpx.Client(transport=self.transport, timeout=15.0, follow_redirects=False) as client:
                response = client.request(method, url, headers={"Authorization": f"Bearer {config.page_token}"},
                                          params=params, data=data)
            response.raise_for_status()
            result = response.json()
            if not isinstance(result, dict) or "error" in result:
                raise MetaError("Resposta inválida da Meta.")
            return result
        except (httpx.HTTPError, ValueError) as exc:
            # Never return a provider request, token or raw response body to clients.
            raise MetaError("Falha na comunicação com a Meta; verifique permissões e token.") from exc

    def page(self):
        return self.request("GET", params={"fields": "id,name"})

    def feed(self, limit):
        return self.request("GET", "/feed", params={"fields":"id,message,created_time", "limit":limit})

    def publish(self, message):
        return self.request("POST", "/feed", data={"message": message, "published":"true"})
