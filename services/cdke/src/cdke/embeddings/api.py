"""Internal HTTP adapter for the CPU-only E5 deployment."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Literal

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, ConfigDict, Field

from cdke.embeddings.profile import (
    E5Encoder, EmbeddingProfile, InvalidEmbeddingInput, MAX_BATCH, MODEL_NAME, REVISION, load_manifest,
)


class EmbeddingRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    model: Literal[MODEL_NAME]
    input_type: Literal["query", "passage"]
    input: list[str] = Field(min_length=1, max_length=MAX_BATCH)


def create_app(profile):
    app = FastAPI(title="CDKE internal embeddings", version="1", docs_url=None, redoc_url=None)

    @app.exception_handler(RequestValidationError)
    async def invalid_request(_request: Request, _error: RequestValidationError):
        return JSONResponse(status_code=422, content={"error": {"type": "invalid_embedding_request"}})

    @app.get("/healthz")
    def health():
        return {"status": "ok", "model": MODEL_NAME, "revision": REVISION, "device": "cpu"}

    @app.post("/v1/embeddings")
    def embeddings(body: EmbeddingRequest):
        try:
            return profile.embed(body.input, input_type=body.input_type)
        except InvalidEmbeddingInput:
            return JSONResponse(status_code=422, content={"error": {"type": "invalid_embedding_input"}})

    return app


def load_app():
    folder = Path(os.environ.get("E5_MODEL_DIR", "/opt/e5"))
    manifest = Path(os.environ.get("E5_MANIFEST", "/app/models/embedding-manifest.json"))
    model = load_manifest(manifest)
    return create_app(EmbeddingProfile(model, device="cpu", encode=E5Encoder(folder, model)))
