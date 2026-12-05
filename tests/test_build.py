import tempfile
import unittest
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path

from build import build
from portfolio.render import load_content


class Page(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.tags = []
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))


class BuildTest(unittest.TestCase):
    def test_bilingual_site(self):
        self.assertEqual(load_content("pt-BR").keys(), load_content("en").keys())
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp)
            build(output)
            for name, language, other in [
                ("index.html", "pt-BR", "en.html"), ("en.html", "en", "index.html")
            ]:
                with self.subTest(language=language):
                    html = (output / name).read_text(encoding="utf-8")
                    self.assertNotIn("${", html)
                    tags = Page(html).tags
                    self.assertIn(("html", {"lang": language}), tags)
                    self.assertIn(other, [a["href"] for _, a in tags if a.get("class") == "language-switch"])
                    ids = Counter(a["id"] for _, a in tags if "id" in a)
                    self.assertTrue(all(count == 1 for count in ids.values()))
                    self.assertEqual([a["id"] for t, a in tags if t == "section"],
                                     ["inicio", "publicacoes", "cv", "contato"])
                    for _, attrs in tags:
                        for key in ("aria-controls", "aria-labelledby"):
                            for target in attrs.get(key, "").split():
                                self.assertIn(target, ids)
                        for key in ("href", "src"):
                            target = attrs.get(key, "")
                            if target.startswith("#"):
                                self.assertIn(target[1:], ids)
                            elif target and not target.startswith("https://"):
                                self.assertTrue((output / target).is_file(), target)
