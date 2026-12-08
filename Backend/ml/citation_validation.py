"""Claim-level citation screening for ComplianceIQ.

This module checks that each answer sentence has at least one citation and
that cited evidence has lexical support for the sentence. It is a conservative
screening layer, not semantic entailment or legal verification.
"""
import re
_STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "been", "being", "by",
    "for", "from", "has", "have", "had", "in", "into", "is", "it",
    "of", "on", "or", "that", "the", "their", "this", "to", "under",
    "was", "were", "what", "when", "which", "who", "with", "you",
    "your", "shall", "must", "may", "can", "could", "would", "should",
    "will", "not", "than", "then", "there", "these", "those",
}
_CITATION_RE = re.compile(r"\[([^\[\]]{2,160})\]|\(([^()]{2,160})\)")


def _tokens(text):
    return {
        token for token in re.findall(r"[a-z0-9]+", str(text or "").lower())
        if len(token) > 2 and token not in _STOPWORDS
    }


def _sentences(text):
    # Avoid treating decimal points and common legal abbreviations as sentence ends.
    text = re.sub(r"\b(?:No| nos|Dr|Mr|Mrs|Ms|Sec|S|Art|cl)\.", lambda m: m.group(0).replace(".", "<DOT>"), str(text or ""), flags=re.I)
    parts = re.split(r"(?<=[.!?])\s+|\n+", text)
    return [p.replace("<DOT>", ".").strip() for p in parts if p.strip()]


def _citation_labels(sentence):
    """Extract bracket citations and citation-shaped parenthetical references.

    Ordinary prose parentheses must not make a claim appear cited.
    """
    labels = []
    for match in _CITATION_RE.finditer(sentence):
        square_label, paren_label = match.groups()
        label = (square_label or paren_label or "").strip()
        if not label:
            continue
        if paren_label and not re.search(
            r"\\b(?:section|sec\\.?|rule|article|art\\.?|clause|paragraph|schedule|regulation|direction|circular|notification|order|guideline|rbi|pmla|dpdp|act)\\b|§|\\b(?:19|20)\\d{2}\\b",
            label,
            flags=re.I,
        ):
            continue
        labels.append(label)
    return labels


def validate_answer_support(answer, evidence_text, min_overlap=0.12, evidence_by_citation=None):
    """Return claim-level lexical support, citation presence and citation mapping.

    evidence_by_citation maps a citation label or source identifier to text.
    When it is absent, aggregate evidence can be checked, but individual
    citation-to-source attribution is reported as unverified.
    """
    evidence_by_citation = evidence_by_citation or {}
    aggregate_tokens = _tokens(evidence_text)
    evidence_norm = {str(k).casefold(): str(v or "") for k, v in evidence_by_citation.items()}
    checks = []

    for sentence in _sentences(answer):
        labels = _citation_labels(sentence)
        claim = re.sub(r"\[[^\[\]]+\]|\([^()]+\)", "", sentence).strip()
        claim_tokens = _tokens(claim)
        aggregate_overlap = claim_tokens & aggregate_tokens
        ratio = len(aggregate_overlap) / max(1, len(claim_tokens))

        matched_sources = []
        citation_support = []
        for label in labels:
            candidate = evidence_norm.get(label.casefold())
            if candidate is None:
                # Permit a citation label to match a source key by containment.
                candidate = next((v for k, v in evidence_norm.items()
                                  if k in label.casefold() or label.casefold() in k), None)
            if candidate is None:
                citation_support.append({"citation": label, "mapped": False, "supported_lexically": False})
                continue
            source_tokens = _tokens(candidate)
            source_overlap = claim_tokens & source_tokens
            source_ratio = len(source_overlap) / max(1, len(claim_tokens))
            supported = bool(claim_tokens and source_tokens and source_ratio >= min_overlap)
            citation_support.append({
                "citation": label, "mapped": True,
                "overlap_ratio": round(source_ratio, 3),
                "matched_terms": sorted(source_overlap),
                "supported_lexically": supported,
            })
            if supported:
                matched_sources.append(label)

        has_citation = bool(labels)
        mapped_citation = bool(labels) and all(item["mapped"] for item in citation_support)
        claim_supported = bool(claim_tokens and aggregate_tokens and ratio >= min_overlap)
        if evidence_by_citation and has_citation:
            claim_supported = bool(matched_sources)

        checks.append({
            "claim": sentence,
            "citation_labels": labels,
            "has_citation": has_citation,
            "citation_mapped": mapped_citation,
            "overlap_ratio": round(ratio, 3),
            "matched_terms": sorted(aggregate_overlap),
            "supported_lexically": claim_supported,
            "citation_checks": citation_support,
        })

    unsupported = [item for item in checks if not item["supported_lexically"]]
    missing_citations = [item for item in checks if not item["has_citation"]]
    # Mapping is an all-citations condition, not an any-citation condition.
    # A sentence with one mapped and one unknown citation must still be
    # surfaced for review.
    unmapped_citation_items = [
        {
            "claim": item["claim"],
            "citation": citation_check["citation"],
        }
        for item in checks
        for citation_check in item["citation_checks"]
        if not citation_check["mapped"]
    ]
    unmapped_citations = [
        item for item in checks if item["has_citation"] and not item["citation_mapped"]
    ]
    return {
        "method": "claim_level_lexical_and_citation_screen",
        "is_lexically_supported": bool(checks) and not unsupported,
        "citation_complete": bool(checks) and not missing_citations,
        "all_citations_mapped": bool(checks) and not unmapped_citation_items,
        "checked_claims": len(checks),
        "unsupported_claims": unsupported,
        "claims_missing_citations": missing_citations,
        "claims_with_unmapped_citations": unmapped_citations,
        "unmapped_citation_items": unmapped_citation_items,
        "claim_checks": checks,
        "limitation": (
            "Lexical overlap and citation mapping are screening signals only; "
            "they do not establish semantic entailment, source authority, or legal correctness."
        ),
    }
