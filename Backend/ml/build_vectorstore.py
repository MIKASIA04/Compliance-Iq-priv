# ============================================================
# FILE: ml/build_vectorstore.py
# ============================================================
# Builds ChromaDB vector store with canonical regulation metadata.
#
# IMPORTANT: regulation_id is the join key between ChromaDB and the
# date-aware regulation registry. Never infer it from a vague title.
# Validate the complete corpus BEFORE deleting/replacing an existing
# collection so a bad or ambiguous source cannot destroy a working index.
# ============================================================

import os
import json
from collections import Counter

CHUNKS_FILE = "data/chunks.json"
CHROMA_DIR = "./chroma_db"
COLLECTION_NAME = "regulations"
EMBEDDING_MODEL = "all-MiniLM-L6-v2"

try:
    from ml.regulation_registry import REGISTRY_BY_ID
except ModuleNotFoundError:
    from regulation_registry import REGISTRY_BY_ID


# Only exact, unambiguous source labels are mapped here. In particular,
# The 2016 Master Direction and the separate 2025 Commercial Banks
# Directions have distinct exact aliases. Never map one to the other.
SOURCE_TO_REGULATION_ID = {
    "Dpdp 2023": "dpdp_2023",
    "Pmla 2002": "pmla_2002",
    "Rbi Kyc 2016": "rbi_kyc_2016",
    "Rbi Kyc Master Direction": "rbi_kyc_2016",
    "RBI Master Direction - KYC 2016": "rbi_kyc_2016",
    "Rbi Kyc 2025": "rbi_kyc_2025",
    "RBI (Commercial Banks - KYC) Directions 2025": "rbi_kyc_2025",
    "Rbi Fraud 2024": "rbi_fraud_2024",
    "Rbi Fraud 2026": "rbi_fraud_2026",
}


def prepare_chunks(chunks):
    """Resolve and validate IDs without guessing from ambiguous source names."""
    prepared = []
    problems = Counter()

    for chunk in chunks:
        source = chunk.get("source", "Unknown")
        regulation_id = chunk.get("regulation_id") or SOURCE_TO_REGULATION_ID.get(source)

        if not regulation_id:
            problems[f"missing/ambiguous ID: {source}"] += 1
            continue
        if regulation_id not in REGISTRY_BY_ID:
            problems[f"ID not in canonical registry: {source} -> {regulation_id}"] += 1
            continue

        item = dict(chunk)
        item["regulation_id"] = regulation_id
        prepared.append(item)

    if problems:
        details = "\\n".join(
            f"  - {label}: {count} chunk(s)" for label, count in sorted(problems.items())
        )
        raise ValueError(
            "Vector-store build stopped before changing ChromaDB. "
            "Every chunk must have an exact, canonical regulation_id. "
            "Do not guess IDs from ambiguous source titles. "
            "Re-run ml/extract_regulations.py using the six correctly named "
            "source PDFs, then rebuild. Problems:\\n" + details
        )

    return prepared


def main():
    import chromadb
    from chromadb.utils import embedding_functions

    if not os.path.exists(CHUNKS_FILE):
        raise FileNotFoundError(
            f"{CHUNKS_FILE} not found. Run ml/extract_regulations.py first."
        )

    with open(CHUNKS_FILE, "r", encoding="utf-8") as f:
        chunks = json.load(f)

    if not chunks:
        raise ValueError("No chunks found; refusing to create an empty vector store.")

    # Preflight happens BEFORE deleting the existing collection.
    chunks = prepare_chunks(chunks)
    print(f"Validated {len(chunks)} chunks against {len(REGISTRY_BY_ID)} registry IDs.")
    counts = Counter(c["regulation_id"] for c in chunks)
    for regulation_id, count in sorted(counts.items()):
        print(f"  {regulation_id}: {count} chunks")

    print("\\nBuilding ChromaDB vector store...")
    print(f"Using local embedding model: {EMBEDDING_MODEL}")

    embedder = embedding_functions.SentenceTransformerEmbeddingFunction(
        model_name=EMBEDDING_MODEL
    )
    client = chromadb.PersistentClient(path=CHROMA_DIR)

    # Only replace the existing collection after all metadata has passed.
    try:
        client.delete_collection(COLLECTION_NAME)
        print("Existing ChromaDB collection deleted.")
    except Exception:
        pass

    collection = client.create_collection(
        name=COLLECTION_NAME,
        embedding_function=embedder,
    )

    ids = [f"chunk_{i}" for i in range(len(chunks))]
    documents = [c["text"] for c in chunks]
    metadatas = [
        {
            "source": c.get("source", "Unknown"),
            "section": c.get("section", ""),
            "status": c.get("status", "unverified"),
            "regulation_id": c["regulation_id"],
        }
        for c in chunks
    ]

    batch_size = 50
    total_batches = (len(chunks) + batch_size - 1) // batch_size
    for batch_num, i in enumerate(range(0, len(chunks), batch_size), start=1):
        collection.add(
            ids=ids[i:i + batch_size],
            documents=documents[i:i + batch_size],
            metadatas=metadatas[i:i + batch_size],
        )
        print(f"Batch {batch_num}/{total_batches} embedded...")

    print("\\nAll chunks embedded successfully!")
    print(f"Vector store saved to: {CHROMA_DIR}/")

    # Verify persisted metadata, not just the in-memory input.
    sample = collection.get(limit=min(10, len(chunks)), include=["metadatas"])
    bad = [
        meta for meta in (sample.get("metadatas") or [])
        if meta.get("regulation_id") not in REGISTRY_BY_ID
    ]
    if bad:
        raise RuntimeError("Persisted ChromaDB metadata verification failed.")
    print("Persisted regulation_id metadata verification passed ✓")

    test_query = "KYC requirement for large transfers"
    results = collection.query(query_texts=[test_query], n_results=1)
    if results["documents"] and results["documents"][0]:
        top_doc = results["documents"][0][0]
        top_meta = results["metadatas"][0][0]
        print(f"Top result: {top_meta['source']} — {top_doc[:150]}...")
        print(f"Regulation ID: {top_meta['regulation_id']}")
        print("Search test passed ✓")
    else:
        print("WARNING: search returned no results.")


if __name__ == "__main__":
    main()
