# ============================================================
# FILE: ml/chatbot.py
# ============================================================
# ComplianceIQ — Temporal Registry RAG Compliance Chatbot
#
# Current implemented pipeline:
#   1. Retrieve relevant regulation chunks from ChromaDB.
#   2. Read canonical regulation_id metadata.
#   3. Resolve date/institution applicability through the local registry.
#   4. Retrieve applicable regulation text from ChromaDB.
#   5. Keep historical comparison text separate from answer context.
#   6. Generate an answer using Gemini and run lexical citation screening.
#
# IMPORTANT:
# This function does NOT currently execute Neo4j graph traversal.
# Neo4j helper functions remain separate and runtime integration is pending.
# The temporal path is registry_temporal_rag, not verified GraphRAG.
# use_graph=False with no temporal filters selects the flat_rag baseline.
#
# Run from Backend:
#   python ml/chatbot.py
# ============================================================

import os
from datetime import date

from dotenv import load_dotenv

load_dotenv()


# ============================================================
# CONFIGURATION
# ============================================================

CHROMA_DIR = "./chroma_db"
COLLECTION_NAME = "regulations"

EMBEDDING_MODEL = "all-MiniLM-L6-v2"

GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")

TOP_K = 3

_collection = None
_neo4j_driver = None


# ============================================================
# CHROMADB
# ============================================================

def _get_collection():
    """Load the ChromaDB collection once and reuse it."""

    global _collection

    if _collection is not None:
        return _collection

    import chromadb
    from chromadb.utils import embedding_functions

    if not os.path.exists(CHROMA_DIR):
        return None

    embedder = embedding_functions.SentenceTransformerEmbeddingFunction(
        model_name=EMBEDDING_MODEL
    )

    client = chromadb.PersistentClient(path=CHROMA_DIR)

    try:
        _collection = client.get_collection(
            COLLECTION_NAME,
            embedding_function=embedder
        )
    except Exception:
        return None

    return _collection


# ============================================================
# NEO4J
# ============================================================

def _get_neo4j_driver():
    """Create and reuse the Neo4j driver."""

    global _neo4j_driver

    if _neo4j_driver is not None:
        return _neo4j_driver

    try:
        from neo4j import GraphDatabase

        uri = os.getenv("NEO4J_URI")
        username = os.getenv("NEO4J_USERNAME")
        password = os.getenv("NEO4J_PASSWORD")

        if not uri or not username or not password:
            return None

        _neo4j_driver = GraphDatabase.driver(
            uri,
            auth=(username, password)
        )

        # Verify that the connection actually works.
        _neo4j_driver.verify_connectivity()

        return _neo4j_driver

    except Exception:
        _neo4j_driver = None
        return None


# ============================================================
# NEO4J — CURRENT VERSION RESOLUTION
# ============================================================

def _resolve_current_version(regulation_id):
    """Resolve current edition; unavailable graph data is not proof of currency."""
    driver = _get_neo4j_driver()
    if driver is None or not regulation_id:
        return None, False
    query = """
    MATCH (regulation:Regulation {id: $id})
    OPTIONAL MATCH (regulation)<-[:SUPERSEDES*1..]-(current:Regulation)
    WITH regulation, current
    ORDER BY CASE WHEN current IS NULL THEN regulation.year ELSE current.year END DESC
    RETURN COALESCE(current.id, regulation.id) AS current_id
    LIMIT 1
    """
    try:
        with driver.session() as session:
            result = session.run(query, id=regulation_id).single()
            if result and result.get("current_id"):
                return result["current_id"], True
    except Exception:
        pass
    return None, False


def _get_current_version(regulation_id):
    """
    Resolve a regulation to its latest current version.

    Example:

        rbi_kyc_2016
              |
          SUPERSEDES
              v
        rbi_kyc_2023

    Returns the current regulation ID.

    If no superseding regulation exists, the original regulation
    ID is returned.
    """

    driver = _get_neo4j_driver()

    if driver is None or not regulation_id:
        return regulation_id

    query = """
    MATCH (regulation:Regulation {id: $id})

    OPTIONAL MATCH
        (regulation)<-[:SUPERSEDES*1..]-(current:Regulation)

    WITH regulation, current

    ORDER BY
        CASE
            WHEN current IS NULL THEN regulation.year
            ELSE current.year
        END DESC

    RETURN COALESCE(current.id, regulation.id) AS current_id
    LIMIT 1
    """

    try:
        with driver.session() as session:
            result = session.run(
                query,
                id=regulation_id
            ).single()

            if result:
                return result["current_id"]

    except Exception:
        pass

    return regulation_id


# ============================================================
# NEO4J — REGULATION DETAILS
# ============================================================

