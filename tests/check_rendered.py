from pathlib import Path
from html.parser import HTMLParser
import argparse
import re
import xml.etree.ElementTree as ET

all_illustrations = set()
parser = argparse.ArgumentParser(description="Check rendered Quarto HTML pages")
parser.add_argument("--chapters", help="comma-separated chapter numbers; omit to check the full book")
args = parser.parse_args()
selected_chapters = None
if args.chapters:
    selected_chapters = {int(value.strip()) for value in args.chapters.split(",") if value.strip()}
    assert selected_chapters and all(1 <= chapter <= 56 for chapter in selected_chapters), args.chapters

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.code = 0
        self.images = 0
        self.math = 0
        self.folded_code = 0
        self.unfolded_code = 0
        self.details = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "details":
            self.details.append("open" not in a)
        if tag == "code" and "python" in a.get("class", "").split():
            self.code += 1
            if self.details and self.details[-1]:
                self.folded_code += 1
            else:
                self.unfolded_code += 1
        if tag == "img":
            self.images += 1
        if "math" in a.get("class", "").split():
            self.math += 1

    def handle_endtag(self, tag):
        if tag == "details" and self.details:
            self.details.pop()

sources = sorted(Path("book").glob("[0-9]*.qmd"))
if selected_chapters is not None:
    sources = [source for source in sources if re.match(r"^\d\d-", source.stem) and int(source.stem[:2]) in selected_chapters]
    assert len(sources) == len(selected_chapters), ("requested chapter source is missing", selected_chapters, sources)

