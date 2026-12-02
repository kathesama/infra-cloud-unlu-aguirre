"""Mask final cells, retain paired judgments privately and build archive-ready metrics."""
from __future__ import annotations

import argparse
import hashlib
import json
import random
import re
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from statistics import mean

from protocol import check_metadata, finite_latency, judge_scores, retrieval_metrics, weighted_kappa

from sealed_inputs import private_directory, read_final_truth, verified_policy

ROOT = Path(__file__).resolve().parent
SERVICE = ROOT.parent


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n",
                    encoding="utf-8", newline="\n")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verified_cells(directory, freeze):
    runs = {alias: read(directory / (alias + ".cells.private.json")) for alias in freeze["model_order"]}
    groups = {}
    for alias, run in runs.items():
        if alias != run["model"] or run["gpu"]["device"] != "NVIDIA GeForce RTX 5090" or run["gpu"]["visible_count"] != 1:
            raise ValueError("Unexpected hardware or model alias")
        for row in run["cells"]:
            key = alias, row["corpus"]
            state = row["disposition"]
            if (key in groups or alias != row["model"] or row["fallback"] or not row["read_only"]
                    or state not in {"valid", "infrastructure", "essential_prompt_overflow"}
                    or row["state_unchanged"] is False):
                raise ValueError("Invalid or repeated cell disposition")
            if state == "valid" and (row["state_unchanged"] is not True or not row["index_identity"]
                                     or not row["effective_gateway"]):
                raise ValueError("Valid cell requires verified runtime and corpus observations")
            groups[key] = row
    if set(groups) != {(model, corpus) for model in freeze["model_order"] for corpus in freeze["corpus_order"]}:
        raise ValueError("Unexpected final model/corpus layout")
    for corpus in freeze["corpus_order"]:
        left, right = [groups[alias, corpus] for alias in freeze["model_order"]]
        if runs[freeze["model_order"][0]]["images"] != runs[freeze["model_order"][1]]["images"]:
            raise ValueError("Deployed application differs by model")
        if left["index_identity"] and right["index_identity"] and left["index_identity"] != right["index_identity"]:
            raise ValueError("Deployed index differs by model")
        if left["disposition"] == right["disposition"] == "valid":
            a = {x["case"]: (x["rank"], x["evidence_hash"]) for x in left["rows"]}
            b = {x["case"]: (x["rank"], x["evidence_hash"]) for x in right["rows"]}
            if a != b or len(a) != 25:
                raise ValueError("Identical retrieval and input evidence could not be established")
    return runs, groups


def align_valid_rows(cell, truth):
    rows = cell["rows"]
    by_case = {row["case"]: row for row in rows}
    if len(rows) != len(by_case) or by_case.keys() != truth.keys():
        raise ValueError("Final cell does not exactly cover the held-out split")
    return [by_case[case_id] for case_id in truth]


def mask(directory, freeze, truth, groups):
    candidates = []
    for (alias, corpus), cell in groups.items():
        if cell["disposition"] != "valid":
            continue
        for row in align_valid_rows(cell, truth):
            if row["http"] == 200:
                candidates.append((alias, corpus, row["case"], row["output"]))
    random.Random(freeze["seed"]).shuffle(candidates)
    index, packet = {}, []
    for ordinal, (alias, corpus, question_id, output) in enumerate(candidates, 1):
        identifier = f"f{ordinal:03}"
        expected = truth[question_id]
        answer = output["answer"]
        if answer:
            answer = re.sub(r"(?i)\b(?:Qwen(?:3)?|Gemma(?:3)?|vLLM)\b", "[model]", answer)
        packet.append({
            "case": identifier, "question": expected["question"], "answerable": expected["answerable"],
            "expected_answer": expected["expected_answer"], "source_url": expected["source_url"],
            "outcome": output["outcome"], "answer": answer,
            "citations": [{"marker": x["marker"], "source_url": x["source_url"]} for x in output["citations"]],
        })
        index[identifier] = {"model": alias, "corpus": corpus, "question_id": question_id}
    if (directory / "final.masked.json").exists():
        raise ValueError("Existing frozen mask cannot be replaced")
    write(directory / "final.mask.private.json", index)
    write(directory / "final.masked.json", packet)
    print(json.dumps({"masked_responses": len(packet), "seed": freeze["seed"],
                      "valid_cells": sum(row["disposition"] == "valid" for row in groups.values())}))


