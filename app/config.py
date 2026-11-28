from dataclasses import dataclass
import os
import re

@dataclass(frozen=True)
class Settings:
    environment: str = "test"
    api_key: str = ""
    graph_version: str = "v26.0"
    page_id: str = ""
    page_token: str = ""
    firebase_project: str = ""
    live_publish: bool = False

    @classmethod
    def from_env(cls):
        env = os.getenv("APP_ENV", "test")
        version = os.getenv("META_GRAPH_VERSION", "v26.0")
        if env not in {"test", "qa", "production"}:
            raise ValueError("Invalid APP_ENV")
        if not re.fullmatch(r"v[0-9]+\.[0-9]+", version):
            raise ValueError("Invalid Meta Graph API version")
        return cls(env, os.getenv("JARVIS_API_KEY", ""), version,
                   os.getenv("META_PAGE_ID", ""), os.getenv("META_PAGE_ACCESS_TOKEN", ""),
                   os.getenv("FIREBASE_PROJECT_ID", ""),
                   os.getenv("ENABLE_LIVE_PUBLISH", "false").lower() == "true")
