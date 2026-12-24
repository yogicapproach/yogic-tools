"""README.md and CLAUDE.md must describe the repo as it is, and keep unlisted pages unlisted."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GUIDES = ("README.md", "CLAUDE.md")
PAGES = [ROOT / "index.html", *sorted((ROOT / "syp").rglob("*.html"))]
NOINDEX = re.compile(r'<meta\s+name="robots"\s+content="[^"]*noindex', re.I)


def unlisted():
    return [p for p in PAGES if NOINDEX.search(p.read_text(encoding="utf-8"))]


class GuideFiles(unittest.TestCase):
    def test_guides_do_not_deny_the_scripts_and_tests(self):
        """NAMED FAILURE: the guide said "no scripts, no tests" after both had been merged."""
        claude = (ROOT / "CLAUDE.md").read_text(encoding="utf-8")
        for denial in ("no scripts", "no tests", "no test suite"):
            self.assertNotIn(denial, claude.lower())
        for folder in ("scripts", "tests"):
            for f in sorted((ROOT / folder).glob("*.py")):
                self.assertIn(folder + "/", claude, f"{f.name} exists but CLAUDE.md is silent")

    def test_storage_search_hint_covers_the_wrappers(self):
        """NAMED FAILURE: searching only chrome.storage and fetch( misses the chapter and check writes."""
        claude = (ROOT / "CLAUDE.md").read_text(encoding="utf-8")
        for wrapper in ("storageSet(", "relayFetchJson(", "relayMessage("):
            self.assertIn(wrapper, claude)

    def test_guides_do_not_name_an_unlisted_page(self):
        """NAMED FAILURE: both guide files pointed readers to a page that is unlisted on purpose."""
        self.assertTrue(unlisted(), "found no noindex page: is the search still right?")
        for name in GUIDES:
            guide = (ROOT / name).read_text(encoding="utf-8")
            for page in unlisted():
                folder = page.parent.relative_to(ROOT).as_posix() + "/"
                self.assertFalse(page.name in guide or folder in guide, f"{name} names an unlisted page")

    def test_no_page_links_to_an_unlisted_page(self):
        for page in PAGES:
            hrefs = re.findall(r'href="([^"#?]+)', page.read_text(encoding="utf-8"))
            targets = {(page.parent / h).resolve() for h in hrefs if "://" not in h and not h.startswith("mailto:")}
            for hidden in unlisted():
                if hidden != page:
                    self.assertNotIn(hidden.resolve(), targets, "a page links to an unlisted page")


if __name__ == "__main__":
    unittest.main()
