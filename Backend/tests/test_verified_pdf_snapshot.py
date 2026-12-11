import hashlib
import tempfile
import unittest
from pathlib import Path

from tools.extract_verified_pdf_snapshot import (
    build_page_records, validate_manifest_record,
)


class VerifiedPdfSnapshotTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.pdf = self.root / "sample.pdf"
        self.pdf.write_bytes(b"%PDF-FAKE-test-bytes")
        self.digest = hashlib.sha256(self.pdf.read_bytes()).hexdigest()
        self.record = {
            "document_id": "rbi_test_2025",
            "official_title": "Example RBI Directions 2025",
            "issuing_authority": "Reserve Bank of India",
            "instrument_type": "Master Direction",
            "publication_date": "2025-11-28",
            "entity_scope": ["commercial_bank"],
            "source_file": "sample.pdf",
            "source_file_sha256": self.digest,
            "source_url": "https://www.rbi.org.in/example",
        }

    def tearDown(self):
        self.temp.cleanup()

    def test_manifest_hash_matches_local_pdf(self):
        self.assertEqual(validate_manifest_record(self.record, self.pdf), self.digest)

    def test_hash_mismatch_fails_closed(self):
        bad = dict(self.record, source_file_sha256="0" * 64)
        with self.assertRaisesRegex(ValueError, "does not match"):
            validate_manifest_record(bad, self.pdf)

    def test_missing_identity_field_is_rejected(self):
        bad = dict(self.record)
        del bad["issuing_authority"]
        with self.assertRaisesRegex(ValueError, "issuing_authority"):
            validate_manifest_record(bad, self.pdf)

    def test_page_and_paragraph_locators_are_stable(self):
        rows = build_page_records(
            ["Paragraph one.\\n\\nParagraph two.", "One paragraph on page two."],
            self.record, self.digest,
        )
        self.assertEqual(
            [(r["page_number"], r["paragraph_index"]) for r in rows],
            [(1, 1), (1, 2), (2, 1)],
        )
        self.assertTrue(all(r["document_id"] == "rbi_test_2025" for r in rows))
        self.assertTrue(all(r["source_file_sha256"] == self.digest for r in rows))

    def test_empty_extraction_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "no non-empty"):
            build_page_records(["", "  "], self.record, self.digest)


if __name__ == "__main__":
    unittest.main()