for source in sources:
    html = Path("_book/book") / (source.stem + ".html")
    raw = html.read_text(encoding="utf-8")
    assert not re.search(r"findfont: Font family|UserWarning: Glyph|missing from (?:current )?font", raw), (html, "font diagnostic leaked into rendered page")
    page = Page()
    page.feed(raw)
    source_text = source.read_text(encoding="utf-8")
    assert not re.search(r"(?m)^:::\*", source_text), (source, "callout close marker and following content must be on separate lines")
    chapter_number = int(source.stem[:2]) if re.match(r"^\d\d-", source.stem) else None
    if chapter_number is not None and chapter_number <= 56:
        if chapter_number <= 5:
            assert not re.search(r"^\*\*.+[？?]\*\*$", source_text.splitlines()[2]), (source, "Part I opening should follow the concept naturally")
            assert re.search(r"<h2[^>]*>", raw), (html, "Part I section heading missing")
        else:
            opening = re.search(r"^# [^\n]+\n\n\*\*(.+[？?])\*\*\n", source_text)
            assert opening, (source, "chapter title must be followed by its standalone bold question")
            assert re.search(r"<p><strong>.+[？?]</strong></p>", raw), (html, "bold question-led opening missing from rendered HTML")
    assert not re.search(r"^\$(?!\$)\s*$", source_text, re.M), (source, "single dollar display delimiter")
    assert not re.search(r"^\$\$[ \t]*\n(?:[ \t]*\n)*[ \t]*[。．、]", source_text, re.M), (source, "isolated math punctuation")
    proof_titles = re.findall(r'^::: \{\.callout-note collapse="true" title="(証明：[^"]+)"\}', source_text, re.M)
    assert not re.search(r'(?m)^[^\n]+\n::: \{\.callout-note collapse="true" title="証明：', source_text), (source, "missing blank line before proof")
    assert not re.search(r'\\\(|\\\)', source_text), (source, "unsupported inline math delimiters")
    assert not re.search(r':::\s*\{\.callout', raw), (html, "raw callout syntax leaked")
    # Match each proof to its own collapse control, not the unrelated exercise toggles.
    from html import unescape
    headers = re.findall(r'<div\b[^>]*class="[^"]*\bcallout-header\b[^"]*"[^>]*>.*?</div>\s*</div>', raw, re.S)
    for title in proof_titles:
        matching = [h for h in headers if title in unescape(re.sub(r'<[^>]+>', '', h))]
        assert matching and any('data-bs-toggle="collapse"' in h or 'aria-expanded=' in h for h in matching), (html, "proof not rendered as collapsible callout", title)
    for i in range(1, 6):
        title = f"解答・解説：問題{i}"
        assert title in source_text, (source, "missing staged exercise answer", i)
        assert any(title in unescape(re.sub(r'<[^>]+>', '', h)) and ('data-bs-toggle="collapse"' in h or 'aria-expanded=' in h) for h in headers), (html, "exercise answer not collapsible", i)
    delimiters = sum(line.strip() == "$$" for line in source_text.splitlines())
    assert delimiters % 2 == 0, (source, "unpaired display delimiters")
    expected_math = delimiters // 2
    actual_display = len(re.findall(r'class="[^"]*math display[^"]*"', raw))
    assert actual_display >= expected_math, (html, "display math missing", actual_display, expected_math)
    assert "解答・解説" in raw and "data-bs-toggle" in raw, (html, "answer disclosure missing")
    expected = len(re.findall(r"^\x60{3}\{python\}", source.read_text(encoding="utf-8"), re.M))
    assert page.code >= expected, (html, "missing Python blocks", page.code, expected)
    assert page.folded_code >= expected and page.unfolded_code == 0, (html, "Python code not collapsed", page.folded_code, page.unfolded_code, expected)
    assert not re.search(r"~+\{(?:python|mermaid)\}", raw), (html, "unrendered fence")
    part_i_numbers = {"01-analysis": 1, "02-question": 2, "03-hypothesis": 3, "04-population": 4, "05-metrics": 5}
    if source.stem in part_i_numbers:
        chapter = part_i_numbers[source.stem]
        expected_visuals = {1: 3, 2: 5, 3: 5, 4: 6, 5: 7}[chapter]
        slots = re.findall(r'data-part-figure data-figure="[1-5]\.\d+"', source_text)
        mermaids = re.findall(r'^```\{mermaid\}$', source_text, re.M)
        expected_slots = {1: 2, 2: 5, 3: 4, 4: 5, 5: 7}[chapter]
        assert len(slots) == expected_slots, (source, "missing Part I plot slots", len(slots), expected_slots)
        assert len(slots) + len(mermaids) == expected_visuals, (source, "missing Part I diagrams", len(slots), len(mermaids))
        assert raw.count('data-part-figure') == len(slots), (html, "missing or duplicate Part I diagram slots")
        expected_mermaids = {1: 1, 2: 0, 3: 1, 4: 1, 5: 0}[chapter]
        assert len(mermaids) == expected_mermaids, (source, "unexpected Mermaid diagram count", len(mermaids), expected_mermaids)
        figure_labels = re.findall(r"^::: \{#(fig-[^}]+)\}$", source_text, re.M)
        assert len(figure_labels) == expected_visuals, (source, "Quarto figure wrappers missing", figure_labels)
        crossref_labels = set(re.findall(r"@(fig-[A-Za-z0-9-]+)", source_text))
        assert crossref_labels == set(figure_labels), (source, "figure labels and source cross-references differ", crossref_labels, figure_labels)
        for label in figure_labels:
            assert label in raw and f'id="{label}"' in raw, (html, "figure wrapper not rendered", label)
            assert re.search(fr'<a\b[^>]*href="#{re.escape(label)}"', raw), (html, "figure cross-reference did not render as a link", label)
        assert '<script src="../assets/part-i-figures.js"></script>' in raw, (html, "Part I renderer script missing")
        assert "part-i-figures.js" in raw, (html, "missing figure renderer")
        if chapter in {1, 2, 3, 4}:
            assert "class=\"mermaid\"" in raw or "mermaid" in raw, (html, "missing Mermaid diagram")
    else:
        illustrations = re.findall(r'data-illustration="([^"]+)"', source_text)
        assert illustrations, (source, "missing concept illustration")
        figures = re.findall(r'<figure class="concept-illustration"[^>]*>.*?</figure>', source_text, re.S)
        assert len(figures) == len(illustrations), (source, "illustration markup mismatch")
        for illustration, figure in zip(illustrations, figures):
            assert illustration not in all_illustrations, (source, "duplicate illustration id", illustration)
            all_illustrations.add(illustration)
            assert raw.count(f'data-illustration="{illustration}"') == 1, (html, "missing or duplicate rendered illustration", illustration)
            node = ET.fromstring(figure)
            svg = node.find("{http://www.w3.org/2000/svg}svg")
            assert svg is not None and svg.get("viewBox") and svg.get("role") == "img", illustration
            assert svg.get("aria-label") and svg.find("{http://www.w3.org/2000/svg}title") is not None, illustration
            assert node.findtext("figcaption"), illustration
            assert node.findtext("div"), (illustration, "missing figure heading")
            assert node.find("figcaption/span") is not None, (illustration, "missing reading cue")
    # Reject NumPy scalar repr in visible output (not in example source).
    for output in re.findall(r'<div class="cell-output[^"]*"[^>]*>(.*?)</div>', raw, re.S):
        assert not re.search(r'np\.(?:u?int\d+|float\d+)\(', output), (html, "NumPy scalar repr in output")
    print(html, "OK")

    if 'data-concept=' in source_text:
        assert 'data-concept=' in raw and 'concept-labs.js' in raw, (html, 'missing concept lab')
if selected_chapters is None:
    assert Path('_book/assets/concept-labs.js').is_file()

    # The homepage roadmap is a semantic set of links, not only a source diagram.
    home = Path('_book/index.html').read_text(encoding='utf-8')
    assert home.count('class="roadmap-card"') == 12, 'expected 10 linked Parts and 2 planned Parts'
    assert 'Part Xで得た結論や残った不確実性は、新しい問いを生みます' in home
    for chapter in [
        '01-analysis', '06-sets', '12-probability', '20-data-structure',
        '27-machine-learning', '37-part-6-37', '41-part-7-41',
        '45-part-8-45', '49-part-9-49', '53-part-10-53',
    ]:
        assert f'href="book/{chapter}.html"' in home, ('missing roadmap link', chapter)
        assert (Path('_book/book') / f'{chapter}.html').is_file(), ('missing linked page', chapter)
    assert 'Part XI — 生成AIとAI支援データ分析（予定）' in home
    assert 'Part XII — 実践ケーススタディ（予定）' in home
    css = Path('_book/assets/style.css').read_text(encoding='utf-8')
    assert '.roadmap-grid' in css and 'grid-template-columns: minmax(0, 1fr)' in css, 'responsive roadmap styles missing'

    assert len(all_illustrations) == 68, ('unexpected concept SVG count', len(all_illustrations))
