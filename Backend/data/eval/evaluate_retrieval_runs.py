"""Evaluate saved flat/graph retrieval runs against a frozen passage-level gold set.

Input format is intentionally explicit; this script does not call Neo4j, ChromaDB,
Groq, or any live service. It computes metrics only from supplied raw run records.
Run from Backend:
 python data/eval/evaluate_retrieval_runs.py --gold data/eval/retrieval_gold.json --runs data/eval/retrieval_runs.json --out results/retrieval_eval
No result file is bundled or implied by this evaluator.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
from datetime import date
from pathlib import Path

MODES = {"flat_rag", "graph_rag"}
REQUIRED_GOLD = {"question_id", "expected_document_id", "expected_entity", "as_of_date", "relevant_passage_ids"}
REQUIRED_RUN = {"question_id", "mode", "corpus_snapshot_id", "retrieved_passages"}


def _validate_inputs(gold_rows: list[dict], run_rows: list[dict]) -> list[str]:
    errors = []
    gold_ids = set()
    for i, row in enumerate(gold_rows):
        missing = REQUIRED_GOLD - row.keys()
        if missing:
            errors.append(f"gold row {i}: missing {sorted(missing)}")
        qid = row.get("question_id")
        if qid in gold_ids:
            errors.append(f"duplicate gold question_id: {qid}")
        gold_ids.add(qid)
        relevant_ids = row.get("relevant_passage_ids")
        if not isinstance(relevant_ids, list) or not relevant_ids:
            errors.append(f"gold row {i}: relevant_passage_ids must be a non-empty list")
        elif any(not isinstance(pid, str) or not pid.strip() for pid in relevant_ids):
            errors.append(f"gold row {i}: relevant passage IDs must be non-empty strings")
        elif len(set(relevant_ids)) != len(relevant_ids):
            errors.append(f"gold row {i}: duplicate relevant passage IDs")
        for date_field in ("as_of_date",):
            try:
                date.fromisoformat(str(row.get(date_field, "")))
            except ValueError:
                errors.append(f"gold row {i}: {date_field} must be ISO YYYY-MM-DD")
        for text_field in ("expected_document_id", "expected_entity"):
            if not isinstance(row.get(text_field), str) or not row[text_field].strip():
                errors.append(f"gold row {i}: {text_field} must be a non-empty string")
    seen = set()
    for i, row in enumerate(run_rows):
        missing = REQUIRED_RUN - row.keys()
        if missing:
            errors.append(f"run row {i}: missing {sorted(missing)}")
            continue
        qid, mode = row.get("question_id"), row.get("mode")
        if qid not in gold_ids:
            errors.append(f"run row {i}: question_id not present in gold set: {qid}")
        if mode not in MODES:
            errors.append(f"run row {i}: unsupported mode: {mode}")
        key = (qid, mode)
        if key in seen:
            errors.append(f"duplicate run for question/mode: {key}")
        seen.add(key)
        passages = row.get("retrieved_passages")
        if not isinstance(passages, list):
            errors.append(f"run row {i}: retrieved_passages must be a list")
            continue
        seen_passage_ids = set()
        for rank, passage in enumerate(passages, 1):
            if not isinstance(passage, dict) or not {"passage_id", "document_id", "entity", "effective_from", "effective_to"} <= passage.keys():
                errors.append(f"run row {i}: passage at rank {rank} lacks required provenance fields")
                continue
            pid = passage.get("passage_id")
            if not isinstance(pid, str) or not pid.strip():
                errors.append(f"run row {i}: passage at rank {rank} has an invalid passage_id")
            elif pid in seen_passage_ids:
                errors.append(f"run row {i}: duplicate retrieved passage_id {pid!r}")
            else:
                seen_passage_ids.add(pid)
            for field in ("document_id", "entity"):
                if not isinstance(passage.get(field), str) or not passage[field].strip():
                    errors.append(f"run row {i}: passage at rank {rank} has invalid {field}")
            try:
                date.fromisoformat(str(passage.get("effective_from", "")))
            except ValueError:
                errors.append(f"run row {i}: passage at rank {rank} effective_from must be ISO YYYY-MM-DD")
            effective_to = passage.get("effective_to")
            if effective_to is not None:
                try:
                    date.fromisoformat(str(effective_to))
                except ValueError:
                    errors.append(f"run row {i}: passage at rank {rank} effective_to must be ISO YYYY-MM-DD or null")
    if not gold_rows:
        errors.append("gold set is empty")
    if not run_rows:
        errors.append("run set is empty")
    return errors


def _dcg(relevances: list[int]) -> float:
    return sum(rel / math.log2(index + 2) for index, rel in enumerate(relevances))


def score_one(gold: dict, run: dict, k: int = 5) -> dict:
    relevant = set(gold["relevant_passage_ids"])
    retrieved = run["retrieved_passages"][:k]
    ids = [row["passage_id"] for row in retrieved]
    hits = [1 if pid in relevant else 0 for pid in ids]
    hit_count = sum(hits)
    reciprocal_rank = next((1.0 / rank for rank, hit in enumerate(hits, 1) if hit), 0.0)
    ideal_count = min(len(relevant), k)
    ndcg = (_dcg(hits) / _dcg([1] * ideal_count)) if ideal_count else 0.0
    expected_doc = gold["expected_document_id"]
    expected_entity = gold["expected_entity"]
    expected_date = date.fromisoformat(gold["as_of_date"])
    doc_ok = [p["document_id"] == expected_doc for p in retrieved]
    entity_ok = [p["entity"] == expected_entity for p in retrieved]
    date_ok = [date.fromisoformat(p["effective_from"]) <= expected_date and (p["effective_to"] is None or date.fromisoformat(p["effective_to"]) >= expected_date) for p in retrieved]
    return {
        "question_id": gold["question_id"],
        "mode": run["mode"],
        "corpus_snapshot_id": run["corpus_snapshot_id"],
        "retrieved_count_at_k": len(retrieved),
        "relevant_hits_at_k": hit_count,
        "recall_at_k": hit_count / len(relevant),
        "precision_at_k": hit_count / k,
        "reciprocal_rank": reciprocal_rank,
        "ndcg_at_k": ndcg,
        "expected_document_in_top_k": any(doc_ok),
        "expected_entity_in_top_k": any(entity_ok),
        "temporally_eligible_passages_in_top_k": sum(date_ok),
        "top_k_passage_ids_json": json.dumps(ids),
    }


def evaluate(gold_rows: list[dict], run_rows: list[dict], k: int = 5) -> dict:
    errors = _validate_inputs(gold_rows, run_rows)
    if errors:
        raise ValueError("Invalid retrieval evaluation input:\n- " + "\n- ".join(errors))
    gold_by_id = {row["question_id"]: row for row in gold_rows}
    snapshots = {row["corpus_snapshot_id"] for row in run_rows}
    if len(snapshots) != 1:
        raise ValueError("Flat and graph runs must use the same frozen corpus_snapshot_id")
    by_question_mode = {(row["question_id"], row["mode"]): row for row in run_rows}
    missing_pairs = [
        (qid, mode) for qid in gold_by_id for mode in sorted(MODES)
        if (qid, mode) not in by_question_mode
    ]
    if missing_pairs:
        raise ValueError(f"Missing paired mode runs for {len(missing_pairs)} question/mode pairs")
    details = []
    for qid, gold in gold_by_id.items():
        for mode in sorted(MODES):
            details.append(score_one(gold, by_question_mode[(qid, mode)], k))
    aggregates = {}
    for mode in sorted(MODES):
        rows = [row for row in details if row["mode"] == mode]
        n = len(rows)
        aggregates[mode] = {
            "question_count": n,
            "mean_recall_at_k": sum(r["recall_at_k"] for r in rows) / n,
            "mean_precision_at_k": sum(r["precision_at_k"] for r in rows) / n,
            "mrr_at_k": sum(r["reciprocal_rank"] for r in rows) / n,
            "mean_ndcg_at_k": sum(r["ndcg_at_k"] for r in rows) / n,
            "document_accuracy_at_k": sum(r["expected_document_in_top_k"] for r in rows) / n,
            "entity_accuracy_at_k": sum(r["expected_entity_in_top_k"] for r in rows) / n,
            "mean_temporally_eligible_passages_at_k": sum(r["temporally_eligible_passages_in_top_k"] for r in rows) / n,
        }
    return {
        "evaluation_type": "OFFLINE_PASSAGE_RETRIEVAL_METRICS_FROM_SUPPLIED_RAW_RUNS",
        "k": k,
        "question_count": len(gold_rows),
        "corpus_snapshot_id": next(iter(snapshots)),
        "paired_flat_graph": True,
        "answer_generation_evaluated": False,
        "answer_faithfulness_evaluated": False,
        "human_semantic_review_performed": False,
        "live_services_accessed": False,
        "aggregates": aggregates,
        "per_question": details,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gold", type=Path, required=True)
    parser.add_argument("--runs", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--k", type=int, default=5)
    args = parser.parse_args()
    if args.k < 1:
        parser.error("--k must be >= 1")
    gold = json.loads(args.gold.read_text(encoding="utf-8"))
    runs = json.loads(args.runs.read_text(encoding="utf-8"))
    result = evaluate(gold, runs, args.k)
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "summary.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    fields = list(result["per_question"][0])
    with (args.out / "per_question.csv").open("w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(result["per_question"])
    print(json.dumps({key: value for key, value in result.items() if key != "per_question"}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
