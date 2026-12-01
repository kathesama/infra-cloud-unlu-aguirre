"""DEI-66 embedding profile behavior and stable identities."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

SOURCE_ROOT = Path(__file__).resolve().parents[1] / "src"
if SOURCE_ROOT.is_dir():
    sys.path.insert(0, str(SOURCE_ROOT))

from cdke.embeddings.profile import EmbeddingProfile  # noqa: E402

PINNED_REVISION = "614241f622f53c4eeff9890bdc4f31cfecc418b3"
MODEL = {
    "id": "intfloat/multilingual-e5-small",
    "revision": PINNED_REVISION,
    "served_model_name": "multilingual-e5-small",
    "dimensions": 384,
    "max_tokens": 512,
}


def test_ac01_rejects_unpinned_revision():
    with pytest.raises(ValueError, match="pinned"):
        EmbeddingProfile({**MODEL, "revision": "unverified"}, device="cpu", encode=lambda _: [])


@pytest.mark.parametrize("text", ["query: pregunta", " passage: dato", "QUERY: palabra"])
def test_ac01_rejects_preapplied_prefix_before_encoding(text):
    def encoder(_):
        pytest.fail("The encoder received a prefixed input")

    profile = EmbeddingProfile(MODEL, device="cpu", encode=encoder)
    with pytest.raises(ValueError, match="prefix"):
        profile.embed([text], input_type="passage")


def test_ac01_uses_prefix_and_returns_the_pinned_unit_vector():
    seen = []

    def encoder(texts):
        seen.extend(texts)
        return [[3.0, 4.0] + [0.0] * 382 for _ in texts]

    profile = EmbeddingProfile(MODEL, device="cpu", encode=encoder)
    query = profile.embed(["Pregunta"], input_type="query")
    passage = profile.embed(["Documento"], input_type="passage")
    assert seen == ["query: Pregunta", "passage: Documento"]
    assert query["data"][0]["embedding"] == [0.6, 0.8] + [0.0] * 382
    assert passage["model"] == MODEL["served_model_name"]
    assert passage["cdke"] == {"device": "cpu", "revision": PINNED_REVISION}


@pytest.mark.parametrize("vector", [[1.0], [0.0] * 384, [float("nan")] + [1.0] * 383])
def test_ac01_rejects_an_invalid_encoder_vector(vector):
    profile = EmbeddingProfile(MODEL, device="cpu", encode=lambda _: [vector])
    with pytest.raises(ValueError, match="vector"):
        profile.embed(["Pregunta"], input_type="query")
