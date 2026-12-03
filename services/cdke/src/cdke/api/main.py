"""Versioned public HTTP adapter for the CDKE orchestration port."""
from __future__ import annotations

import re
from threading import Lock
from time import monotonic
from typing import Literal
from uuid import uuid4

import anyio
from fastapi import FastAPI, Header, Query, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse, PlainTextResponse
import psycopg
from pydantic import BaseModel, ConfigDict, Field, field_validator

from cdke.corpus.gaps import DuplicateRequestId
from cdke.gateway.client import GatewayUnavailable, GenerationCapacity, GenerationContext, InvalidModelOutput
from cdke.orchestration.flow import BackendUnavailable
from cdke.request_deadline import PersistenceOutcomeUnknown, PredictionDeadline, deadline, time_left
from cdke.retrieval.budget import PromptBudgetExceeded
from cdke.retrieval.citations import CitationError
from cdke.retrieval.hybrid import RetrievalUnavailable
from cdke.telemetry import RequestDurations, STATUS_OUTCOMES, elapsed_since, event


class PredictRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    question: str = Field(min_length=1, max_length=2000)
    corpus_version: Literal["v0", "v1"]
    model: Literal["qwen3-14b-awq", "gemma-3-12b-gptq-4b-128g"]
    evaluation_mode: bool = False

    @field_validator("question")
    @classmethod
    def valid_question(cls, value):
        if not value.strip():
            raise ValueError("Question must not be blank")
        return value


class Citation(BaseModel):
    id: str
    marker: Literal["[1]"]
    source_id: str
    source_url: str
    source_hash: str
    content_hash: str
    corpus_version: str
    quote: str


class PredictResponse(BaseModel):
    request_id: str
    outcome: Literal["answered", "abstained"]
    answer: str | None
    citations: list[Citation]
    gap_id: str | None
    corpus_version: str
    model: str
    degraded: Literal[False] = False


class ErrorBody(BaseModel):
    code: str
    type: str


class ErrorResponse(BaseModel):
    request_id: str
    error: ErrorBody


class Health(BaseModel):
    status: Literal["ok", "ready"]


_REQUEST_HEADER = {"headers": {"X-Request-ID": {"schema": {"type": "string"}}}}
_PREDICT_RESPONSES = {200: _REQUEST_HEADER, **{
    code: {"model": ErrorResponse, **_REQUEST_HEADER}
    for code in (400, 422, 429, 502, 503, 504)
}}


_PREDICT_RESPONSES[400]["description"] = (
    "Invalid or reused request ID (invalid_request_id), or a prompt that exceeds its context budget "
    "(prompt_budget_exceeded)."
)
_PREDICT_RESPONSES[503]["description"] = (
    "Infrastructure unavailable (backend_unavailable), or a synchronous PostgreSQL commit whose "
    "outcome could not be established (persistence_outcome_unknown). The original request ID "
    "correlates the durable request event when the transaction committed."
)


def error_response(request_id, status, code, kind):
    return JSONResponse(status_code=status, content={
        "request_id": request_id, "error": {"code": code, "type": kind},
    })


