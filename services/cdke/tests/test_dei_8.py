"""DEI-8 acceptance checks for ranking, evidence and prompt fit."""

from __future__ import annotations

import hashlib
from pathlib import Path
import sys

import pytest

SOURCE_ROOT = Path(__file__).resolve().parents[1] / "src"
sys.path.insert(0, str(SOURCE_ROOT))

from cdke.retrieval.hybrid import fuse_rankings  # noqa: E402
from cdke.retrieval.sufficiency import decide_sufficiency  # noqa: E402


def evidence(record_id="a", version="v1", score=0.8):
    content = "Dataset: Archivo. Publisher: Biblioteca"
    return {
        "id": record_id, "source_id": "source", "source_url": "https://datos.gob.ar/fixture",
        "source_hash": "a" * 64, "content_hash": hashlib.sha256(content.encode()).hexdigest(),
        "corpus_version": version, "content": content,
        "metadata": {"title": "Archivo", "kind": "dataset_publisher_name"}, "vector_score": score,
    }


def test_ac01_duplicate_rank_cannot_inflate_score():
    row = evidence()
    with pytest.raises(ValueError, match="duplicate"):
        fuse_rankings([row, row], [])


def test_ac01_tied_disjoint_signals_and_conflicting_lineage():
    a, b = evidence("a"), evidence("b")
    assert [row["id"] for row in fuse_rankings([b], [{**a, "text_score": 2.0}])] == ["a", "b"]
    with pytest.raises(ValueError, match="provenance"):
        fuse_rankings([a], [{**a, "content_hash": "f" * 64, "text_score": 2.0}])


def test_ac02_accepts_equality_and_rejects_label_inside_notes():
    q = '¿Quién publica "Archivo"?'
    row = evidence()
    assert decide_sufficiency(q, [row], corpus_version="v1", threshold=0.8)["status"] == "sufficient"
    assert decide_sufficiency(q, [row], corpus_version="v1", threshold=0.801)["status"] == "insufficient_evidence"
    notes = {
        **row, "content": "Notas del catálogo. Publisher: valor sin procedencia",
        "metadata": {"title": "Archivo", "kind": "base:0"},
    }
    assert decide_sufficiency(q, [notes], corpus_version="v1", threshold=0.8)["status"] == "insufficient_evidence"


def test_ac02_outage_is_technical():
    from cdke.retrieval.hybrid import PostgresHybridRetriever, RetrievalUnavailable

    class Unavailable:
        def embed(self, *_args, **_kwargs):
            raise OSError("embedding service unavailable")

    with pytest.raises(RetrievalUnavailable, match="E5"):
        PostgresHybridRetriever(None, Unavailable()).search("consulta", corpus_version="v1")


def test_ac02_development_selector_rejects_final_filename(tmp_path):
    from cdke.retrieval.calibration import load_development

    with pytest.raises(ValueError, match="development"):
        load_development(tmp_path / "final.json")


def test_ac03_keeps_full_selected_record_and_checks_both_models():
    from cdke.retrieval.budget import MODEL_ALIASES, PromptBudget, PromptBudgetExceeded

    captured = []

    def counter(messages):
        captured.append(messages)
        return 100

    fit = PromptBudget({name: counter for name in MODEL_ALIASES})
    row = evidence()
    result = fit.prepare("Instrucciones", '¿Quién publica "Archivo"?', row)
    assert captured == [result.messages, result.messages]
    assert result.citation["marker"] == "[1]"
    assert result.citation["id"] == row["id"]
    assert result.citation["source_url"] == row["source_url"]
    assert "[1]" in result.messages[1]["content"]
    assert row["content"] in result.messages[1]["content"]
    assert row["content_hash"] in result.messages[1]["content"]

    counters = dict(zip(MODEL_ALIASES, (lambda _: 100, lambda _: 3905), strict=True))
    with pytest.raises(PromptBudgetExceeded) as error:
        PromptBudget(counters).prepare("Instrucciones", "Pregunta", row)
    assert error.value.code == "prompt_budget_exceeded"
    assert error.value.input_tokens[MODEL_ALIASES[1]] == 3905
