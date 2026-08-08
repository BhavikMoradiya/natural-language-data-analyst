from __future__ import annotations

from fastapi import FastAPI
from pydantic import BaseModel

from natural_language_data_analyst.settings import Settings

settings = Settings()
app = FastAPI(title="Natural Language Data Analyst", version="0.1.0")
IMPLEMENTED_SCOPE = "Analytics API skeleton, SQL safety docs, tests, ADRs, CI."


class HealthResponse(BaseModel):
    status: str
    service: str


class ReadinessResponse(BaseModel):
    status: str
    mode: str
    implemented_scope: str


@app.get("/healthz", response_model=HealthResponse)
async def healthz() -> HealthResponse:
    return HealthResponse(status="ok", service="natural-language-data-analyst")


@app.get("/readiness", response_model=ReadinessResponse)
async def readiness() -> ReadinessResponse:
    return ReadinessResponse(
        status="ready",
        mode=settings.environment,
        implemented_scope=IMPLEMENTED_SCOPE,
    )