def _get_regulation_details(regulation_id):
    """
    Get regulation metadata from Neo4j.
    """

    driver = _get_neo4j_driver()

    if driver is None or not regulation_id:
        return None

    query = """
    MATCH (r:Regulation {id: $id})
    RETURN
        r.id AS id,
        r.name AS name,
        r.year AS year,
        r.status AS status
    LIMIT 1
    """

    try:
        with driver.session() as session:
            result = session.run(
                query,
                id=regulation_id
            ).single()

            if result:
                return {
                    "id": result["id"],
                    "name": result["name"],
                    "year": result["year"],
                    "status": result["status"],
                }

    except Exception:
        pass

    return None


# ============================================================
# CHROMA — CURRENT REGULATION TEXT
# ============================================================

def _get_current_regulation_chunks(
    collection,
    regulation_id,
    question,
    n_results=TOP_K
):
    """
    Retrieve text specifically from the resolved CURRENT
    regulation.

    This is the important GraphRAG step.

    Neo4j tells us which regulation is current.
    ChromaDB then supplies the actual text belonging to
    that current regulation.
    """

    if not collection or not regulation_id:
        return [], []

    try:
        results = collection.query(
            query_texts=[question],
            n_results=n_results,
            where={
                "regulation_id": regulation_id
            }
        )

        documents = results.get("documents", [[]])[0]
        metadatas = results.get("metadatas", [[]])[0]

        return documents, metadatas

    except Exception:
        return [], []


# ============================================================
# GEMINI
# ============================================================

def _call_gemini(question, context_text):
    """
    Generate a grounded answer using only supplied regulation
    context.
    """

    import requests

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        return (
            "GEMINI_API_KEY is not set in .env — cannot generate "
            "an AI answer. Here is the relevant regulation text "
            "found instead:\n\n" + context_text
        )

    prompt = f"""
You are a compliance assistant for an Indian fintech company.

Answer the question using ONLY the regulation excerpts provided
below.

Important rules:
- Do not invent legal requirements.
- Do not use outside knowledge.
- If the excerpts do not contain the answer, say so honestly.
- Prefer the CURRENT regulation when current-version information
  is explicitly provided.
- Cite the regulation source when making a claim.
- Keep the answer concise and professional.

Regulation excerpts:

{context_text}

Question:
{question}

Answer in 2-4 sentences with inline source citations.
"""

    try:
        response = requests.post(
            f"https://generativelanguage.googleapis.com/v1beta/models/{GEMINI_MODEL}:generateContent",
            headers={
                "x-goog-api-key": api_key,
                "Content-Type": "application/json",
            },
            json={
                "contents": [
                    {
                        "role": "user",
                        "parts": [{"text": prompt}],
                    }
                ],
                "generationConfig": {
                    "maxOutputTokens": 400,
                    "temperature": 0.2,
                },
            },
            timeout=45,
        )

        response.raise_for_status()
        payload = response.json()
        parts = (
            payload.get("candidates", [{}])[0]
            .get("content", {})
            .get("parts", [])
        )
        answer = "\n".join(
            part["text"] for part in parts if part.get("text")
        ).strip()
        if not answer:
            raise ValueError("Gemini returned no text candidate.")
        return answer

    except Exception as e:
        return (
            f"Gemini generation unavailable ({e}). "
            "Relevant regulation text:\n\n"
            + context_text
        )


# ============================================================
# MAIN QUESTION ANSWER FUNCTION
# ============================================================

