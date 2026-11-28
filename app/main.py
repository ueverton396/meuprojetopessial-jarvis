from datetime import datetime, timezone
from secrets import compare_digest
from typing import Annotated
from uuid import uuid4
from fastapi import Depends, FastAPI, HTTPException, Query
from fastapi.security import APIKeyHeader
from pydantic import BaseModel, Field, field_validator
from .config import Settings
from .meta import MetaClient, MetaError

class Draft(BaseModel):
    message: str = Field(min_length=1,max_length=5000)
    planned_at: datetime | None = None

    @field_validator("message")
    @classmethod
    def nonempty(cls, value):
        if not value.strip():
            raise ValueError("Mensagem vazia.")
        return value.strip()

    @field_validator("planned_at")
    @classmethod
    def future(cls, value):
        if value is not None and (value.tzinfo is None or value <= datetime.now(timezone.utc)):
            raise ValueError("Use data futura com fuso horário.")
        return value

class Simulation(BaseModel):
    message: str = Field(min_length=1,max_length=5000)

def create_app(settings=None, meta=None):
    settings = settings or Settings.from_env()
    meta = meta or MetaClient(settings)
    api = FastAPI(title="Jarvis | Social API", version="0.1.0",
                  description="Primeira fase: estrutura de integração com Meta Graph API.")
    key_header = APIKeyHeader(name="X-API-Key", auto_error=False)

    def authorize(key: Annotated[str | None, Depends(key_header)]):
        if not settings.api_key:
            raise HTTPException(503, "Chave de acesso ao backend não configurada.")
        if not key or not compare_digest(key, settings.api_key):
            raise HTTPException(401, "Acesso não autorizado.")

    protected = [Depends(authorize)]
    drafts = {}

    @api.get("/health", tags=["System"])
    def health():
        return {"status":"ok", "environment":settings.environment, "version":"0.1.0"}

    @api.get("/v1/meta/status", dependencies=protected,tags=["Meta"])
    def status():
        return {"configured":bool(settings.page_id and settings.page_token),
                "graph_version":settings.graph_version,
                "firebase_configured":bool(settings.firebase_project),
                "live_publication_enabled":False}

    @api.get("/v1/meta/page", dependencies=protected,tags=["Meta"])
    def page():
        try:
            result=meta.page()
            return {"id":result.get("id"), "name":result.get("name")}
        except MetaError as exc:
            raise HTTPException(exc.status,str(exc)) from exc

    @api.get("/v1/meta/feed", dependencies=protected,tags=["Meta"])
    def feed(limit: Annotated[int, Query(ge=1,le=25)]=10):
        try:
            result=meta.feed(limit)
            return {"data":result.get("data",[])}
        except MetaError as exc:
            raise HTTPException(exc.status,str(exc)) from exc

    @api.post("/v1/drafts",status_code=201,dependencies=protected,tags=["Drafts"])
    def create_draft(payload:Draft):
        item={"id":str(uuid4()),"status":"draft",**payload.model_dump(mode="json")}
        drafts[item["id"]]=item
        return item

    @api.get("/v1/drafts",dependencies=protected,tags=["Drafts"])
    def list_drafts():
        return list(drafts.values())

    @api.post("/v1/drafts/{draft_id}/simulate",dependencies=protected,tags=["Drafts"])
    def simulate(draft_id:str):
        if draft_id not in drafts:
            raise HTTPException(404,"Rascunho não encontrado.")
        return {"draft_id":draft_id,"status":"simulated","published":False,
                "message":drafts[draft_id]["message"]}

    return api

app = create_app()
