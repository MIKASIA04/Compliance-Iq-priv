"""Deterministic triage of K01-K20 against an isolated RBI KYC paragraph corpus.

This is NOT retrieval evaluation, legal validation, or answer entailment. It only
reports exact phrase presence and lexical coverage candidates for human review.
It never reads/writes the live chunks.json and never connects to graph/vector stores.
Run from Backend:
  python data/eval/audit_kyc_2025_offline_anchors.py --corpus data/eval/kyc_2025_commercial_banks_offline/chunks.json
"""
from __future__ import annotations

import argparse
import csv
import json
import re
from pathlib import Path

EXPECTED_SOURCE_ID = "rbi_kyc_commercial_banks_2025"
EXPECTED_VERSION = "current_consolidated_updated_2026-11-27"
STOPWORDS = {
    "a", "an", "and", "as", "at", "by", "for", "from", "in", "is", "it",
    "of", "on", "or", "the", "to", "under", "was", "were", "which", "with",
}


def normalize(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", str(text).casefold()).strip()


def terms(text: str) -> set[str]:
    return {word for word in normalize(text).split() if len(word) > 1 and word not in STOPWORDS}


def audit(questions: list[dict], corpus: dict) -> dict:
    if corpus.get("corpus_type") != "isolated_offline_evaluation_only":
        raise ValueError("Refusing non-isolated corpus")
    if corpus.get("source_version") != EXPECTED_VERSION:
        raise ValueError("Refusing unexpected source version")
    records = corpus.get("records")
    if not isinstance(records, list) or not records:
        raise ValueError("Corpus has no paragraph records")
    for row in records:
        if row.get("source_id") != EXPECTED_SOURCE_ID:
            raise ValueError("Corpus contains an unexpected source_id")
        if row.get("source_version") != "current_consolidated_updated_2026-11-27_with_amendment_lineage_recorded":
            raise ValueError("Paragraph record has unexpected source version")

    output = []
    for question in questions:
        if question.get("family") != "kyc":
            continue
        qid = question.get("id")
        anchors = question.get("anchors_current") or []
        if not anchors:
            output.append({
                "question_id": qid, "question": question.get("question", ""),
                "anchor": "", "status": "MISSING_CURRENT_ANCHOR",
                "exact_match": False, "best_lexical_coverage": 0.0,
                "candidate_paragraph_index": None, "candidate_paragraph_label": None,
                "candidate_chunk_id": None, "human_review": "REQUIRED",
            })
            continue
        for anchor in anchors:
            anchor_norm = normalize(anchor)
            anchor_terms = terms(anchor)
            ranked = []
            for paragraph in records:
                paragraph_text = paragraph.get("text", "")
                paragraph_norm = normalize(paragraph_text)
                paragraph_terms = terms(paragraph_text)
                coverage = (
                    len(anchor_terms & paragraph_terms) / len(anchor_terms)
                    if anchor_terms else 0.0
                )
                ranked.append((coverage, paragraph_norm == anchor_norm or anchor_norm in paragraph_norm, paragraph))
            ranked.sort(key=lambda item: (item[1], item[0]), reverse=True)
            best_coverage, exact, best = ranked[0]
            candidates = [
                {
                    "paragraph_index": row[2].get("paragraph_index"),
                    "paragraph_label": row[2].get("paragraph_label"),
                    "chunk_id": row[2].get("chunk_id"),
                    "lexical_coverage": round(row[0], 4),
                    "exact_match": bool(row[1]),
                }
                for row in ranked[:3] if row[0] > 0
            ]
            status = "EXACT_PHRASE_PRESENT_REVIEW_CONTEXT" if exact else (
                "LEXICAL_CANDIDATE_REVIEW_CONTEXT" if best_coverage >= 0.50
                else "NO_STRONG_LEXICAL_CANDIDATE"
            )
            output.append({
                "question_id": qid,
                "question": question.get("question", ""),
                "anchor": anchor,
                "status": status,
                "exact_match": bool(exact),
                "best_lexical_coverage": round(best_coverage, 4),
                "candidate_paragraph_index": best.get("paragraph_index") if best_coverage else None,
                "candidate_paragraph_label": best.get("paragraph_label") if best_coverage else None,
                "candidate_chunk_id": best.get("chunk_id") if best_coverage else None,
                "top_candidates_json": json.dumps(candidates, ensure_ascii=False),
                "human_review": "REQUIRED",
            })
    counts = {}
    for row in output:
        counts[row["status"]] = counts.get(row["status"], 0) + 1
    return {
        "audit_type": "OFFLINE_KYC_ANCHOR_LEXICAL_TRIAGE_NOT_LEGAL_VALIDATION",
        "source_id": EXPECTED_SOURCE_ID,
        "source_version": EXPECTED_VERSION,
        "question_count": len({row["question_id"] for row in output}),
        "anchor_record_count": len(output),
        "status_counts": counts,
        "human_semantic_legal_validation": "NOT_PERFORMED",
        "retrieval_evaluation_performed": False,
        "live_corpus_modified": False,
        "neo4j_accessed": False,
        "chromadb_accessed": False,
        "records": output,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--corpus", type=Path, required=True)
    parser.add_argument("--questions", type=Path, default=Path("data/eval/questions.json"))
    parser.add_argument("--json-out", type=Path, default=Path("results/kyc_2025_offline_anchor_triage.json"))
    parser.add_argument("--csv-out", type=Path, default=Path("results/kyc_2025_offline_anchor_triage.csv"))
    args = parser.parse_args()
    corpus = json.loads(args.corpus.read_text(encoding="utf-8"))
    questions = json.loads(args.questions.read_text(encoding="utf-8"))
    result = audit(questions, corpus)
    args.json_out.parent.mkdir(parents=True, exist_ok=True)
    args.csv_out.parent.mkdir(parents=True, exist_ok=True)
    args.json_out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    fields = [key for key in result["records"][0]] if result["records"] else []
    with args.csv_out.open("w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(result["records"])
    print(json.dumps({key: value for key, value in result.items() if key != "records"}, indent=2))
    print(f"Wrote {len(result['records'])} anchor triage rows; human review remains required.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