def answer_question(question, use_graph=True, as_of=None, institution=None, compare_versions=False):
    """
    Answer a compliance question.

    Parameters
    ----------
    question : str
        User's compliance question.

    use_graph : bool
        False with no temporal filters selects the flat RAG baseline.
        The temporal registry path does not currently execute Neo4j traversal;
        use_graph=True must not be interpreted as verified GraphRAG.

    Returns
    -------
    dict
        Contains answer, sources, citations and retrieval mode.
    """

    collection = _get_collection()

    if collection is None:
        return {
            "question": question,
            "answer": (
                "The regulation knowledge base isn't built yet. "
                "Run `python ml/extract_regulations.py` then "
                "`python ml/build_vectorstore.py` first."
            ),
            "sources": [],
            "citations": [],
            "retrieval_mode": (
                "registry_temporal_rag" if use_graph else "flat_rag"
            ),
            "found_in_regulations": False,
        }

    # --------------------------------------------------------
    # STEP 1 — Initial Chroma retrieval
    # --------------------------------------------------------

    results = collection.query(
        query_texts=[question],
        n_results=TOP_K
    )

    documents = results.get("documents", [[]])[0]
    metadatas = results.get("metadatas", [[]])[0]

    if not documents:
        return {
            "question": question,
            "answer": (
                "No relevant regulation content was found "
                "for this question."
            ),
            "sources": [],
            "citations": [],
            "retrieval_mode": (
                "graph_rag" if use_graph else "flat_rag"
            ),
            "found_in_regulations": False,
        }

    # --------------------------------------------------------
    # FLAT RAG BASELINE
    # --------------------------------------------------------

    # Temporal and institution filters must never be silently ignored by
    # the flat retrieval baseline.
    if not use_graph and not (as_of or institution or compare_versions):

        context_parts = []
        sources = []
        citations = []

        for doc, meta in zip(documents, metadatas):

            source = meta.get(
                "source",
                "Unknown"
            )

            section = meta.get(
                "section",
                ""
            )

            regulation_id = meta.get(
                "regulation_id",
                ""
            )

            context_parts.append(
                f"[{source} — {section}]\n{doc}"
            )

            if source not in sources:
                sources.append(source)

            citations.append(
                {
                    "source": source,
                    "section": section,
                    "original_regulation_id": regulation_id,
                    "current_regulation_id": "",
                    "current_regulation_name": "",
                    "current_year": "",
                    "status": "",
                    "retrieval_mode": "flat_rag",
                }
            )

        context_text = "\n\n".join(context_parts)

        answer = _call_gemini(question, context_text)
        from ml.citation_validation import validate_answer_support
        evidence_by_citation = {f"{meta.get('source', 'Unknown')} — {meta.get('section', '')}".strip(): doc for doc, meta in zip(documents, metadatas)}
        support = validate_answer_support(answer, context_text, evidence_by_citation=evidence_by_citation)

        return {
            "question": question,
            "answer": answer,
            "sources": sources,
            "citations": citations,
            "retrieval_mode": "flat_rag",
            "found_in_regulations": True,
            "citation_support": support,
            "citation_support_status": (
                "citation_review_required"
                if (support["unsupported_claims"] or not support["citation_complete"] or not support["all_citations_mapped"])
                else "lexical_screen_passed"
            ),
        }

    # --------------------------------------------------------
    # DATE-AWARE REGISTRY RAG
    # --------------------------------------------------------
    from ml.regulation_registry import (
        REGISTRY_BY_ID, applicable_version, status_as_of,
        institution_applies,
    )
    from ml.citation_validation import validate_answer_support

    requested_date = date.fromisoformat(as_of) if isinstance(as_of, str) else (as_of or date.today())
    graph_context_parts = []
    historical_context_parts = []
    sources = []
    citations = []
    processed = {}

    for original_doc, original_meta in zip(documents, metadatas):
        source = original_meta.get("source", "Unknown")
        section = original_meta.get("section", "")
        original_id = original_meta.get("regulation_id", "")
        if original_id not in REGISTRY_BY_ID:
            citations.append({
                "source": source, "section": section,
                "original_regulation_id": original_id,
                "status": "unknown_regulation_id",
            })
            continue

        try:
            target_id = applicable_version(original_id, requested_date, institution or None)
            status = status_as_of(target_id, requested_date, institution or None)
        except (KeyError, ValueError):
            target_id, status = None, None

        if not target_id or status is None or status.status == "unknown":
            citations.append({
                "source": source, "section": section,
                "original_regulation_id": original_id,
                "current_regulation_id": None,
                "status": "unknown",
                "text_withheld": True,
                "reason": status.reason if status else "Version resolution failed",
            })
            continue

        restricted_scope = REGISTRY_BY_ID[target_id].scope not in {
            "all", "regulated_entities", "legacy-regulated-entities"
        }
        if (restricted_scope and not institution) or (
            institution and not institution_applies(target_id, institution)
        ):
            citations.append({
                "source": source, "section": section,
                "original_regulation_id": original_id,
                "current_regulation_id": target_id,
                "status": "out_of_scope",
                "institution": institution,
                "text_withheld": True,
            })
            continue

        reg = REGISTRY_BY_ID[target_id]
        if target_id not in processed:
            current_docs, current_metas = _get_current_regulation_chunks(
                collection, target_id, question, TOP_K
            )
            valid_pairs = [
                (doc, meta) for doc, meta in zip(current_docs, current_metas)
                if meta.get("regulation_id") == target_id
            ]
            processed[target_id] = (
                [doc for doc, _ in valid_pairs],
                [meta for _, meta in valid_pairs],
            )
            for current_doc, current_meta in valid_pairs:
                graph_context_parts.append(
                    f"[APPLICABLE REGULATION: {reg.name} | {target_id} | as of {requested_date.isoformat()}]\n"
                    f"[{current_meta.get('source', source)} — {current_meta.get('section', section)}]\n"
                    f"{current_doc}"
                )
        current_docs, current_metas = processed[target_id]

        # Historical text is returned as comparison material only; it is
        # never mixed into the context used to generate the current-law answer.
        if compare_versions:
            # Compare against the immediate predecessor even when initial
            # semantic retrieval already found the applicable/current edition.
            from ml.regulation_registry import RELATIONSHIPS
            predecessor_ids = [
                old_id for new_id, relation, old_id in RELATIONSHIPS
                if relation == "SUPERSEDES" and new_id == target_id
            ]
            # Only editions that predate the applicable edition are historical.
            # A successor that becomes effective after requested_date is future,
            # not historical, and must never be presented as an earlier version.
            historical_ids = list(dict.fromkeys(
                predecessor_ids
                + ([original_id] if original_id != target_id else [])
            ))
            for historical_id in historical_ids:
                old_docs, old_metas = _get_current_regulation_chunks(
                    collection, historical_id, question, TOP_K
                )
                for old_doc, old_meta in zip(old_docs, old_metas):
                    if old_meta.get("regulation_id") != historical_id:
                        continue
                    historical_context_parts.append({
                        "regulation_id": historical_id,
                        "section": old_meta.get("section", ""),
                        "source": old_meta.get("source", ""),
                        "text": old_doc,
                        "label": "historical_not_current_authority",
                    })

        citations.append({
            "source": source,
            "section": section,
            "original_regulation_id": original_id,
            "current_regulation_id": target_id,
            "current_regulation_name": reg.name,
            "current_year": reg.year,
            "status": status.status,
            "effective_from": reg.effective_from.isoformat() if reg.effective_from else None,
            "as_of": requested_date.isoformat(),
            "scope": reg.scope,
            "institution": institution,
            "retrieval_mode": "registry_temporal_rag",
            "text_withheld": not bool(current_docs),
        })
        if current_docs:
            for current_meta in current_metas:
                current_source = current_meta.get('source', 'Unknown')
                if current_source not in sources:
                    sources.append(current_source)

    if not graph_context_parts:
        return {
            "question": question,
            "answer": "I cannot provide a grounded answer for the requested date and institution. The applicable version could not be verified, the institution may be outside its scope, or the applicable text is not indexed. No potentially stale passage was used.",
            "sources": [],
            "citations": citations,
            "retrieval_mode": "registry_temporal_rag",
            "found_in_regulations": False,
            "answer_status": "withheld_unverified_or_out_of_scope",
            "as_of": requested_date.isoformat(),
            "institution": institution,
        }

    # Generate the current-law answer from applicable passages only.
    # Historical text is returned separately for side-by-side review.
    context_text = "\n\n".join(graph_context_parts)
    answer = _call_gemini(question, context_text)
    evidence_by_citation = {}
    for current_docs, current_metas in processed.values():
        for current_doc, current_meta in zip(current_docs, current_metas):
            label = f"{current_meta.get('source', 'Unknown')} — {current_meta.get('section', '')}".strip()
            evidence_by_citation[label] = current_doc
    support = validate_answer_support(answer, context_text, evidence_by_citation=evidence_by_citation)

    return {
        "question": question,
        "answer": answer,
        "sources": sources,
        "citations": citations,
        "retrieval_mode": "registry_temporal_rag",
        "found_in_regulations": True,
        "answer_status": "generated_with_registry_context",
        "as_of": requested_date.isoformat(),
        "institution": institution,
        "version_comparison_included": bool(compare_versions and historical_context_parts),
        "historical_context_count": len(historical_context_parts),
        "historical_comparison": historical_context_parts,
        "citation_support": support,
        "citation_support_status": (
            "citation_review_required"
            if (
                support["unsupported_claims"]
                or not support["citation_complete"]
                or not support["all_citations_mapped"]
            )
            else "lexical_screen_passed"
        ),
    }


# ============================================================
# TEST
# ============================================================

if __name__ == "__main__":

    print(
        "ChromaDB exists :",
        "YES ✓" if os.path.exists(CHROMA_DIR)
        else "NO ✗"
    )

    print(
        "GEMINI_API_KEY  :",
        "SET ✓" if os.getenv("GEMINI_API_KEY")
        else "NOT SET ✗"
    )

    print(
        "NEO4J_URI       :",
        "SET ✓" if os.getenv("NEO4J_URI")
        else "NOT SET ✗"
    )

    test_question = (
        "What is the reporting threshold for large cash "
        "transactions under PMLA?"
    )

    print(
        f'\nQ: "{test_question}"'
    )

    result = answer_question(
        test_question,
        use_graph=True
    )

    print(
        f"\nRetrieval mode: "
        f"{result['retrieval_mode']}"
    )

    print(
        f"\nA: {result['answer']}"
    )

    print(
        f"\nSources: {result['sources']}"
    )

    print(
        f"\nCitations:"
    )

    for citation in result["citations"]:
        print(citation)

    print(
        f"\nFound in regulations: "
        f"{result['found_in_regulations']}"
    )