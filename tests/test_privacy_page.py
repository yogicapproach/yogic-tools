"""The privacy page must list what the extension stores and requests. No version is pinned here."""
import re
import unittest
from pathlib import Path

PAGE = Path(__file__).resolve().parent.parent / "syp" / "syp-companion" / "privacy.html"


def section(html, heading):
    part = html.split(f"<h2>{heading}</h2>", 1)[1].split("<h2>", 1)[0]
    return " ".join(re.sub(r"<[^>]+>", "", part).split()).lower()


class PrivacyPage(unittest.TestCase):
    def setUp(self):
        self.html = PAGE.read_text(encoding="utf-8")
        self.stores = section(self.html, "What it stores, and where")
        self.requests = section(self.html, "Every network request it can make")

    def test_storage_is_not_described_as_settings_only(self):
        """NAMED FAILURE: "Only your own settings" while the extension kept chapter titles too."""
        self.assertNotIn("only your own settings", self.stores)
        self.assertIn("chapter titles", self.stores)

    def test_storage_lists_the_remembered_local_server_check(self):
        """NAMED FAILURE: the saved result of the localhost check was not mentioned."""
        self.assertIn("localhost:8010", self.stores)

    def test_requests_list_the_book_list_and_the_unprompted_local_check(self):
        """NAMED FAILURE: the page promised every request but left these two out."""
        self.assertRegex(self.requests, r"list of (all )?books|book list")
        self.assertIn("whether or not you run one", self.requests)

    def test_no_blanket_claim_that_reading_leaves_no_trace(self):
        """NAMED FAILURE: "Nothing you read ... is recorded or sent", yet the index request names the book."""
        flat = " ".join(self.html.split()).lower()
        self.assertNotIn("nothing you read", flat)
        self.assertNotIn("this never leaves your device", flat)

    def test_active_tab_is_not_said_to_add_the_bar(self):
        """NAMED FAILURE: the bar comes from the content script, not from the activeTab permission."""
        self.assertNotIn("to add the bar", section(self.html, "Permissions, and why"))

    def test_local_check_is_kept_per_address(self):
        """NAMED FAILURE: "the last check", while one result per address stays stored."""
        self.assertIn("each address", self.stores)


if __name__ == "__main__":
    unittest.main()