def create_app(predict, *, ready=lambda: True, open_gap_count=None, max_inflight=8, request_timeout_s=60.0, lifespan=None):
    if max_inflight < 1 or not 0 < request_timeout_s <= 60:
        raise ValueError("Invalid API admission capacity")
    app = FastAPI(title="UNLu CDKE API", version="1.0.0", docs_url=None, redoc_url=None, lifespan=lifespan)
    lock = Lock()
    durations = RequestDurations()
    metrics = {key: 0 for key in ("requests", "inflight", "abstentions", "answered",
                                 "unavailable", "admission_rejected", "generation_rejected")}

    @app.middleware("http")
    async def correlation(request, call_next):
        received = request.headers.get("X-Request-ID")
        valid = received is None or re.fullmatch(r"[A-Za-z0-9._-]{1,128}", received)
        request.state.request_id = received if valid and received else uuid4().hex
        is_prediction = request.method == "POST" and request.url.path == "/predict"
        started = monotonic()
        status = 500
        if is_prediction:
            event("cdke_request", request.state.request_id)
        try:
            if valid:
                response = await call_next(request)
            else:
                response = error_response(request.state.request_id, 400, "invalid_request_id", "validation")
            status = response.status_code
            response.headers["X-Request-ID"] = request.state.request_id
            return response
        finally:
            if is_prediction:
                seconds = elapsed_since(started)
                outcome = getattr(request.state, "outcome", STATUS_OUTCOMES.get(status, "internal"))
                with lock:
                    durations.observe(outcome, seconds)
                event("cdke_response", request.state.request_id, outcome=outcome,
                      status=status, duration_seconds=seconds)

    @app.exception_handler(RequestValidationError)
    async def invalid(request: Request, _error: RequestValidationError):
        return error_response(request.state.request_id, 422, "invalid_request", "validation")

    @app.get("/healthz", response_model=Health, responses={503: {"model": ErrorResponse}})
    def health(request: Request, ready_check: bool = Query(default=False, alias="ready")):
        if ready_check and not ready():
            return error_response(request.state.request_id, 503, "not_ready", "infrastructure")
        return {"status": "ready" if ready_check else "ok"}

    @app.get("/metrics", response_class=PlainTextResponse)
    def scrape():
        with lock:
            observed = metrics.copy()
            lines = list(durations.metrics())
        for kind, value in observed.items():
            suffix = "" if kind == "inflight" else "_total"
            name = f"cdke_api_{kind}{suffix}"
            lines.extend((f"# TYPE {name} {'gauge' if kind == 'inflight' else 'counter'}", f"{name} {value}"))
        lines.extend(('# TYPE cdke_api_backend_ready gauge', f'cdke_api_backend_ready {int(ready())}'))
        if open_gap_count is not None:
            try:
                count, available = open_gap_count(), 1
            except (psycopg.Error, OSError):
                count, available = "NaN", 0
            lines.extend(("# TYPE cdke_open_gaps gauge", f"cdke_open_gaps {count}",
                          "# TYPE cdke_gap_store_available gauge", f"cdke_gap_store_available {available}"))
        return "\n".join(lines) + "\n"

    @app.post("/predict", response_model=PredictResponse, responses=_PREDICT_RESPONSES)
    async def prediction(body: PredictRequest, request: Request,
                         x_request_id: str | None = Header(default=None, max_length=128)):
        request_id = request.state.request_id
        with lock:
            metrics["requests"] += 1
            if metrics["inflight"] >= max_inflight:
                metrics["admission_rejected"] += 1
                return error_response(request_id, 429, "api_capacity_full", "capacity")
            metrics["inflight"] += 1
        worker_started = False
        reservation_released = False

        def run_prediction():
            nonlocal worker_started
            with lock:
                if reservation_released:
                    return
                worker_started = True
            try:
                time_left(request_timeout_s)
                return predict(**body.model_dump(), request_id=request_id)
            finally:
                with lock:
                    metrics["inflight"] -= 1

        request_budget = PredictionDeadline(request_timeout_s)
        token = deadline.set(request_budget)
        try:
            try:
                with anyio.fail_after(time_left(request_timeout_s)):
                    result = await anyio.to_thread.run_sync(run_prediction, abandon_on_cancel=True)
            except TimeoutError:
                acknowledged = request_budget.acknowledged_commit()
                if acknowledged is None:
                    raise
                if acknowledged.prediction is None:
                    raise BackendUnavailable("Authorized CKAN lookup failed")
                result = acknowledged.prediction
            request.state.outcome = result["outcome"]
            with lock:
                metrics["answered" if result["outcome"] == "answered" else "abstentions"] += 1
            return result
        except GenerationCapacity as exc:
            with lock:
                metrics["generation_rejected"] += 1
            return error_response(request_id, exc.status, exc.code, "capacity")
        except DuplicateRequestId:
            return error_response(request_id, 400, "invalid_request_id", "validation")
        except (PromptBudgetExceeded, GenerationContext):
            return error_response(request_id, 400, "prompt_budget_exceeded", "context")
        except (GatewayUnavailable, BackendUnavailable, RetrievalUnavailable, PersistenceOutcomeUnknown,
                psycopg.Error, OSError) as exc:
            with lock:
                metrics["unavailable"] += 1
            outcome_unknown = isinstance(exc, PersistenceOutcomeUnknown) or (
                isinstance(exc, TimeoutError) and request_budget.commit_may_have_started()
            )
            code = "persistence_outcome_unknown" if outcome_unknown else "backend_unavailable"
            return error_response(request_id, 503, code, "infrastructure")
        except (CitationError, InvalidModelOutput):
            return error_response(request_id, 502, "invalid_model_output", "model_output")
        finally:
            deadline.reset(token)
            with lock:
                if not worker_started:
                    reservation_released = True
                    metrics["inflight"] -= 1

    return app
