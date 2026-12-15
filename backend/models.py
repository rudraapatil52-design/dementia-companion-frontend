
from pydantic import BaseModel


class HealthResponse(BaseModel):
    status: str
    application: str
    backend: str


class AppStatePayload(BaseModel):
    state: dict
