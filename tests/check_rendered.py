from pathlib import Path
from html.parser import HTMLParser
import re

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.code = 0
        self.images = 0
        self.math = 0
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "code" and "python" in a.get("class", "").split():
            self.code += 1
        if tag == "img":
            self.images += 1
        if "math" in a.get("class", "").split():
            self.math += 1

for source in sorted(Path("book").glob("[0-9]*.qmd")):
    html = Path("_book/book") / (source.stem + ".html")
    raw = html.read_text(encoding="utf-8")
    page = Page()
    page.feed(raw)
    expected = len(re.findall(r"^\x60{3}\{python\}", source.read_text(encoding="utf-8"), re.M))
    assert page.code >= expected, (html, "missing Python blocks", page.code, expected)
    assert not re.search(r"~+\{(?:python|mermaid)\}", raw), (html, "unrendered fence")
    if source.stem == "01-analysis":
        assert page.code >= 2 and page.images >= 1 and page.math >= 1, (html, "missing chapter 1 content")
        assert "mermaid" in raw, (html, "missing Mermaid")
    print(html, "OK")
