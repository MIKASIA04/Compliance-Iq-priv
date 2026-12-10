import json
import tempfile
import unittest
from pathlib import Path

from tools.audit_source_provenance import audit, sha256_file


class SourceProvenanceAuditTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.regs = self.root / "regulations"
        self.regs.mkdir()
        self.chunks = self.root / "chunks.json"
        self.manifest = self.regs / "source_manifest.json"

    def tearDown(self):
        self.temp.cleanup()

    def write_json(self, path, value):
        path.write_text(json.dumps(value), encoding="utf-8")

    def test_hash_is_sha256(self):
        pdf = self.regs / "sample.pdf"
        pdf.write_bytes(b"test source")
        self.assertEqual(len(sha256_file(pdf)), 64)

    def test_generic_kyc_label_is_blocked(self):
        self.write_json(self.chunks, [
            {"text": "KYC clause", "source": "Rbi Kyc Master Direction", "section": "1"}
        ])
        self.write_json(self.manifest, [])
        report = audit(self.regs, self.chunks, self.manifest)
        self.assertEqual(report["status"], "NEEDS_SOURCE_REMEDIATION")
        self.assertTrue(report["ambiguous_kyc_labels"])
        self.assertFalse(report["mutates_chunks"])
        self.assertFalse(report["connects_to_chroma"])
        self.assertFalse(report["connects_to_neo4j"])

    def test_manifest_hash_mismatch_is_reported(self):
        pdf = self.regs / "kyc.pdf"
        pdf.write_bytes(b"official source")
        self.write_json(self.chunks, [
            {"text": "clause", "source": "Commercial Banks KYC 2025", "section": "1", "regulation_id": "cb_kyc_2025"}
        ])
        self.write_json(self.manifest, [{
            "document_id": "cb_kyc_2025",
            "official_title": "Example",
            "issuing_authority": "RBI",
            "instrument_type": "Master Direction",
            "publication_date": "2025-11-28",
            "entity_scope": ["commercial_banks"],
            "source_file": "kyc.pdf",
            "source_file_sha256": "0" * 64,
            "source_url": "https://example.invalid/source"
        }])
        report = audit(self.regs, self.chunks, self.manifest)
        self.assertTrue(report["file_hash_mismatches"])
        self.assertEqual(report["status"], "NEEDS_SOURCE_REMEDIATION")

    def test_missing_document_id_and_page_locator_are_reported(self):
        self.write_json(self.chunks, [
            {"text": "clause", "source": "Commercial Banks KYC 2025", "section": "chunk_1"}
        ])
        self.write_json(self.manifest, [])
        report = audit(self.regs, self.chunks, self.manifest)
        joined = " ".join(report["chunk_metadata_issues"])
        self.assertIn("no immutable document/source ID", joined)
        self.assertIn("no page/paragraph locator", joined)

    def test_no_pdf_and_no_manifest_fail_closed(self):
        self.write_json(self.chunks, [])
        self.write_json(self.manifest, [])
        report = audit(self.regs, self.chunks, self.manifest)
        self.assertEqual(report["pdf_count"], 0)
        self.assertEqual(report["status"], "NEEDS_SOURCE_REMEDIATION")


if __name__ == "__main__":
    unittest.main()
