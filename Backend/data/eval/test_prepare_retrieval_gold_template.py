from data.eval.prepare_retrieval_gold_template import build_rows


def _questions():
    rows = []
    for family, count, prefix, doc in [
        ("kyc", 20, "K", "rbi_kyc_2025"),
        ("pmla", 15, "P", "pmla_2002"),
        ("dpdp", 16, "D", "dpdp_2023"),
    ]:
        for i in range(1, count + 1):
            rows.append({
                "id": f"{prefix}{i:02d}", "family": family,
                "question": f"Question {prefix}{i:02d}?",
                "expected_current_id": doc,
            })
    return rows


def test_builds_51_pending_rows_without_fabricating_gold_labels():
    rows = build_rows(_questions())
    assert len(rows) == 51
    assert {row["annotation_status"] for row in rows} == {
        "PENDING_INDEPENDENT_SOURCE_ANNOTATION"
    }
    assert all(row["expected_entity"] == "" for row in rows)
    assert all(row["as_of_date"] == "" for row in rows)
    assert all(row["relevant_passage_ids"] == "" for row in rows)
    assert all(row["source_page_or_paragraph_locator"] == "" for row in rows)


def test_rejects_duplicate_question_ids():
    questions = _questions()
    questions[1]["id"] = questions[0]["id"]
    try:
        build_rows(questions)
    except ValueError as exc:
        assert "duplicate" in str(exc)
    else:
        raise AssertionError("Duplicate IDs should be rejected")
