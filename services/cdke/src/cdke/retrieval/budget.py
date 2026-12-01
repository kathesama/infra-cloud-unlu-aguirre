"""Apply the same cited record and context limit across both pinned model templates."""

from __future__ import annotations

from dataclasses import dataclass
import hashlib
import json

MODEL_ALIASES = ("qwen3-14b-awq", "gemma-3-12b-gptq-4b-128g")
CONTEXT_TOKENS = 4096
OUTPUT_TOKENS = 192


class PromptBudgetExceeded(ValueError):
    code = "prompt_budget_exceeded"

    def __init__(self, input_tokens):
        self.input_tokens = input_tokens
        super().__init__("The essential cited prompt exceeds the shared model context")


@dataclass(frozen=True)
class PreparedPrompt:
    messages: list[dict[str, str]]
    citation: dict[str, str]
    input_tokens: dict[str, int]


class PromptBudget:
    def __init__(self, counters):
        if set(counters) != set(MODEL_ALIASES):
            raise ValueError("Both pinned model counters are required")
        self.counters = dict(counters)

    def prepare(self, instructions, question, selected):
        fields = ("id", "source_id", "source_url", "source_hash", "content_hash", "corpus_version")
        citation = {field: selected[field] for field in fields}
        citation["marker"] = "[1]"
        if hashlib.sha256(selected["content"].encode()).hexdigest() != citation["content_hash"]:
            raise ValueError("Selected evidence content hash differs")
        reference = {key: citation[key] for key in ("source_id", "source_url", "content_hash")}
        evidence = "[1] " + json.dumps(reference, ensure_ascii=False, sort_keys=True) + "\n" + selected["content"]
        messages = [
            {"role": "system", "content": instructions.strip()},
            {"role": "user", "content": f"Question: {question}\nEvidence: {evidence}"},
        ]
        counts = {alias: self.counters[alias](messages) for alias in MODEL_ALIASES}
        if any(type(count) is not int or count <= 0 for count in counts.values()):
            raise ValueError("Tokenizer returned an invalid count")
        if any(count + OUTPUT_TOKENS > CONTEXT_TOKENS for count in counts.values()):
            raise PromptBudgetExceeded(counts)
        return PreparedPrompt(messages, citation, counts)


def load_token_counters(root, manifest_path):
    from transformers import AutoTokenizer

    manifest = json.loads(manifest_path.read_bytes())
    if set(manifest) != set(MODEL_ALIASES):
        raise ValueError("Tokenizer manifest differs from pinned model pair")

    def load(record):
        folder = root / record["folder"]
        for name, identity in record["files"].items():
            path = folder / name
            with path.open("rb") as handle:
                if hashlib.file_digest(handle, "sha256").hexdigest() != identity["sha256"]:
                    raise ValueError("Pinned generation tokenizer input SHA-256 differs")
        # Restrict a tokenizer load to the explicitly verified input files.
        from tempfile import TemporaryDirectory
        from pathlib import Path
        from shutil import copyfile

        with TemporaryDirectory(prefix="cdke-tokenizer-") as path:
            isolated = Path(path)
            for name, identity in record["files"].items():
                target = isolated / name
                copyfile(folder / name, target)
                with target.open("rb") as handle:
                    if hashlib.file_digest(handle, "sha256").hexdigest() != identity["sha256"]:
                        raise ValueError("Generation tokenizer changed while preparing isolated files")
            template = json.loads((isolated / record["template_file"]).read_bytes())["chat_template"]
            tokenizer = AutoTokenizer.from_pretrained(
                isolated, local_files_only=True, trust_remote_code=False,
            )
        if not isinstance(template, str) or not template:
            raise ValueError("Invalid pinned chat template")

        def count(messages):
            return len(tokenizer.apply_chat_template(
                messages, chat_template=template, tokenize=True, add_generation_prompt=True,
            ))

        return count

    return {alias: load(manifest[alias]) for alias in MODEL_ALIASES}
