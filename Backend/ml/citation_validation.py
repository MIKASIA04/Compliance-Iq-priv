"""Conservative lexical support checks for regulation-grounded answers.

This is a deterministic screening aid, not a semantic entailment model or
legal verification. It flags answer sentences with little vocabulary overlap
with the retrieved evidence so the UI/evaluator can distinguish weakly
supported output from retrieved context.
"""
import re

_STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from",
    "has", "have", "in", "into", "is", "it", "of", "on", "or", "that",
    "the", "their", "this", "to", "under", "was", "were", "what", "when",
    "which", "who", "with", "you", "your", "shall", "must", "may",
}


def _tokens(text):
    return {
        token for token in re.findall(r"[a-z0-9]+", str(text or "").lower())
        if len(token) > 2 and token not in _STOPWORDS
    }


def validate_answer_support(answer, evidence_text, min_overlap=0.12):
    """Return sentence-level lexical overlap flags and an overall status."""
    evidence_tokens = _tokens(evidence_text)
    sentences = [
        part.strip() for part in re.split(r"(?<=[.!?])\\s+", str(answer or ""))
        if part.strip()
    ]
    checks = []
    for sentence in sentences:
        claim_tokens = _tokens(sentence)
        overlap = claim_tokens & evidence_tokens
        ratio = len(overlap) / max(1, len(claim_tokens))
        checks.append({
            "claim": sentence,
            "overlap_ratio": round(ratio, 3),
            "matched_terms": sorted(overlap),
            "supported_lexically": bool(evidence_tokens and claim_tokens and ratio >= min_overlap),
        })

    unsupported = [item for item in checks if not item["supported_lexically"]]
    return {
        "method": "lexical_overlap_screen",
        "is_lexically_supported": bool(checks) and not unsupported,
        "checked_claims": len(checks),
        "unsupported_claims": unsupported,
        "claim_checks": checks,
        "limitation": "Lexical overlap is not semantic entailment and does not establish legal correctness.",
    }
