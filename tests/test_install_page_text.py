"""The install page must not name a store version, and must name the zip's version."""
import re
import unittest
from pathlib import Path

PAGE = Path(__file__).resolve().parent.parent / "syp" / "syp-companion" / "index.html"
VERSION = re.compile(r"\b\d+\.\d+\.\d+\b")


def text_of(html):
    return " ".join(re.sub(r"<[^>]+>", "", html).split())


class InstallPageText(unittest.TestCase):
    def setUp(self):
        body = PAGE.read_text(encoding="utf-8").split("<body>", 1)[1]
        self.above_zip, rest = body.split("<h2>Install from a zip instead</h2>", 1)
        self.zip_section = rest.split("<h2>", 1)[0]

    def test_no_version_number_beside_the_stores_or_in_the_header(self):
        """NAMED FAILURE: the stores moved on to 0.9.3 while the page still promised 0.8.3."""
        self.assertEqual(VERSION.findall(text_of(self.above_zip)), [])

    def test_zip_section_names_its_version_once(self):
        """NAMED FAILURE: a reader took the zip for the store version. The "(version X)" form is
        what scripts/check_version_drift.py compares with the latest release."""
        self.assertEqual(len(re.findall(r"\(version \d+\.\d+\.\d+\)", text_of(self.zip_section))), 1)

    def test_lede_does_not_deny_the_requests_the_extension_makes(self):
        """NAMED FAILURE: the lede said "sends nothing anywhere", then "only downloads" the index."""
        lede = text_of(self.above_zip.split('<p class="lede">', 1)[1].split("</p>", 1)[0])
        self.assertNotIn("sends nothing anywhere", lede)
        self.assertNotIn("only downloads", lede)
        for disclosed in ("syp-search.pages.dev", "book list", "your own computer", "data URL"):
            self.assertIn(disclosed, lede)

    def test_deep_links_are_not_said_to_open_the_printed_page(self):
        """NAMED FAILURE: links carry the PDF page number; the page promised the printed one,
        and a count of mapped books that the extension's own data does not support."""
        html = PAGE.read_text(encoding="utf-8")
        self.assertNotRegex(html, r"printed\s+page")
        self.assertNotRegex(html, r"\d+\s+mapped\s+books")


if __name__ == "__main__":
    unittest.main()
