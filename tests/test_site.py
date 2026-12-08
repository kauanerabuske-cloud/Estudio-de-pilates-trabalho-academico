"""Static regression tests for the multipage website."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import unittest

ROOT = Path(__file__).resolve().parents[1]


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.references = []
        self.styles = []
        self.scripts = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        for key in ("href", "src", "poster"):
            if attrs.get(key):
                self.references.append(attrs[key])
        if attrs.get("srcset"):
            for candidate in attrs["srcset"].split(","):
                fields = candidate.strip().split()
                if fields:
                    self.references.append(fields[0])
        if tag == "link" and attrs.get("rel") == "stylesheet":
            self.styles.append(attrs.get("href", ""))
        if tag == "script" and attrs.get("src"):
            self.scripts.append(attrs["src"])


class SiteTests(unittest.TestCase):
    def test_pages_and_local_resources(self):
        pages = sorted(ROOT.glob("*.html"))
        self.assertEqual(len(pages), 13)
        for page in pages:
            parser = PageParser()
            parser.feed(page.read_text(encoding="utf-8"))
            for ref in parser.references:
                parts = urlsplit(ref)
                if parts.scheme or parts.netloc or not parts.path:
                    continue
                path = unquote(parts.path)
                target = ROOT / path.lstrip("/") if path.startswith("/") else page.parent / path
                with self.subTest(page=page.name, resource=ref):
                    self.assertTrue(target.exists(), f"Missing local resource: {ref}")

    def test_styles_and_scripts(self):
        for page in sorted(ROOT.glob("*.html")):
            parser = PageParser()
            parser.feed(page.read_text(encoding="utf-8"))
            styles = [s for s in parser.styles if s.startswith("css/")]
            expected = ["css/main.css"]
            if page.name == "index.html":
                expected.append("css/home.css")
            with self.subTest(page=page.name):
                self.assertEqual(styles, expected)
                self.assertEqual(
                    [s for s in parser.scripts if s.startswith("js/")],
                    ["js/config.js", "js/main.js", "js/analytics.js"],
                )


if __name__ == "__main__":
    unittest.main()
