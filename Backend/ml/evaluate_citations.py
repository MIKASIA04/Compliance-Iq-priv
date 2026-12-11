"""
Legacy 18-question Flat RAG / GraphRAG citation comparison.

This is a live integration evaluation, not an offline unit test. It may contact
configured retrieval services. It is disabled unless the operator explicitly
sets COMPLIANCEIQ_ENABLE_LIVE_CITATION_EVAL=1 after reviewing the safety notes.

Run from Backend only in an approved, isolated environment:
    COMPLIANCEIQ_ENABLE_LIVE_CITATION_EVAL=1 python -m ml.evaluate_citations

The question IDs are legacy and include rbi_kyc_2023; reconcile them with the
current corpus before interpreting any score.
"""
import os

QUESTIONS = [
    {"question": "What documents are required to open an account for a company?", "expected_regulation_id": "rbi_kyc_2023"},
    {"question": "What documents are required to open an account for a partnership firm?", "expected_regulation_id": "rbi_kyc_2023"},
    {"question": "What documents are required to open an account for a trust?", "expected_regulation_id": "rbi_kyc_2023"},
    {"question": "What documents are required for an unincorporated association?", "expected_regulation_id": "rbi_kyc_2023"},
    {"question": "What are the KYC requirements for opening a bank account?", "expected_regulation_id": "rbi_kyc_2023"},
    {"question": "What is customer due diligence in KYC?", "expected_regulation_id": "rbi_kyc_2023"},
    {"question": "What is the offence of money-laundering under PMLA?", "expected_regulation_id": "pmla_2002"},
    {"question": "What records must a reporting entity maintain under PMLA?", "expected_regulation_id": "pmla_2002"},
    {"question": "What is enhanced due diligence under PMLA?", "expected_regulation_id": "pmla_2002"},
    {"question": "What powers does the Director have to impose fines under PMLA?", "expected_regulation_id": "pmla_2002"},
    {"question": "What are the obligations of reporting entities under PMLA?", "expected_regulation_id": "pmla_2002"},
    {"question": "What is the burden of proof under PMLA?", "expected_regulation_id": "pmla_2002"},
    {"question": "What is a Data Fiduciary under the DPDP Act?", "expected_regulation_id": "dpdp_2023"},
    {"question": "What is a Data Principal under the DPDP Act?", "expected_regulation_id": "dpdp_2023"},
    {"question": "What is personal data under the DPDP Act?", "expected_regulation_id": "dpdp_2023"},
    {"question": "What is a personal data breach under the DPDP Act?", "expected_regulation_id": "dpdp_2023"},
    {"question": "When can personal data be processed under the DPDP Act?", "expected_regulation_id": "dpdp_2023"},
    {"question": "What information must a notice to a Data Principal contain?", "expected_regulation_id": "dpdp_2023"},
]

def evaluate_citation(citation, expected_id, graph_mode):
    exists = int(bool(citation))
    if not exists:
        return 0, 0, 0, 0
    if not isinstance(citation, dict):
        raise TypeError("citation must be a mapping or None")
    original_id = citation.get("original_regulation_id", "")
    current_id = citation.get("current_regulation_id", "")
    status = citation.get("status", "")
    if not isinstance(status, str):
        raise TypeError("citation status must be a string")
    relevant = int(original_id == expected_id or current_id == expected_id)
    current = int(bool(current_id) and status.strip().lower() == "current") if graph_mode else 0
    return exists, current, relevant, int(exists and current and relevant)

def run_evaluation(graph_mode):
    # Delayed import keeps the default safety guard independent of live services.
    from ml.chatbot import answer_question
    results = []
    mode_name = "GraphRAG" if graph_mode else "Flat RAG"
    print("\n" + "=" * 80)
    print(f"{mode_name} EVALUATION")
    print("=" * 80)
    for index, item in enumerate(QUESTIONS, start=1):
        question, expected_id = item["question"], item["expected_regulation_id"]
        try:
            result = answer_question(question, use_graph=graph_mode)
            citations = result.get("citations", [])
            selected = next((c for c in citations if
                c.get("original_regulation_id") == expected_id or
                c.get("current_regulation_id") == expected_id), None)
            if selected is None and citations:
                selected = citations[0]
            exists, current, relevant, all_three = evaluate_citation(selected, expected_id, graph_mode)
            row = {"exists": exists, "current": current, "relevant": relevant, "all_three": all_three, "error": False}
            print(f"\n[{index:02d}] {question}")
            print(f"Expected: {expected_id}")
            print(" | ".join(f"{key}={value}" for key, value in row.items()))
            print("Citation:", selected if selected else "NONE")
        except Exception as exc:
            print(f"\n[{index:02d}] {question}\nERROR: {exc}")
            row = {"exists": 0, "current": 0, "relevant": 0, "all_three": 0, "error": True}
        results.append(row)
    return results

def percentage(results, key):
    valid = [row for row in results if not row.get("error", False)]
    return sum(row[key] for row in valid) / len(valid) * 100 if valid else 0.0

def print_summary(flat_results, graph_results):
    print("\n" + "=" * 80)
    print("LEGACY CITATION QUALITY SUMMARY — NOT VALID FOR MANUSCRIPT UNTIL RE-BASELINED")
    print("=" * 80)
    flat_errors = sum(row.get("error", False) for row in flat_results)
    graph_errors = sum(row.get("error", False) for row in graph_results)
    flat_valid = len(flat_results) - flat_errors
    graph_valid = len(graph_results) - graph_errors
    print(f"Evaluation errors (excluded from metric denominators): Flat={flat_errors}, Graph={graph_errors}")
    print(f"Successful responses: Flat={flat_valid}/{len(flat_results)}, Graph={graph_valid}/{len(graph_results)}")
    for label, key in [("Citation exists", "exists"), ("Current-version identified", "current"),
                       ("Citation relevant", "relevant"), ("All three", "all_three")]:
        print(f"{label:30s}{percentage(flat_results, key):14.1f}%{percentage(graph_results, key):14.1f}%")

def main():
    if os.environ.get("COMPLIANCEIQ_ENABLE_LIVE_CITATION_EVAL") != "1":
        raise SystemExit(
            "Blocked: this legacy evaluator may contact live retrieval services. "
            "Review Backend/review/RETRIEVAL_EVALUATION_READINESS_2026-12-08.md "
            "and explicitly set COMPLIANCEIQ_ENABLE_LIVE_CITATION_EVAL=1 only "
            "in an approved isolated environment."
        )
    print(f"Legacy question count: {len(QUESTIONS)}")
    flat_results = run_evaluation(graph_mode=False)
    graph_results = run_evaluation(graph_mode=True)
    print_summary(flat_results, graph_results)

if __name__ == "__main__":
    main()