"""Authenticated generation transport with a total deadline and circuit breaker."""
from __future__ import annotations

import asyncio
from contextlib import asynccontextmanager
import re
from threading import Lock
from time import monotonic
from urllib.parse import urlsplit

from anyio import from_thread
import httpx

from cdke.request_deadline import time_left


class GatewayUnavailable(RuntimeError):
    pass


class InvalidModelOutput(RuntimeError):
    pass


class GenerationCapacity(RuntimeError):
    def __init__(self, code, status):
        self.code, self.status = code, status
        super().__init__(code)


class GenerationContext(RuntimeError):
    pass


class GatewayClient:
    def __init__(self, base_url, token, models, *, access=None, timeout_s=60.0, failure_threshold=2,
                 cooldown_s=30, clock=monotonic, transport=None):
        url = urlsplit(base_url)
        if (url.scheme not in {"http", "https"} or not url.hostname or url.username or url.password
                or url.query or url.fragment or url.path not in {"", "/"} or not token or not models
                or not 0 < timeout_s <= 60 or cooldown_s <= 0 or failure_threshold < 1):
            raise ValueError("Invalid gateway configuration")
        if access and (url.scheme != "https" or len(access) != 2 or not all(access)):
            raise ValueError("Access credentials require an HTTPS origin")
        self.url = base_url.rstrip("/")
        self.headers = {"Authorization": f"Bearer {token}"}
        if access:
            self.headers.update({"CF-Access-Client-Id": access[0], "CF-Access-Client-Secret": access[1]})
        self.models = models
        self.timeout_s, self.failure_threshold, self.cooldown_s = timeout_s, failure_threshold, cooldown_s
        self.clock, self.transport = clock, transport
        self.lock = Lock()
        self.failures, self.epoch = 0, 0
        self.open_until = None
        self.probe = False
        self.client = None
        self.active_model = None

    @asynccontextmanager
    async def lifespan(self, _app):
        self.model_lock = asyncio.Lock()
        async with httpx.AsyncClient(base_url=self.url, transport=self.transport,
                                     timeout=self.timeout_s, trust_env=False) as client:
            self.client = client
            try:
                yield
            finally:
                self.client = None
                self.active_model = None

    def _admit(self):
        with self.lock:
            if self.open_until is not None:
                if self.clock() < self.open_until or self.probe:
                    raise GatewayUnavailable("Generation circuit open")
                self.probe = True
            return self.epoch

    def _finish(self, epoch, failed):
        with self.lock:
            if epoch != self.epoch:
                return
            probe = self.probe
            self.probe = False
            if failed:
                self.failures += 1
                if probe or self.failures >= self.failure_threshold:
                    self.open_until = self.clock() + self.cooldown_s
                    self.epoch += 1
            else:
                self.failures = 0
                self.open_until = None

    @staticmethod
    def _identity(identity, expected):
        return isinstance(identity, dict) and all(identity.get(k) == v for k, v in expected.items())

    async def _request(self, model, messages, request_id):
        expected = self.models[model]
        headers = {**self.headers, "X-Request-ID": request_id}
        client = self.client
        if client is None:
            raise GatewayUnavailable("Generation transport is not initialized")
        async with asyncio.timeout(time_left(self.timeout_s)):
            async with self.model_lock:
                if self.active_model != model:
                    discovered = await client.get("/v1/models", headers=headers)
                    if discovered.status_code != 200:
                        raise GatewayUnavailable("Generation model discovery failed")
                    active, = discovered.json()["data"]
                    if active["id"] != model or not self._identity(active["cdke"], expected):
                        raise GatewayUnavailable("Requested model is not the active pinned profile")
                    self.active_model = model
            response = await client.post("/v1/chat/completions", headers=headers, json={
                "model": model, "messages": messages, "temperature": 0, "max_tokens": 192, "stream": False,
            })
        if response.status_code in {400, 429, 502, 504}:
            code = response.json().get("error", {}).get("code")
            if response.status_code == 429 and code in {"queue_full", "runtime_capacity"}:
                raise GenerationCapacity(code, 429)
            if response.status_code == 504 and code == "queue_timeout":
                raise GenerationCapacity(code, 504)
            if response.status_code == 400 and code == "token_budget_exceeded":
                raise GenerationContext("Generation context exceeded")
            if response.status_code == 502 and code in {"invalid_runtime_response", "incomplete_runtime_response"}:
                raise InvalidModelOutput("Invalid generation response")
        if response.status_code != 200:
            raise GatewayUnavailable("Generation service unavailable")
        data = response.json()
        identity = data["cdke"]
        if (data["model"] != model or not self._identity(identity, expected)
                or response.headers.get("X-Request-ID") != request_id or identity["request_id"] != request_id):
            raise GatewayUnavailable("Generation identity or correlation differs")
        choice, = data["choices"]
        content = choice["message"]["content"]
        if not isinstance(content, str) or choice["finish_reason"] != "stop":
            raise InvalidModelOutput("Generation did not return a complete answer")
        answer = re.sub(r"\A\s*<think>\s*</think>\s*", "", content).strip()
        if not answer or re.search(r"</?think\b", answer, re.IGNORECASE):
            raise InvalidModelOutput("Invalid answer content")
        usage = {key: data["usage"][key] for key in ("prompt_tokens", "completion_tokens", "total_tokens")}
        if (any(type(value) is not int or value < 0 for value in usage.values())
                or usage["total_tokens"] != usage["prompt_tokens"] + usage["completion_tokens"]):
            raise InvalidModelOutput("Invalid generation usage")
        return answer, {"request_id": request_id, "model": model, **expected, "usage": usage}

    async def _generate(self, model, messages, request_id):
        if model not in self.models:
            raise ValueError("Unknown pinned generation model")
        epoch = self._admit()
        try:
            result = await self._request(model, messages, request_id)
        except (GenerationCapacity, GenerationContext, InvalidModelOutput):
            self._finish(epoch, failed=False)
            raise
        except asyncio.CancelledError:
            self._finish(epoch, failed=True)
            raise
        except (GatewayUnavailable, httpx.HTTPError, OSError, ValueError, TypeError, KeyError, AttributeError) as error:
            if self.active_model == model:
                self.active_model = None
            self._finish(epoch, failed=True)
            raise GatewayUnavailable("Generation dependency unavailable") from error
        self._finish(epoch, failed=False)
        return result

    def generate(self, *, model, messages, request_id):
        return from_thread.run(self._generate, model, messages, request_id)
