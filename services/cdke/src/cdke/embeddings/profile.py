"""Pinned CPU-only E5 encoding and the internal embedding response contract."""

from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path

MODEL_ID = "intfloat/multilingual-e5-small"
MODEL_NAME = "multilingual-e5-small"
REVISION = "614241f622f53c4eeff9890bdc4f31cfecc418b3"
DIMENSIONS = 384
MAX_TOKENS = 512
MAX_BATCH = 32
MAX_TEXT = 8192
FILES = {
    "config.json", "model.safetensors", "tokenizer.json", "tokenizer_config.json",
    "special_tokens_map.json", "sentencepiece.bpe.model",
}


def verify_identity(model):
    if (
        model.get("id"), model.get("served_model_name"), model.get("revision"),
        model.get("dimensions"), model.get("max_tokens"),
    ) != (MODEL_ID, MODEL_NAME, REVISION, DIMENSIONS, MAX_TOKENS):
        raise ValueError("Embedding identity differs from pinned E5-small")


def load_manifest(path: Path):
    model = json.loads(path.read_bytes())
    verify_identity(model)
    if set(model["files"]) != FILES:
        raise ValueError("Invalid pinned E5 file set")
    return model


def verify_artifact(folder: Path, model):
    verify_identity(model)
    if set(model["files"]) != FILES:
        raise ValueError("Invalid pinned E5 file set")
    for name, expected in model["files"].items():
        path = folder / name
        if path.is_symlink() or not path.is_file() or path.stat().st_size != expected["size"]:
            raise ValueError(f"Wrong size or missing pinned E5 file: {name}")
        with path.open("rb") as stream:
            actual = hashlib.file_digest(stream, "sha256").hexdigest()
        if actual != expected["sha256"]:
            raise ValueError(f"Pinned E5 SHA-256 mismatch: {name}")


def _vector_norm(vector):
    if not isinstance(vector, list) or len(vector) != DIMENSIONS or any(
        type(value) not in (float, int) or not math.isfinite(value) for value in vector
    ):
        raise ValueError("Invalid E5 vector dimensions or values")
    norm = math.hypot(*vector)
    if norm == 0 or not math.isfinite(norm):
        raise ValueError("Invalid E5 vector norm")
    return norm


def validate_unit_vector(vector):
    if not math.isclose(_vector_norm(vector), 1.0, rel_tol=1e-5):
        raise ValueError("E5 vector is not normalized")


class InvalidEmbeddingInput(ValueError):
    pass


class EmbeddingProfile:
    def __init__(self, model, *, device, encode):
        verify_identity(model)
        if device != "cpu":
            raise ValueError("The E5 profile runs on CPU")
        self.encode = encode

    def embed(self, inputs, *, input_type):
        if input_type not in {"query", "passage"}:
            raise InvalidEmbeddingInput("Embedding input type must be query or passage")
        if not 1 <= len(inputs) <= MAX_BATCH or any(
            not isinstance(text, str) or not text.strip() or len(text) > MAX_TEXT for text in inputs
        ):
            raise InvalidEmbeddingInput("Invalid E5 text batch")
        if any(text.lstrip().casefold().startswith(("query:", "passage:")) for text in inputs):
            raise InvalidEmbeddingInput("Send raw text without an E5 prefix")
        vectors = self.encode([f"{input_type}: {text}" for text in inputs])
        if len(vectors) != len(inputs):
            raise ValueError("Embedding encoder returned the wrong number of vectors")
        data = []
        for index, vector in enumerate(vectors):
            norm = _vector_norm(vector)
            data.append({
                "object": "embedding", "index": index, "embedding": [value / norm for value in vector]
            })
        return {
            "object": "list", "data": data, "model": MODEL_NAME,
            "cdke": {"revision": REVISION, "device": "cpu"},
        }


class E5Encoder:
    def __init__(self, folder: Path, model):
        verify_artifact(folder, model)

        import torch
        from transformers import AutoModel, AutoTokenizer

        self.torch = torch
        self.tokenizer = AutoTokenizer.from_pretrained(
            folder, local_files_only=True, trust_remote_code=False,
        )
        self.model = AutoModel.from_pretrained(
            folder, local_files_only=True, trust_remote_code=False, use_safetensors=True,
        ).to("cpu").eval()

    def __call__(self, texts):
        batch = self.tokenizer(texts, max_length=MAX_TOKENS, padding=True, truncation=True, return_tensors="pt")
        with self.torch.inference_mode():
            output = self.model(**batch)
            hidden = output.last_hidden_state
            mask = batch["attention_mask"].unsqueeze(-1).to(dtype=hidden.dtype)
            vectors = (hidden * mask).sum(dim=1) / mask.sum(dim=1).clamp(min=1)
        return vectors.tolist()