def build_archive(directory, freeze, truth, runs, groups):
    identifiers = read(directory / "final.mask.private.json")
    valid_rows = {key: align_valid_rows(cell, truth) for key, cell in groups.items()
                  if cell["disposition"] == "valid"}
    expected = Counter((alias, corpus, row["case"])
                       for (alias, corpus), rows in valid_rows.items()
                       for row in rows if row["http"] == 200)
    masked = Counter((item["model"], item["corpus"], item["question_id"]) for item in identifiers.values())
    if masked != expected:
        raise ValueError("Masked response coverage differs from the valid cells")
    primary, independent, agreement = {}, {}, None
    if identifiers:
        primary = judge_scores(identifiers, read(directory / "final.primary.json"))
        independent = judge_scores(identifiers, read(directory / "final.independent.json"))
        agreement = weighted_kappa([primary[key]["overall"] for key in identifiers],
                                   [independent[key]["overall"] for key in identifiers])
    overlaps = [key for key in identifiers if primary[key]["scores"] != independent[key]["scores"]]
    write(directory / "final.disagreements.private.json", [
        {"id": key, "primary": primary[key], "independent": independent[key]} for key in overlaps
    ])

    version = "freeze-" + digest(ROOT / "freeze.json")[:12]
    run_id = "dei9-" + datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    base = directory / "archive"
    tokenizers = read(SERVICE / "models/generation-tokenizers.json")
    policy = read(ROOT / "sufficiency-policy.json")
    results = []
    for (alias, corpus), cell in groups.items():
        run = runs[alias]
        rows = valid_rows.get((alias, corpus), cell["rows"])
        provenance = read(SERVICE / "corpus" / "manifests" / (corpus + ".json"))
        manifest = tokenizers[alias]
        metadata = check_metadata({
            "run_id": run_id, "config_version": version,
            "observed_utc": run["observedUtc"], "application": {"image_digest": run["images"]["cdke-api"], "api": "UNLu CDKE FastAPI"},
            "backend": "GKE PostgreSQL with pgvector and protected on-premises Cloudflare gateway",
            "prompt_sha256": policy["prompt_sha256"], "protocol_sha256": digest(ROOT / "freeze.json"),
            "rubric_sha256": freeze["hashes"]["sealed_rubric"],
            "embedding": {"id": policy["embedding_model_id"], "revision": policy["embedding_revision"],
                          "image_digest": run["images"]["cdke-e5"]},
            "model": {"alias": alias, "gateway_observed": bool(cell["effective_gateway"]), **cell["effective_gateway"]},
            "runtime": run["gpu"], "driver": run["driver"],
            "quantization": "AWQ 4 bits, group 128" if alias.startswith("qwen") else "GPTQ 4 bits, group 128",
            "corpus": {"version": corpus, "snapshot_identity": provenance["source_manifest_sha256"]},
            "index": {**(cell["index_identity"] or {}),
                      "live_probe_observed": bool(cell["index_identity"]),
                      "projection_sha256": provenance["index_sha256"]},
            "parameters": {"temperature": 0, "max_tokens": 192, "stream": False, "fallback": False, "evaluation_mode": True},
            "tokenizer": {"revision": manifest["revision"], "files": manifest["files"]},
            "template": {"file": manifest["template_file"], "sha256": manifest["files"][manifest["template_file"]]["sha256"]},
            "retrieval": {key: policy[key] for key in ("decision", "retrieval_limit", "branch_limit", "rrf_k", "similarity_threshold")},
            "context": {"max_tokens": 4096, "reserved_output_tokens": 192, "budget_checked_for_both_models": True},
            "judges": freeze["judges"], "seed": freeze["seed"], "disposition": cell["disposition"],
        })
        write(base / "runs" / version / run_id / alias / corpus / "metadata.json", metadata)
        valid = cell["disposition"] == "valid"
        summary = {"model": alias, "corpus": corpus, "disposition": cell["disposition"],
                   "attempted_or_retained": len(rows)}
        if valid:
            members = [key for key, link in identifiers.items() if link["model"] == alias and link["corpus"] == corpus]
            predictions = [row for row in rows if row["http"] == 200]
            answers = [row for row in predictions if row["output"]["outcome"] == "answered"]
            absent = [row for row in predictions if not truth[row["case"]]["answerable"]]
            abstained = [row for row in predictions if row["output"]["outcome"] == "abstained"]
            summary.update({
                "retrieval": retrieval_metrics(list(truth.values()), [row["rank"] for row in rows]),
                "answered": len(answers), "abstained": len(abstained),
                "correct_abstentions_of_5": sum(row["output"]["outcome"] == "abstained" and
                                              row["output"]["answer"] is None and not row["output"]["citations"] for row in absent),
                "incorrect_abstentions_on_answerable": sum(truth[row["case"]]["answerable"] for row in abstained),
                "verified_expected_citations": sum(any(citation["source_id"] == truth[row["case"]]["source_id"]
                                                       for citation in row["output"]["citations"]) for row in answers),
                "typed_model_output_errors": sum(row["http"] == 502 for row in rows),
                "latency_seconds_all_http_200": finite_latency([row["duration_seconds"] for row in predictions]),
                "latency_seconds_answered": finite_latency([row["duration_seconds"] for row in answers]),
                "paired_judgments": len(members),
                "primary_rubric_mean": mean(primary[key]["overall"] for key in members) if members else None,
                "independent_rubric_mean": mean(independent[key]["overall"] for key in members) if members else None,
            })
        results.append(summary)
    all_valid = all(row["disposition"] == "valid" for row in results)
    report = {"run_id": run_id, "config_version": version, "results": results,
              "quadratic_weighted_kappa": agreement, "dimension_disagreement_count": len(overlaps),
              "paired_judgments": len(identifiers), "rubric_agreement_threshold": 0.61,
              "grading": "independent agent-performed", "all_four_cells_valid": all_valid,
              "primary_ranking_permitted": all_valid and agreement is not None and agreement >= 0.61}
    write(base / "configurations" / version / "configuration.json", {
        "version": version, "frozen_protocol": freeze, "sufficiency": policy, "tokenizers": tokenizers,
        "prompt_sha256": policy["prompt_sha256"],
    })
    write(base / "runs" / version / run_id / "results.json", report)
    write(directory / "results.safe.json", report)
    print(json.dumps({"run_id": run_id, "version": version, "cells": len(results),
                      "paired": len(identifiers), "qwk": agreement, "disagreements": len(overlaps)}))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=("mask", "archive"))
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    directory = private_directory(args.directory)
    freeze = verified_policy()
    truth = {row["id"]: row for row in read_final_truth(directory / "sealed-final.private.json")}
    runs, cells = verified_cells(directory, freeze)
    if args.action == "mask":
        mask(directory, freeze, truth, cells)
    else:
        build_archive(directory, freeze, truth, runs, cells)


if __name__ == "__main__":
    main()
