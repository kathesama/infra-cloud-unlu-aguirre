"""HTTP client for internal E5 and response verification shared by index and retrieval."""

from __future__ import annotations

import httpx

from cdke.embeddings.profile import MODEL_NAME, REVISION, validate_unit_vector
from cdke.request_deadline import time_left


class EmbeddingsClient:
    def __init__(self, url: str, transport=None):
        self.client = httpx.Client(
            base_url=url, timeout=httpx.Timeout(35.0, connect=3.0),
            transport=transport, trust_env=False,
        )

    def close(self):
        self.client.close()

    def embed(self, texts, *, input_type):
        timeout = time_left(35.0)
        response = self.client.post(
            "/v1/embeddings", json={"model": MODEL_NAME, "input_type": input_type, "input": texts},
            timeout=httpx.Timeout(timeout, connect=min(timeout, 3.0)),
        )
        response.raise_for_status()
        body = response.json()
        if not isinstance(body, dict):
            raise ValueError("Unexpected E5 response object")
        if body.get("model") != MODEL_NAME or body.get("cdke") != {"revision": REVISION, "device": "cpu"}:
            raise ValueError("Embedding service differs from pinned E5-small on CPU")
        data = body.get("data")
        if body.get("object") != "list" or not isinstance(data, list) or len(data) != len(texts):
            raise ValueError("Unexpected E5 batch result")
        vectors = []
        for index, item in enumerate(data):
            if not isinstance(item, dict) or item.get("index") != index or item.get("object") != "embedding":
                raise ValueError("Unexpected E5 batch result order")
            vector = item.get("embedding")
            validate_unit_vector(vector)
            vectors.append(vector)
        return vectors
