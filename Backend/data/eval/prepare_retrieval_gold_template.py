"""Create a blank, non-scored gold-annotation template from the frozen 63-question set.

This does not invent passage IDs, entity applicability, dates, or gold labels.
It writes a CSV that must be completed from source-grounded independent annotation.
Run from Backend:
 python data/eval/prepare_retrieval_gold_template.py --out results/retrieval_gold_annotation_template.csv
"""
from __future__ import annotations

import argparse
import csv
import json
import subprocess
import sys
import tempfile
from pathlib import Path

BACKEND = Path(__file__).resolve().parents[2]
GENERATOR = BACKEND / "data" / "eval" / "make_questions.py"
FIELDS = [
    "question_id", "family", "question", "expected_document_id",
    "expected_entity", "as_of_date", "relevant_passage_ids",
    "source_page_or_paragraph_locator", "annotation_status", "annotator_notes",
]
REGULATORY_FAMILIES = {"kyc", "pmla", "dpdp"}
DOCUMENT_ID_MAP = {"rbi_kyc_2025": "rbi_kyc_commercial_banks_2025"}


def build_rows(questions: list[dict]) -> list[dict]:
    rows = []
    seen = set()
    for question in questions:
        if question.get("family") not in REGULATORY_FAMILIES:
            continue
        qid = question.get("id")
        if not qid or qid in seen:
            raise ValueError(f"Missing or duplicate question ID: {qid!r}")
        seen.add(qid)
        expected_doc = question.get("expected_current_id")
        if not expected_doc:
            raise ValueError(f"Missing expected_current_id for {qid}")
        rows.append({
            "question_id": qid,
            "family": question["family"],
            "question": question["question"],
            "expected_document_id": DOCUMENT_ID_MAP.get(expected_doc, expected_doc),
            "expected_entity": "",
            "as_of_date": "",
            "relevant_passage_ids": "",
            "source_page_or_paragraph_locator": "",
            "annotation_status": "PENDING_INDEPENDENT_SOURCE_ANNOTATION",
            "annotator_notes": "",
        })
    if len(rows) != 51:
        raise ValueError(f"Expected 51 regulatory questions, found {len(rows)}")
    return rows


def load_questions() -> list[dict]:
    with tempfile.TemporaryDirectory(prefix="complianceiq-gold-template-") as tmp:
        output = Path(tmp) / "questions.json"
        subprocess.run(
            [sys.executable, str(GENERATOR), "--questions-only", "--output", str(output)],
            cwd=BACKEND, check=True, capture_output=True, text=True,
        )
        return json.loads(output.read_text(encoding="utf-8"))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    rows = build_rows(load_questions())
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    print(f"Created {len(rows)} pending annotation rows at {args.out}")
    print("No gold passage IDs, entity labels, or as-of dates were inferred.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
