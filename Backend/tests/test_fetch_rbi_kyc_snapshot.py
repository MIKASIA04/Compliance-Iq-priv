import unittest

from tools.fetch_rbi_kyc_snapshot import (
    LinkParser, REQUIRED_TEXT_MARKERS, select_pdf_link, validate_extracted_text,
)


class TestOfficialPdfLinkSelection(unittest.TestCase):
    def test_selects_only_target_commercial_bank_kyc_pdf(self):
        parser = LinkParser()
        parser.feed("""
          <a href='/other.pdf'>Small Finance Banks Know Your Customer</a>
          <a href='/commercial-kyc.pdf'>Reserve Bank of India (Commercial Banks – Know Your Customer) Directions, 2025 (710 kb)</a>
        """)
        self.assertEqual(
            select_pdf_link(parser.links),
            "/commercial-kyc.pdf",
        )

    def test_fails_closed_when_target_pdf_is_missing_or_ambiguous(self):
        with self.assertRaisesRegex(ValueError, "found 0 candidates"):
            select_pdf_link([{"href": "/kyc.pdf", "text": "KYC Directions"}])
        with self.assertRaisesRegex(ValueError, "found 2 candidates"):
            select_pdf_link([
                {"href": "/a.pdf", "text": "Commercial Banks Know Your Customer"},
                {"href": "/b.pdf", "text": "Commercial Banks Know Your Customer"},
            ])


class TestCurrentConsolidationGate(unittest.TestCase):
    def test_requires_current_header_and_amendment_markers(self):
        text = " ".join(REQUIRED_TEXT_MARKERS) + " SOP effective July 1, 2027."
        validate_extracted_text(text)

    def test_rejects_base_2025_text_without_second_amendment(self):
        text = "commercial banks directions, 2025 updated as on november 27, 2026"
        with self.assertRaisesRegex(ValueError, "debit hold"):
            validate_extracted_text(text)

    def test_rejects_wrong_sop_commencement(self):
        text = " ".join(REQUIRED_TEXT_MARKERS) + " SOP effective July 1, 2026."
        with self.assertRaisesRegex(ValueError, "commencement date"):
            validate_extracted_text(text)


if __name__ == "__main__":
    unittest.main()
