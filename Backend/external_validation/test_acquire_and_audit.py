import os
import tempfile
import unittest
from unittest.mock import patch
import zipfile
from pathlib import Path

from . import acquire_and_audit as tool


class TestMendeleyAuthentication(unittest.TestCase):
    def test_api_headers_omit_authorization_without_token(self):
        with patch.dict(os.environ, {}, clear=True):
            headers = tool.api_headers()
        self.assertNotIn("Authorization", headers)

    def test_api_headers_use_bearer_token_from_environment(self):
        with patch.dict(os.environ, {"MENDELEY_ACCESS_TOKEN": "ci-placeholder-token"}, clear=True):
            headers = tool.api_headers()
        self.assertEqual(headers["Authorization"], "Bearer ci-placeholder-token")


class TestArchiveSafety(unittest.TestCase):
    def test_rejects_parent_traversal(self):
        self.assertFalse(tool.safe_member_name("../outside.csv"))
        self.assertFalse(tool.safe_member_name("folder/../../outside.csv"))

    def test_accepts_nested_relative_path(self):
        self.assertTrue(tool.safe_member_name("tables/transactions.csv"))

    def test_audits_csv_schema_rows_and_missing_values(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            archive_path = root / "fixture.zip"
            report_dir = root / "results"
            report_dir.mkdir()
            with zipfile.ZipFile(archive_path, "w") as archive:
                archive.writestr(
                    "transactions.csv",
                    "transaction_id,amount,label\n"
                    "tx1,100,0\n"
                    "tx2,,1\n"
                    "tx3,250,0\n",
                )
            original_reports = tool.REPORTS
            try:
                tool.REPORTS = report_dir
                result = tool.audit(archive_path)
            finally:
                tool.REPORTS = original_reports

            csv_record = result["files"][0]
            self.assertEqual(csv_record["columns"], ["transaction_id", "amount", "label"])
            self.assertEqual(csv_record["rows"], 3)
            self.assertEqual(csv_record["missing_values"]["amount"], 1)
            self.assertEqual(csv_record["missing_values"]["label"], 0)
            self.assertTrue((report_dir / "data_audit.json").is_file())

    def test_rejects_unsafe_archive_member(self):
        with tempfile.TemporaryDirectory() as tmp:
            archive_path = Path(tmp) / "unsafe.zip"
            with zipfile.ZipFile(archive_path, "w") as archive:
                archive.writestr("../outside.csv", "x\n1\n")
            with self.assertRaises(RuntimeError):
                tool.audit(archive_path)


if __name__ == "__main__":
    unittest.main()
