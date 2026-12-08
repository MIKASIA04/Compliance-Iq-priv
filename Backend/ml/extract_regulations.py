# ============================================================
# FILE: ml/extract_regulations.py
# ============================================================
# Reads PDFs from data/regulations/ and breaks them into
# ~500-word chunks for embedding into the vector store.
#
# Extraction is fail-closed: all six required PDFs must be readable.
# Synthetic/demo content is never substituted for regulatory source text.
#
# HOW TO RUN:
#   python ml/extract_regulations.py
# ============================================================

import os
import json
import re

REGULATIONS_DIR = "data/regulations"
OUTPUT_FILE = "data/chunks.json"
CHUNK_WORD_SIZE = 500

# No synthetic regulatory chunks are permitted in the production corpus.


def chunk_text(text: str, source_name: str) -> list[dict]:
    """Split raw text into ~500-word chunks."""
    words = text.split()
    chunks = []
    for i in range(0, len(words), CHUNK_WORD_SIZE):
        chunk_words = words[i : i + CHUNK_WORD_SIZE]
        chunks.append({
            "text": " ".join(chunk_words),
            "source": source_name,
            "section": f"chunk_{i // CHUNK_WORD_SIZE + 1}",
            "status": "unverified",
        })
    return chunks


def extract_from_pdfs() -> list[dict]:
    """Extract and chunk text from every PDF in data/regulations/."""
    try:
        from pypdf import PdfReader
    except ImportError as exc:
        raise RuntimeError(
            "pypdf is required for regulatory PDF extraction. Install it with: pip install pypdf"
        ) from exc

    all_chunks = []
    pdf_files = [f for f in os.listdir(REGULATIONS_DIR) if f.lower().endswith(".pdf")]

    expected = {
        "dpdp_2023.pdf", "pmla_2002.pdf", "rbi_kyc_2016.pdf",
        "rbi_kyc_2025.pdf", "rbi_fraud_2024.pdf", "rbi_fraud_2026.pdf",
    }
    present = {name.lower() for name in pdf_files}
    missing = sorted(expected - present)
    if missing:
        raise RuntimeError(f"Missing required regulation PDFs: {missing}")

    extracted = set()
    for filename in pdf_files:
        path = os.path.join(REGULATIONS_DIR, filename)
        try:
            reader = PdfReader(path)
            if reader.is_encrypted:
                try:
                    reader.decrypt("")
                except Exception:
                    raise RuntimeError(
                        f"{filename} is encrypted/password-protected and cannot be extracted."
                    )

            full_text = ""
            for page in reader.pages:
                full_text += (page.extract_text() or "") + " "
            full_text = re.sub(r"\s+", " ", full_text).strip()

            if len(full_text.split()) < 20:
                raise RuntimeError(
                    f"{filename} produced insufficient text; it may be scanned or unreadable."
                )

            source_name = filename.replace(".pdf", "").replace("_", " ").title()
            filename_to_regulation_id = {
                "dpdp_2023.pdf": "dpdp_2023",
                "pmla_2002.pdf": "pmla_2002",
                "rbi_kyc_2016.pdf": "rbi_kyc_2016",
                "rbi_kyc_2025.pdf": "rbi_kyc_2025",
                "rbi_kyc_sfb_2025.pdf": "rbi_kyc_sfb_2025",
                "rbi_kyc_payments_2025.pdf": "rbi_kyc_payments_2025",
                "rbi_kyc_lab_2025.pdf": "rbi_kyc_lab_2025",
                "rbi_kyc_rrb_2025.pdf": "rbi_kyc_rrb_2025",
                "rbi_kyc_ucb_2025.pdf": "rbi_kyc_ucb_2025",
                "rbi_kyc_rcb_2025.pdf": "rbi_kyc_rcb_2025",
                "rbi_kyc_nbfc_2025.pdf": "rbi_kyc_nbfc_2025",
                "rbi_kyc_aifi_2025.pdf": "rbi_kyc_aifi_2025",
                "rbi_kyc_arc_2025.pdf": "rbi_kyc_arc_2025",
                "rbi_fraud_2024.pdf": "rbi_fraud_2024",
                "rbi_fraud_2026.pdf": "rbi_fraud_2026",
            }
            chunks = chunk_text(full_text, source_name)
            for chunk in chunks:
                chunk["regulation_id"] = filename_to_regulation_id.get(filename.lower(), "")
            if not chunks or any(not chunk.get("regulation_id") for chunk in chunks):
                raise RuntimeError(f"{filename} produced chunks without a canonical regulation ID.")
            all_chunks.extend(chunks)
            extracted.add(filename.lower())
            print(f"  Processing {filename}... {len(chunks)} chunks")
        except Exception as e:
            raise RuntimeError(f"Failed to extract required PDF {filename}: {e}") from e

    expected = {
        "dpdp_2023.pdf", "pmla_2002.pdf", "rbi_kyc_2016.pdf",
        "rbi_kyc_2025.pdf", "rbi_fraud_2024.pdf", "rbi_fraud_2026.pdf",
    }
    failed = sorted(expected - extracted)
    if failed:
        raise RuntimeError(f"Required regulation PDFs were not successfully extracted: {failed}")
    if len(all_chunks) == 0:
        raise RuntimeError("PDF extraction produced no chunks; refusing to substitute demo chunks.")
    return all_chunks


def main():
    os.makedirs(REGULATIONS_DIR, exist_ok=True)
    os.makedirs("data", exist_ok=True)

    chunks = extract_from_pdfs()

    if not chunks:
        raise RuntimeError("No regulation chunks extracted; refusing to build a demo corpus.")

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(chunks, f, indent=2)

    print(f"\nTotal: {len(chunks)} chunks")
    print(f"Saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
