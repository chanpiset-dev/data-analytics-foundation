"""Chromium acceptance checks on rendered Quarto pages (desktop and mobile)."""
from pathlib import Path
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from threading import Thread
import json
import math
import re
import traceback
from urllib.parse import urlparse, unquote, urljoin
from playwright.sync_api import sync_playwright
import argparse

parser = argparse.ArgumentParser(description="Check rendered Quarto pages in Chromium")
parser.add_argument("--chapters", help="comma-separated chapter numbers; omit to check the full book")
parser.add_argument("--include-index", action="store_true", help="also check homepage when a complete book was rendered")
parser.add_argument("--evidence-dir", default="browser-evidence", help="directory for this validation scope")
args = parser.parse_args()

root = Path("_book").resolve()
evidence = Path(args.evidence_dir)
evidence.mkdir(parents=True, exist_ok=True)
server = ThreadingHTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory=str(root)))
Thread(target=server.serve_forever, daemon=True).start()
base = f"http://127.0.0.1:{server.server_port}"
paths = ["index.html"] + [f"book/{p.stem}.html" for p in sorted(Path("book").glob("[0-9]*.qmd"))]
selected_chapters = None
if args.chapters:
    selected_chapters = {int(value.strip()) for value in args.chapters.split(",") if value.strip()}
    assert selected_chapters and all(1 <= chapter <= 56 for chapter in selected_chapters), args.chapters
    paths = [f"book/{p.stem}.html" for p in sorted(Path("book").glob("[0-9]*.qmd")) if int(p.stem[:2]) in selected_chapters]
    assert len(paths) == len(selected_chapters), ("requested chapter page is missing", selected_chapters, paths)
    if args.include_index:
        paths.insert(0, "index.html")
else:
    assert len(paths) == 57
results = []
failures = []
try:
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        fixture_page = browser.new_page()
        fixture_page.set_content(Path("tests/fixtures/nested-callout-answers.html").read_text(encoding="utf-8"))
        fixture_answers = fixture_page.locator("#quarto-document-content .callout-title-container").filter(has_text="解答・解説").locator("xpath=../..")
        assert fixture_answers.count() == 3, ("direct answer-callout selector returned the wrong nodes", fixture_answers.count())
        assert fixture_answers.first.get_attribute("id") == "answer-q1"
        assert fixture_answers.first.is_visible()
        hidden_fixture_answer = fixture_answers.nth(1)
        assert hidden_fixture_answer.get_attribute("id") == "answer-q2"
        assert not hidden_fixture_answer.is_visible(), "visibility guard failed to detect an answer inside a collapsed ancestor"
        legacy_fixture_answer = fixture_answers.nth(2)
        assert legacy_fixture_answer.get_attribute("id") == "answer-legacy"
        assert legacy_fixture_answer.is_visible()
        fixture_header = fixture_answers.first.locator(":scope > .callout-header")
        fixture_header.click()
        assert fixture_header.get_attribute("aria-expanded") == "true"
        fixture_header.click()
        assert fixture_header.get_attribute("aria-expanded") == "false"
        fixture_page.close()
        print(json.dumps({"check": "nested-callout-selector-fixture", "status": "pass"}, ensure_ascii=False), flush=True)
        for width, height in [(1440, 1000), (390, 844)]:
            context = browser.new_context(viewport={"width": width, "height": height}, locale="ja-JP")
            for path in paths:
                page = context.new_page()
                page_errors, console_errors, request_failures = [], [], []
                page.on("pageerror", lambda error, sink=page_errors: sink.append(str(error)))
                page.on("console", lambda message, sink=console_errors: sink.append({"text": message.text, "location": message.location}) if message.type == "error" else None)
                page.on("requestfailed", lambda request, sink=request_failures: sink.append({"url": request.url, "failure": request.failure}))
                record = {"page": path, "width": width}
                try:
                    response = page.goto(f"{base}/{path}", wait_until="load", timeout=60000)
                    assert response and response.ok, "page unavailable"
                    main = page.locator("#quarto-document-content")
                    main.wait_for()
                    if path == "index.html":
                        roadmap = main.locator(".whole-book-roadmap")
                        cards = roadmap.locator(".roadmap-card")
                        linked = roadmap.locator("a.roadmap-card")
                        planned = roadmap.locator(".roadmap-planned .roadmap-card")
                        page_roadmap = page.locator(".whole-book-roadmap")
                        counts = {
                            "main_count": main.count(),
                            "roadmap_in_main": roadmap.count(),
                            "roadmap_in_page": page_roadmap.count(),
                            "cards": cards.count(),
                            "linked_parts": linked.count(),
                            "planned_parts": planned.count(),
                            "page_cards": page.locator(".roadmap-card").count(),
                        }
                        assert counts["roadmap_in_main"] == 1 and counts["roadmap_in_page"] == 1, ("roadmap container missing or outside document content", counts)
                        assert counts["cards"] == 12 and counts["linked_parts"] == 10 and counts["planned_parts"] == 2, ("roadmap Parts missing or misclassified", counts)
                        assert "Part Xで得た結論や残った不確実性は、新しい問いを生みます" in roadmap.inner_text(), "Part X-to-I loop explanation missing"
                        geometry = roadmap.locator(".roadmap-grid").first.evaluate("el => ({columns:getComputedStyle(el).gridTemplateColumns.split(' ').length, width:el.clientWidth, cards:[...el.querySelectorAll('.roadmap-card')].map(c=>({left:c.getBoundingClientRect().left,right:c.getBoundingClientRect().right,scroll:c.scrollWidth,client:c.clientWidth}))})")
                        assert geometry["columns"] == (1 if width <= 600 else 2), ("roadmap columns", width, geometry)
                        assert all(card["right"] <= page.locator(".whole-book-roadmap").first.evaluate("el=>el.getBoundingClientRect().right")+2 for card in geometry["cards"]), ("roadmap card overflows", width, geometry)
                        assert all(card["scroll"] <= card["client"]+2 for card in geometry["cards"]), ("roadmap text overflows a card", width, geometry)
                        roadmap_hrefs = linked.evaluate_all("els=>els.map(el=>el.getAttribute('href'))")
                        assert len(set(roadmap_hrefs)) == 10, "roadmap destination duplicated"
                        for href in roadmap_hrefs:
                            parsed_href = urlparse(href)
                            if parsed_href.scheme or parsed_href.netloc:
                                if parsed_href.hostname in {"127.0.0.1", "localhost"} and parsed_href.port == server.server_port:
                                    target_url = href
                                elif parsed_href.hostname == "chanpiset-dev.github.io" and parsed_href.path.startswith("/data-analytics-foundation/"):
                                    route = parsed_href.path.removeprefix("/data-analytics-foundation/").lstrip("/")
                                    target_url = f"{base}/{route}"
                                else:
                                    raise AssertionError(("unexpected external roadmap destination", href))
                            else:
                                target_url = f"{base}/{href.lstrip('/')}"
                            target = page.request.get(target_url)
                            assert target.ok, ("roadmap link unavailable", href, target_url, target.status)
                        record["roadmap"] = {"linked_parts":10,"planned_parts":2,"grid_columns":geometry["columns"],"targets":"all 10 fetched successfully"}
                    if main.locator(".math").count():
                        page.wait_for_function("""() => {
                            const visible = [...document.querySelectorAll('#quarto-document-content .math')].filter(el => {
                                const style=getComputedStyle(el), r=el.getBoundingClientRect();
                                return el.getClientRects().length>0 && style.display!=='none' && style.visibility!=='hidden' && r.width>0 && r.height>0;
                            });
                            return visible.length>0 && visible.every(el => {
                                const rendered=el.firstElementChild, r=rendered?.getBoundingClientRect(), text=(el.innerText||'').trim();
                                return rendered && rendered.getClientRects().length>0 && r.width>0 && r.height>0 && text.length>0;
                            });
                        }""", timeout=45000)
                    displays = main.locator(".math.display")
                    if path == "book/05-metrics.html":
                        assert displays.count() >= 10, "Chapter 5 should contain many rendered display equations"
                    if displays.count():
                        math_records = displays.evaluate_all("""els => els.map(el => {
                            const rendered=el.firstElementChild || el;
                            const p=el.closest('p') || el;
                            const cs=getComputedStyle(rendered), ps=getComputedStyle(p);
                            const fs=parseFloat(cs.fontSize);
                            const er=rendered.getBoundingClientRect(), pr=p.getBoundingClientRect();
                            const visible=el.getClientRects().length>0 && rendered.getClientRects().length>0 && er.width>0 && er.height>0;
                            const isolated=[...p.childNodes].every(n=>n===el||(n.nodeType===3&&!n.textContent.trim()));
                            return {
                              visible, rendered:!!el.firstElementChild, isolatedMath:isolated,
                              text:(el.innerText||'').trim(),
                              indentEm:parseFloat(cs.marginLeft)/fs,
                              actualIndentEm:(er.left-pr.left)/fs,
                              textAlign:cs.textAlign,
                              gapTopEm:parseFloat(ps.marginTop)/parseFloat(ps.fontSize),
                              gapBottomEm:parseFloat(ps.marginBottom)/parseFloat(ps.fontSize),
                              paddingTopEm:parseFloat(ps.paddingTop)/parseFloat(ps.fontSize),
                              paddingBottomEm:parseFloat(ps.paddingBottom)/parseFloat(ps.fontSize),
                              contentGapTopEm:(er.top-pr.top)/fs,
                              contentGapBottomEm:(pr.bottom-er.bottom)/fs,
                              paragraphOverflow:p.scrollWidth-p.clientWidth,
                              paragraphClientWidth:p.clientWidth,
                              paragraphScrollWidth:p.scrollWidth,
                              paragraphOverflowMode:getComputedStyle(p).overflowX,
                              mathOverflow:rendered.scrollWidth-rendered.clientWidth,
                              mathClientWidth:rendered.clientWidth,
                              mathScrollWidth:rendered.scrollWidth,
                              mathOverflowMode:cs.overflowX,
                              x:er.x,
                              paragraphX:pr.x
                            };
                        })""")
                        visible_math_records = [item for item in math_records if item["visible"]]
                        for item in visible_math_records:
                            assert item["text"] and not re.search(r"\\[A-Za-z]+|\\[()\[\]]|\$\$?", item["text"]), ("unrendered TeX or math error text", item)
                            assert not re.search(r"(?:MathJax|TeX) (?:error|syntax)", item["text"], re.I), ("math rendering error", item)
                        for item in math_records:
                            if not item["rendered"]:
                                assert not item["visible"], item
                                continue
                            assert item["textAlign"] == "left", item
                            assert 1.35 <= item["indentEm"] <= 1.65, item
                            assert item["gapTopEm"] + item["paddingTopEm"] <= .8, item
                            assert item["gapBottomEm"] + item["paddingBottomEm"] <= .8, item
                            if item["visible"]:
                                assert 1.35 <= item["actualIndentEm"] <= 1.65, item
                                if item["isolatedMath"]:
                                    assert item["contentGapTopEm"] <= .5 and item["contentGapBottomEm"] <= .5, item
                                if item["paragraphOverflow"] > 2:
                                    assert item["paragraphOverflowMode"] in ("auto", "scroll"), item
                                if item["mathOverflow"] > 2:
                                    assert item["mathOverflowMode"] in ("auto", "scroll"), item
                        measured_math_records = visible_math_records or math_records
                        record["display_math_layout"] = {
                            "count":len(visible_math_records),
                            "hidden_count":len(math_records)-len(visible_math_records),
                            "indent_em_range":[min(x["actualIndentEm"] for x in visible_math_records),max(x["actualIndentEm"] for x in visible_math_records)] if visible_math_records else [min(x["indentEm"] for x in math_records),max(x["indentEm"] for x in math_records)],
                            "max_vertical_gap_em":max(max(x["gapTopEm"]+x["paddingTopEm"],x["gapBottomEm"]+x["paddingBottomEm"]) for x in measured_math_records),
                            "local_overflow_count":sum(x["paragraphOverflow"]>2 or x["mathOverflow"]>2 for x in visible_math_records)
                        }
                        if width <= 600:
                            responsive_geometry = page.evaluate("""() => {
                                const describe=el=>{const r=el.getBoundingClientRect(),cs=getComputedStyle(el);return {tag:el.tagName,id:el.id,className:typeof el.className==='string'?el.className:'',left:r.left,right:r.right,width:r.width,client:el.clientWidth,scroll:el.scrollWidth,overflowX:cs.overflowX,text:(el.innerText||'').slice(0,100)}};
                                const offenders=[...document.querySelectorAll('body *')].filter(el=>el.getBoundingClientRect().right>innerWidth+2).map(el=>{
                                    const chain=[];let p=el;
                                    for(let i=0;p&&p!==document.body&&i<8;i++,p=p.parentElement)chain.push(describe(p));
                                    const clipper=chain.find(x=>/auto|scroll|hidden|clip/.test(x.overflowX));
                                    return {element:describe(el),chain,clipper:clipper||null};
                                }).sort((a,b)=>b.element.right-a.element.right).slice(0,16);
                                return {viewport:innerWidth,document:document.documentElement.scrollWidth,mainChildren:[...document.querySelector('main').children].map(describe),contentChildren:[...document.querySelector('#quarto-document-content').children].map(describe),offenders};
                            }""")
                            if responsive_geometry["document"] > responsive_geometry["viewport"] + 4:
                                record["responsive_overflow_diagnostics"] = {
                                    "dom": responsive_geometry,
                                    "math": [x for x in visible_math_records if x["paragraphOverflow"] > 2 or x["mathOverflow"] > 2],
                                }
                                raise AssertionError(("page-level horizontal overflow", responsive_geometry, record["responsive_overflow_diagnostics"]["math"]))
                    broken_images = main.locator("img").evaluate_all("""xs => xs.filter(x => x.complete && x.naturalWidth === 0).map(x => ({src: x.currentSrc || x.src, alt: x.alt, width: x.naturalWidth, height: x.naturalHeight}))""")
                    assert not broken_images, f"broken image(s): {broken_images!r}"
                    body_count = page.locator("html > body").count()
                    assert body_count == 1, f"expected exactly one top-level body element; found {body_count}"
                    assert not any(x in main.inner_text() for x in ["findfont: Font family", "UserWarning: Glyph"]), "font diagnostic"
                    source = Path("index.qmd") if path == "index.html" else Path(path).with_suffix(".qmd")
                    if path != "index.html" and int(Path(path).stem[:2]) <= 56:
                        chapter_number = int(Path(path).stem[:2])
                        if chapter_number <= 5:
                            first_heading = main.locator("h2").first
                            assert first_heading.count() == 1, "Part I concept heading missing"
                            assert first_heading.evaluate("el => {const n=el.nextElementSibling;return !!n && (n.tagName==='P'||n.classList.contains('callout'))}"), "Part I heading must lead into its explanation or definition"
                            assert first_heading.evaluate("el => {const n=el.nextElementSibling;return n.tagName!=='P'||!/^.+[？?]$/.test(n.textContent.trim())||!n.querySelector('strong')}"), "Part I must not start with a standalone bold question"
                            assert main.locator("p").first.inner_text().strip(), "Part I chapter introduction missing"
                        else:
                            opening_question = main.locator("p > strong").first
                            assert opening_question.count() == 1 and opening_question.inner_text().rstrip().endswith(("？", "?")), "question-led chapter opening not visible"
                        resolved = []
                        observed_hrefs = []
                        skipped_hrefs = []
                        for link in main.locator("a[href]").all():
                            href = link.get_attribute("href")
                            assert href, "chapter link has no destination"
                            observed_hrefs.append(href)
                            parsed = urlparse(href)
                            route_path = unquote(parsed.path)
                            absolute = bool(parsed.scheme or parsed.netloc)
                            if absolute:
                                if parsed.hostname not in {"chanpiset-dev.github.io", "localhost", "127.0.0.1"}:
                                    skipped_hrefs.append(href)
                                    continue
                            prefix = "/data-analytics-foundation/"
                            if route_path.startswith(prefix):
                                route_path = route_path[len(prefix):]
                            elif route_path.startswith("/"):
                                route_path = route_path.lstrip("/")
                            page_file = root / path
                            root_relative = absolute or route_path.startswith("book/")
                            target_file = ((root / route_path) if root_relative else (page_file.parent / route_path)).resolve() if route_path else page_file
                            assert target_file.is_relative_to(root) and target_file.is_file(), f"broken chapter link: {href}"
                            if parsed.fragment:
                                html = target_file.read_text(encoding="utf-8")
                                assert f'id="{unquote(parsed.fragment)}"' in html, f"broken chapter anchor: {href}"
                            resolved.append(href)
                        assert len(resolved) >= 1, f"chapter has no resolvable local links; observed={observed_hrefs!r}; skipped={skipped_hrefs!r}"
                        record["chapter_links"] = {"links": len(resolved), "status": "pass"}
                    expected = source.read_text(encoding="utf-8").count("```{mermaid}")
                    if expected:
                        # Quarto may render the SVG as a sibling of its hidden source node.
                        diagrams = main.locator("svg[id^=mermaid], svg[id^=mermaid-], .mermaid svg, .mermaid-js svg, svg.mermaid")
                        page.wait_for_function("""n => document.querySelectorAll('#quarto-document-content svg[id^=mermaid], #quarto-document-content .mermaid svg, #quarto-document-content .mermaid-js svg, #quarto-document-content svg.mermaid').length >= n""", arg=expected, timeout=20000)
                        visible = [d for d in diagrams.all() if d.is_visible()]
                        assert len(visible) >= expected, "missing visible Mermaid diagrams"
                        for diagram in visible:
                            assert not diagram.locator(".error-icon, .error-text").count(), "Mermaid syntax error"
                            box = diagram.bounding_box()
                            assert box and box["width"] > 20 and box["height"] > 20, "empty diagram"
                            assert diagram.locator("text, foreignObject").count(), "diagram missing labels"
                        record["mermaid_scroll_tests"] = []
                        for i, diagram in enumerate(visible):
                            diagram.scroll_into_view_if_needed()
                            info = diagram.evaluate("""s => {
                                let p=s.parentElement;
                                while(p && !/auto|scroll/.test(getComputedStyle(p).overflowX)) p=p.parentElement;
                                if(!p)return {overflow:0, moved:0};
                                const overflow=p.scrollWidth-p.clientWidth;
                                p.scrollLeft=overflow;
                                const moved=p.scrollLeft;
                                p.scrollLeft=0;
                                return {overflow,moved};
                            }""")
                            assert info["overflow"] <= 2 or info["moved"] >= info["overflow"]-2, "Mermaid scroll inaccessible"
                            record["mermaid_scroll_tests"].append(info)
                            # Temporarily expand the scroll container for a complete diagram capture.
                            diagram.evaluate("""s => {let p=s.parentElement; while(p && !/auto|scroll/.test(getComputedStyle(p).overflowX)) p=p.parentElement; if(p){p.dataset.auditStyle=p.getAttribute('style')||'';p.style.setProperty('overflow','visible','important');}}""")
                            try:
                                diagram.screenshot(path=str(evidence / f"{Path(path).stem}-{width}-mermaid-{i+1}.png"), animations="disabled")
                            finally:
                                diagram.evaluate("""s => {let p=s.closest('[data-audit-style]');if(p){p.setAttribute('style',p.dataset.auditStyle);delete p.dataset.auditStyle;}}""")
                        if path in {"book/01-analysis.html","book/03-hypothesis.html","book/04-population.html"}:
                            for diagram in visible:
                                assert diagram.evaluate("s=>s.getBoundingClientRect().width <= s.closest('figure')?.getBoundingClientRect().width + 2 || s.getBoundingClientRect().width <= document.querySelector('#quarto-document-content').clientWidth + 2"), ("Part I diagram exceeds text width", path,width)
                        record["mermaid_visible"] = len(visible)
                        record["mermaid_geometry"] = diagrams.evaluate_all("""svgs => svgs.filter(s=>s.getBoundingClientRect().width>0).map(s=>{
                            const r=s.getBoundingClientRect(), v=s.viewBox.baseVal, m=s.getScreenCTM();
                            const scale=m?Math.hypot(m.a,m.b):1;
                            const labels=[...s.querySelectorAll('foreignObject .nodeLabel, foreignObject .edgeLabel, text')].map(t=>({text:t.textContent.trim(),font_px:parseFloat(getComputedStyle(t).fontSize)*scale})).filter(t=>t.text);
                            let p=s.parentElement;
                            while(p && !/auto|scroll/.test(getComputedStyle(p).overflowX)) p=p.parentElement;
                            return {id:s.id,width:r.width,height:r.height,viewbox:[v.width,v.height],scale,labels,scroll_width:p?.scrollWidth,client_width:p?.clientWidth};
                        })""")
                    record["math_callouts"] = main.locator(".callout").evaluate_all("""xs => xs.map(x => {
                        const t=x.querySelector('.callout-title-container')?.cloneNode(true);
                        if(!t)return null;
                        t.querySelectorAll('.screen-reader-only').forEach(e=>e.remove());
                        const title=t.textContent.trim();
                        const expected=/^(定義|公理)(?:\\s|[:：]|$)/.test(title)?'definition':/^(定理|命題|補題|系|主張)(?:\\s|[:：]|$)/.test(title)?'statement':/^証明(?:\\s|[:：]|$)/.test(title)?'proof':null;
                        if(!expected)return null;
                        const i=x.querySelector('.callout-icon'), h=x.querySelector('.callout-header');
                        return {title,expected,actual:x.dataset.mathRole,iconHidden:!i || i.getClientRects().length===0,containerHidden:!x.querySelector('.callout-icon-container') || x.querySelector('.callout-icon-container').getClientRects().length===0,background:getComputedStyle(h).backgroundColor};
                    }).filter(Boolean)""")
                    for item in record["math_callouts"]:
                        assert item["actual"] == item["expected"], item
                        assert item["iconHidden"] and item["containerHidden"], item
                        assert item["background"] == {"definition":"rgb(229, 239, 249)","statement":"rgb(238, 231, 248)","proof":"rgb(233, 237, 241)"}[item["expected"]], item
                    for header in main.locator('.callout[data-math-role] > .callout-header[data-bs-toggle="collapse"]').all():
                        if not header.is_visible():
                            continue
                        initial = header.get_attribute("aria-expanded")
                        header.click()
                        assert header.get_attribute("aria-expanded") != initial
                        page.wait_for_timeout(400)
                        header.click()
                        assert header.get_attribute("aria-expanded") == initial
                        page.wait_for_timeout(400)
                    record["exercise_folds"] = []
                    if path != "index.html" and int(Path(path).stem[:2]) > 5:
                        q5_titles = main.locator(".callout-title-container").filter(has_text="解答・解説：問題5")
                        answers = q5_titles.locator("xpath=../..")
                        assert answers.count() == 1, "expected exactly one Q5 answer"
                        answer = answers.first
                        header = answer.locator(":scope > .callout-header")
                        fold = answer.locator("details.code-fold")
                        output = answer.locator(".cell-output-stdout")
                        assert fold.count() == 1 and output.count() >= 1, "Q5 code/output outside answer"
                        assert header.get_attribute("aria-expanded") == "false"
                        assert not fold.is_visible() and not output.first.is_visible()
                        header.click()
                        output.first.wait_for(state="visible")
                        fold.wait_for(state="visible")
                        # Bootstrap ignores toggles during its collapse transition.
                        page.wait_for_function("(el) => !el.querySelector('.collapsing') && !!el.querySelector('.collapse.show')", arg=answer.element_handle())
                        assert fold.get_attribute("open") is None
                        fold.locator("summary").click()
                        assert fold.get_attribute("open") is not None
                        assert output.first.is_visible()
                        fold.locator("summary").click()
                        assert fold.get_attribute("open") is None
                        assert output.first.is_visible()
                        header.click()
                        output.first.wait_for(state="hidden")
                        assert not fold.is_visible()
                        record["exercise_folds"].append({"id": "C"+Path(path).stem[:2]+"-Q5", "status": "pass"})
                    record["e1_answer_folds"] = []
                    if path != "index.html" and int(Path(path).stem[:2]) <= 56:
                        chapter = Path(path).stem[:2]
                        answer_titles = main.locator(".callout-title-container").filter(has_text="解答・解説")
                        answers = answer_titles.locator("xpath=../..")
                        expected_answers = {1: 8, 2: 9, 3: 9, 4: 9, 5: 10}.get(int(chapter), 7)
                        assert answers.count() == expected_answers, ("unexpected answer-block count", chapter, answers.count(), expected_answers)
                        for idx, answer in enumerate(answers.all()):
                            title = answer.locator(":scope > .callout-header > .callout-title-container").inner_text().strip()
                            if int(chapter) <= 5:
                                suffix = f"Q{idx+1}"
                                assert f"問題{idx+1}" in title, title
                            else:
                                suffix = ["C", "A", "Q1", "Q2", "Q3", "Q4", "Q5"][idx]
                                if idx >= 2:
                                    assert f"問題{idx-1}" in title, title
                                else:
                                    assert "解答・解説" in title and not re.search(r"問題[1-5]", title), title
                            header = answer.locator(":scope > .callout-header")
                            assert header.get_attribute("aria-expanded") == "false"
                            assert answer.is_visible() and header.is_visible(), ("answer callout is nested inside a collapsed ancestor", chapter, title)
                            header.click()
                            page.wait_for_function("(el) => !el.querySelector('.collapsing') && !!el.querySelector('.collapse.show')", arg=answer.element_handle())
                            assert header.get_attribute("aria-expanded") == "true"
                            header.click()
                            page.wait_for_function("(el) => !el.querySelector('.collapsing') && !el.querySelector('.collapse.show')", arg=answer.element_handle())
                            assert header.get_attribute("aria-expanded") == "false"
                            record.setdefault("e1_answer_folds" if int(chapter) <= 5 else "e2_answer_folds" if int(chapter) <= 10 else "e3_answer_folds" if int(chapter) <= 19 else "b1_answer_folds" if int(chapter) <= 26 else "b2_answer_folds" if int(chapter) <= 36 else "b3_answer_folds", []).append({"id": "C"+chapter+"-"+suffix, "status": "pass"})
                    if path.endswith("36-neural-networks.html"):
                        lab = main.locator("#gradient-lab")
                        plot = lab.locator("#gradient-plot")
                        rate = lab.locator("#gradient-rate")
                        play = lab.get_by_role("button", name="Play", exact=True)
                        pause = lab.get_by_role("button", name="Pause", exact=True)
                        reset = lab.get_by_role("button", name="Reset", exact=True)
                        page.wait_for_function("document.querySelector('#gradient-plot')?.dataset.loss !== undefined")
                        page.wait_for_function("""() => {
                            const s=document.querySelector('#gradient-status'), r=s?.getBoundingClientRect(), text=(s?.innerText||'').trim();
                            const visible=!!s && s.getClientRects().length>0 && r.width>0 && r.height>0;
                            return visible && s.dataset.mathSource && s.dataset.typesetSource===s.dataset.mathSource &&
                                !!s.getAttribute('aria-label') && text.length>0;
                        }""", timeout=15000)
                        assert not re.search(r"\\[A-Za-z]+|\\[()\[\]]|\$\$?", lab.locator("#gradient-status").inner_text())

                        def check_curve_geometry():
                            state = plot.evaluate("""el => ({
                                w:Number(el.dataset.weight), loss:Number(el.dataset.loss),
                                domain:JSON.parse(el.dataset.domain), ymax:Number(el.dataset.range),
                                samples:JSON.parse(el.dataset.samples),
                                xTicks:[...el.querySelectorAll('#gradient-x-ticks text')].map(t=>({value:Number(t.dataset.value),pixel:Number(t.dataset.pixel),label:t.textContent})),
                                yTicks:[...el.querySelectorAll('#gradient-y-ticks text')].map(t=>({value:Number(t.dataset.value),pixel:Number(t.dataset.pixel),label:t.textContent})),
                                dot:{x:Number(el.querySelector('#gradient-dot').getAttribute('cx')),
                                     y:Number(el.querySelector('#gradient-dot').getAttribute('cy'))},
                                minimum:{x:Number(el.dataset.minimumX),y:Number(el.dataset.minimumY)}
                            })""")
                            expected_loss = .5 * (state["w"] - 3) ** 2
                            assert abs(state["loss"] - expected_loss) < 1e-8, state
                            xmin, xmax = state["domain"]
                            expected_x = 55 + 340 * (state["w"] - xmin) / (xmax - xmin)
                            expected_y = 205 - 180 * expected_loss / state["ymax"]
                            assert abs(state["dot"]["x"] - expected_x) < .01, state
                            assert abs(state["dot"]["y"] - expected_y) < .01, state
                            assert all(abs(q["loss"] - .5 * (q["w"] - 3) ** 2) < 1e-8 for q in state["samples"]), state
                            vertex=min(state["samples"],key=lambda q:abs(q["w"]-3))
                            assert abs(vertex["w"]-3)<1e-8 and abs(vertex["loss"])<1e-8, state
                            assert abs(state["minimum"]["y"]-205)<.01, state
                            assert len(state["xTicks"]) == len(state["yTicks"]) == 5, state
                            assert abs(state["xTicks"][0]["value"]-xmin)<1e-8 and abs(state["xTicks"][-1]["value"]-xmax)<1e-8, state
                            assert abs(state["yTicks"][0]["value"])<1e-8 and abs(state["yTicks"][-1]["value"]-state["ymax"])<1e-8, state
                            assert all(abs(t["pixel"]-(55+340*(t["value"]-xmin)/(xmax-xmin)))<.01 for t in state["xTicks"]), state
                            assert all(abs(t["pixel"]-(205-180*t["value"]/state["ymax"]))<.01 for t in state["yTicks"]), state
                            return state

                        initial = check_curve_geometry()
                        assert initial["w"] == 0 and abs(initial["loss"]-4.5)<1e-8
                        for eta in (.2, 1.0, 1.5, 2.0, 2.2):
                            reset.click()
                            rate.evaluate("(el,v)=>{el.value=String(v);el.dispatchEvent(new Event('input',{bubbles:true}))}", eta)
                            rate_value = float(rate.input_value())
                            play.click()
                            page.wait_for_function("Number(document.querySelector('#gradient-plot').dataset.step) >= 2", timeout=2500)
                            pause.click()
                            state=check_curve_geometry()
                            page.wait_for_function("""() => {
                                const s=document.querySelector('#gradient-status'), r=s?.getBoundingClientRect(), text=(s?.innerText||'').trim();
                                const visible=!!s && s.getClientRects().length>0 && r.width>0 && r.height>0;
                                return visible && s.dataset.typesetSource===s.dataset.mathSource &&
                                    !!s.getAttribute('aria-label') && text.length>0;
                            }""", timeout=15000)
                            assert not re.search(r"\\[A-Za-z]+|\\[()\[\]]|\$\$?", lab.locator("#gradient-status").inner_text())
                            n=int(plot.get_attribute("data-step"))
                            expected=3-3*(1-rate_value)**n
                            assert abs(state["w"]-expected)<1e-7, (eta,n,state,expected)
                            if eta == 2.0:
                                assert abs(state["w"])<1e-7 and abs(state["loss"]-4.5)<1e-7
                            if eta == 2.2:
                                assert state["w"]<0 and state["loss"]>4.5, state
                        reset.click()
                        final=check_curve_geometry()
                        assert final["w"] == 0 and int(plot.get_attribute("data-step")) == 0
                        record["gradient_lab"] = "loss curve, vertex, exact point coordinates, five learning-rate regimes, Play/Pause/Reset passed"
                    chapter_on_page = int(Path(path).stem[:2]) if path != "index.html" else None
                    if chapter_on_page is not None and chapter_on_page <= 5:
                        assert "part-i-content" in main.get_attribute("class"), ("Part I responsive scope missing", chapter_on_page)
                        expected_slots = {1: 2, 2: 5, 3: 4, 4: 5, 5: 7}[chapter_on_page]
                        slots = main.locator("[data-part-figure]")
                        assert slots.count() == expected_slots, ("Part I figure-slot count", chapter_on_page, slots.count(), expected_slots)
                        for slot in slots.all():
                            assert slot.locator(".part-figure svg").count() >= 1, ("figure renderer did not populate slot", slot.get_attribute("data-figure"))
                            figure_id = slot.get_attribute("data-figure")
                            assert slot.locator("svg.responsive-figure:not([viewBox])").count() == 0, ("unused SVG", figure_id)
                            if figure_id in {"2.1","3.4","4.4","4.5","5.2","5.5","5.7"}:
                                slot.screenshot(path=str(evidence / f"{Path(path).stem}-{width}-figure-{figure_id}.png"), animations="disabled")
                            if figure_id in {"2.1","5.7"}:
                                layout = slot.locator("svg").evaluate("""svg=>{const r=svg.getBoundingClientRect(), labels=[...svg.querySelectorAll('text')].map(t=>{const b=t.getBoundingClientRect();return {text:t.textContent,left:b.left,right:b.right,top:b.top,bottom:b.bottom};});return {width:r.width, outside:labels.filter(b=>b.left<r.left-2||b.right>r.right+2||b.top<r.top-2||b.bottom>r.bottom+2)};}""")
                                assert layout["width"] > 100 and not layout["outside"], (figure_id,width,layout)
                            if figure_id == "2.1":
                                edges = json.loads(slot.locator("svg").get_attribute("data-flow-edges"))
                                assert edges == [["purpose","success"],["purpose","duration"],["success","decision"],["duration","decision"]]
                                assert slot.locator("svg rect").count() == 4
                            if figure_id == "5.7":
                                matrix = slot.locator("svg")
                                assert matrix.get_attribute("viewBox") == "0 0 420 255"
                                cells = matrix.locator("rect").evaluate_all("els=>els.map(e=>Number(e.getAttribute('x'))+Number(e.getAttribute('width'))/2)")
                                assert cells == [185,339,185,339]
                            expected_max_width = {"2.5": "620px", "3.5": "920px"}.get(figure_id)
                            if expected_max_width:
                                layout = slot.locator(".part-figure").evaluate("el => ({maxWidth:getComputedStyle(el).maxWidth,width:el.getBoundingClientRect().width,viewport:innerWidth})")
                                assert layout["maxWidth"] == expected_max_width, ("figure-specific max width changed", figure_id, layout)
                                assert layout["width"] <= layout["viewport"] + 1, ("figure exceeds viewport", figure_id, layout)
                            series_by_name = {}
                            for plot in slot.locator("svg[data-series-data]").all():
                                rows = json.loads(plot.get_attribute("data-series-data"))
                                assert rows, ("series data missing", figure_id)
                                for row in rows:
                                    assert all(len(point) == 2 and all(isinstance(v, (int, float)) for v in point) for point in row["points"]), ("invalid plotted point", figure_id, row)
                                    series_by_name.setdefault(row["name"], []).extend(row["points"])
                            if figure_id == "1.1":
                                observations = series_by_name["正午の観測"]
                                assert [x for x, _ in observations] == [12, 36]
                                assert all(abs(y - (26 + 3*math.sin(2*math.pi*(x-8)/24))) < 1e-10 for x, y in observations)
                                assert len(series_by_name["説明用の連続曲線"]) == 97
                                assert all(abs(y - (26 + 3*math.sin(2*math.pi*(x-8)/24))) < 1e-10 for x, y in series_by_name["説明用の連続曲線"])
                            elif figure_id == "1.4":
                                assert series_by_name["正午の気温"] == [[1,24],[2,26],[3,25],[4,28],[5,27]]
                                assert series_by_name["5日平均：26℃"] == [[1,26],[5,26]]
                            elif figure_id == "2.2":
                                assert sorted(y for _, y in series_by_name["成功"]) == [20, 30, 30, 30, 40, 40]
                                assert [y for _, y in series_by_name["失敗"]] == [60, 60]
                                assert series_by_name["方式A平均：42.5秒"] == [[.5, 42.5], [1.5, 42.5]]
                                assert series_by_name["方式B平均：35秒"] == [[1.5, 35], [2.5, 35]]
                            elif figure_id == "3.1":
                                assert [series_by_name[f"対象{i}"] for i in ("1", "2", "3")] == [[[1,5],[2,3]],[[1,4],[2,5]],[[1,7],[2,4]]]
                            elif figure_id == "3.2":
                                assert series_by_name["改善量"] == [[1,2],[2,-1],[3,3]]
                                assert series_by_name["平均改善量：4/3"] == [[.5,4/3],[3.5,4/3]]
                            elif figure_id == "3.3":
                                assert series_by_name["同順対応：1, 1, 1"] == [[1,1],[2,1],[3,1]]
                                assert series_by_name["逆順対応：−7, 1, 9"] == [[1,-7],[2,1],[3,9]]
                            elif figure_id == "4.2":
                                sample_plot = slot.locator("svg[data-sample-values]")
                                assert sample_plot.count() == 1, ("sample figure data missing", figure_id, slot.locator("svg").count())
                                sample_data = json.loads(sample_plot.get_attribute("data-sample-values"))
                                assert sample_data == {"fixed":[0,1,2,3,4],"random":[1,3,7,14,18]}
                            elif figure_id == "4.3":
                                assert series_by_name["生徒A：1記録"] == [[1,10]]
                                assert series_by_name["生徒B：3記録"] == [[2,20],[2.06,20],[1.94,20]]
                                assert series_by_name["記録平均：17.5分"] == [[.5,17.5],[2.5,17.5]]
                                assert series_by_name["生徒平均：15分"] == [[.5,15],[2.5,15]]
                            elif figure_id == "4.4":
                                composition_plots = slot.locator("svg[data-composition-data]")
                                assert composition_plots.count() == 1, ("composition data missing", figure_id, slot.locator("svg").count())
                                composition = json.loads(composition_plots.first.get_attribute("data-composition-data"))
                                assert composition == [{"period":"前","A":90,"B":10},{"period":"後","A":10,"B":90}]
                            elif figure_id == "4.6":
                                assert series_by_name["6個の非復元標本平均"] == [[15,1],[20,1],[25,2],[30,1],[35,1]]
                                assert series_by_name["母平均：25分"] == [[25,0],[25,2.5]]
                            elif figure_id == "5.1":
                                value = json.loads(slot.get_attribute("data-error-numberline"))
                                assert value == {"actual":20,"forecasts":[17,23],"errors":[3,-3],"unit":"個/週"}
                            elif figure_id == "5.2":
                                plots = slot.locator("svg[data-series-data]")
                                assert plots.count() == 1, "loss curves must share a coordinate system"
                                loss_plot = plots.first
                                assert [float(loss_plot.get_attribute("data-domain-"+key)) for key in ("xmin","xmax","ymin","ymax")] == [-4,4,0,16]
                                assert loss_plot.locator("circle").count() == 0, "unnecessary sampled markers"
                                series = json.loads(loss_plot.get_attribute("data-series-data"))
                                assert len(series) == 2 and all(row["type"] == "line" for row in series)
                                abs_values, sq_values = [row["points"] for row in series]
                                assert len(abs_values) == len(sq_values) == 81
                                assert all(math.isclose(x,-4+i/10,abs_tol=1e-12) for i,(x,_) in enumerate(abs_values))
                                assert loss_plot.locator("path[stroke-dasharray='6 4']").count() == 1
                                assert all(abs(x-sx) < 1e-10 for (x,_),(sx,_) in zip(abs_values,sq_values))
                                assert all(abs(y-abs(x)) < 1e-10 for x,y in abs_values)
                                assert all(abs(y-x*x) < 1e-10 for x,y in sq_values)
                                intersections = [(x,y,sy) for (x,y),(_,sy) in zip(abs_values,sq_values) if any(abs(x-v)<1e-10 for v in (-1,0,1))]
                                assert len(intersections) == 3 and all(abs(y-sy)<1e-10 for _,y,sy in intersections)
                            elif figure_id == "5.3":
                                assert series_by_name["実績"] == [[1,20],[2,24],[3,30]]
                                assert series_by_name["方式A"] == [[1,20],[2,24],[3,21],[.82,0],[1.82,0],[2.82,9]]
                                assert series_by_name["方式B"] == [[1,17],[2,21],[3,27],[1.18,3],[2.18,3],[3.18,3]]
                            elif figure_id == "5.4":
                                curve = series_by_name["RMSE"]
                                assert len(curve) == 31
                                assert all(abs(y-math.sqrt((2*x*x+(9-2*x)**2)/3)) < 1e-10 for x,y in curve)
                                assert curve[0] == [0, math.sqrt(27)] and curve[-1] == [3,3]
                            elif figure_id == "5.5":
                                plots = slot.locator("svg[data-series-data]")
                                abs_values = json.loads(plots.nth(0).get_attribute("data-series-data"))
                                sq_values = json.loads(plots.nth(1).get_attribute("data-series-data"))
                                assert all(abs(y-sum(abs(v-x) for v in [2,3,10])) < 1e-10 for x,y in abs_values[0]["points"])
                                assert all(abs(y-sum((v-x)**2 for v in [2,3,10])) < 1e-10 for x,y in sq_values[0]["points"])
                                assert abs_values[1]["points"] == [[3,8]] and sq_values[1]["points"] == [[5,38]]
                            elif figure_id == "5.7":
                                assert json.loads(slot.locator("svg").get_attribute("data-confusion-matrix")) == {"actualDefective":[8,2],"actualNormal":[4,86]}
                            for legend in slot.locator(".part-figure .figure-legend").all():
                                layout = legend.evaluate("el => {const r=el.closest('.part-figure').getBoundingClientRect();return {scroll:el.scrollWidth,client:el.clientWidth,left:el.getBoundingClientRect().left,right:el.getBoundingClientRect().right,container:{left:r.left,right:r.right}}}")
                                assert layout["scroll"] <= layout["client"] + 2, ("figure legend text overflow", figure_id, width, layout)
                                assert layout["left"] >= layout["container"]["left"] - 2 and layout["right"] <= layout["container"]["right"] + 2, ("figure legend outside plot", figure_id, width, layout)
                            if chapter_on_page == 5 and slot.get_attribute("data-figure") == "5.6":
                                actual = [10, 12, 8, 10, 100, 120, 80, 100]
                                forecasts = {
                                    "A": [8, 10, 6, 8, 90, 110, 70, 90],
                                    "B": [9, 11, 7, 9, 85, 105, 65, 85],
                                }
                                expected = {}
                                for key, values in forecasts.items():
                                    expected[key] = {}
                                    for product, indices in (("S", range(4)), ("L", range(4, 8))):
                                        actual_group = [actual[i] for i in indices]
                                        absolute_errors = [abs(actual[i] - values[i]) for i in indices]
                                        expected[key][product] = {
                                            "mae": sum(absolute_errors) / len(absolute_errors),
                                            "mape": 100 * sum(e / y for e, y in zip(absolute_errors, actual_group)) / len(absolute_errors),
                                        }
                                metrics = json.loads(slot.get_attribute("data-metrics"))
                                observed = {"A": {"S": metrics["ma"]["S"], "L": metrics["ma"]["L"]},
                                            "B": {"S": metrics["mb"]["S"], "L": metrics["mb"]["L"]}}
                                observed_mape = {"A": {"S": metrics["pa"]["S"], "L": metrics["pa"]["L"]},
                                                 "B": {"S": metrics["pb"]["S"], "L": metrics["pb"]["L"]}}
                                for method in expected:
                                    for product in expected[method]:
                                        assert abs(observed[method][product] - expected[method][product]["mae"]) < 1e-10, ("Figure 5.6 MAE mismatch", method, product, metrics, expected)
                                        assert abs(observed_mape[method][product] - expected[method][product]["mape"]) < 1e-10, ("Figure 5.6 MAPE mismatch", method, product, metrics, expected)
                                record["figure_5_6_metrics"] = expected
                        # Every cross-reference resolves to a Quarto figure and each rendered caption is unique.
                        crossrefs = main.locator("a[href^='#fig-'], a[href*='#fig-']")
                        for link in crossrefs.all():
                            href = link.get_attribute("href") or ""
                            target = href.rsplit("#", 1)[-1]
                            if target.startswith("fig-"):
                                if href.startswith("#"):
                                    assert page.locator(f"#{target}").count() == 1, ("broken figure cross-reference", path, href)
                                else:
                                    target_response = page.request.get(urljoin(page.url,href))
                                    assert target_response.ok, ("broken cross-chapter figure reference", path, href, target_response.status)
                        source_text = Path(path).with_suffix(".qmd").read_text(encoding="utf-8")
                        figure_blocks = [block for block in re.findall(r"(?ms)^::: \{#fig-[^}]+\}\s*\n(.*?)^:::\s*$", source_text) if "<div data-part-figure" in block]
                        caption_texts = []
                        for block in figure_blocks:
                            lines = [line.strip() for line in block.splitlines() if line.strip()]
                            captions_in_block = [line for line in lines if not line.startswith("<div") and not line.startswith("<!--")]
                            assert len(captions_in_block) == 1, ("figure caption source is ambiguous", path, lines)
                            caption_texts.extend(captions_in_block)
                        assert len(caption_texts) == expected_slots, ("unexpected figure caption source count", path, len(caption_texts))
                        rendered_text = main.inner_text()
                        for caption in caption_texts:
                            assert caption in rendered_text, ("figure caption missing from rendered page text", path, caption)
                        for detail in main.locator("details").all():
                            label = detail.inner_text()
                            if "証明：" in label:
                                assert detail.get_attribute("open") is None, ("proof should start collapsed", path)
                                detail.locator("summary").click()
                                assert detail.get_attribute("open") is not None, ("proof did not open", path)
                                detail.locator("summary").click()
                                assert detail.get_attribute("open") is None, ("proof did not close", path)
                        interactive = {2: ["2.3"], 3: ["3.4"], 4: ["4.5"], 5: ["5.4"]}.get(chapter_on_page, [])
                        for figure_id in interactive:
                            slot = main.locator(f'[data-figure="{figure_id}"]')
                            slider = slot.locator('input[type="range"]')
                            reset = slot.get_by_role("button", name="Reset", exact=True)
                            output = slot.locator("output")
                            assert slider.count() == reset.count() == output.count() == 1, ("interactive controls missing", figure_id)
                            initial_value, initial_output = slider.input_value(), output.inner_text()
                            initial_math_state = output.get_attribute("data-math-state") if figure_id == "5.4" else None
                            if figure_id == "3.4":
                                assert initial_value == "10" and slider.get_attribute("min") == "1" and slider.get_attribute("max") == "100" and slider.get_attribute("step") == "1"
                                assert "0.4000" in initial_output and "4点²" in initial_output
                                slider.evaluate("el => {el.value='1'; el.dispatchEvent(new Event('input',{bubbles:true}));}")
                                assert "4.0000" in output.inner_text()
                                reset.click()
                            elif figure_id == "4.5":
                                assert initial_value == "10" and slider.get_attribute("min") == "0" and slider.get_attribute("max") == "100" and slider.get_attribute("step") == "1"
                                assert "50.0%" in initial_output
                                slider.evaluate("el => {el.value='0'; el.dispatchEvent(new Event('input',{bubbles:true}));}")
                                assert "45.0%" in output.inner_text()
                                reset.click()
                            if figure_id == "5.4":
                                start_state = json.loads(initial_math_state or "{}")
                                assert start_state["t"] == 0 and start_state["mae"] == 3
                                assert start_state["errors"] == [0, 0, 9]
                                assert math.isclose(start_state["rmse"], math.sqrt(27), rel_tol=0, abs_tol=1e-12)
                                assert "MAE = 3.000 個/週" in initial_output
                                assert "RMSE = 5.196 個/週" in initial_output
                                assert slider.get_attribute("min") == "0" and slider.get_attribute("max") == "3"
                                assert slider.get_attribute("step") == "0.1" and slider.get_attribute("aria-label")

                                # The mathematical meaning is reviewed against the approved manuscript.
                                # The stable author-owned anchor tests the actual reader-visible equation.
                                formula = main.locator("#fig54-rmse-formula .math.inline")
                                assert formula.count() == 1, "Figure 5.4 inline equation missing or duplicated"

                                def visible_formula():
                                    formula.wait_for(state="visible")
                                    state = formula.evaluate("""el => {
                                        const child=el.firstElementChild, rect=child?.getBoundingClientRect();
                                        const style=child && getComputedStyle(child);
                                        return {source:el.getAttribute('data-latex') || el.querySelector('[data-latex]')?.getAttribute('data-latex') || '',
                                                text:(el.innerText||'').trim(),
                                                visible:!!child && child.getClientRects().length>0 && rect.width>0 && rect.height>0 &&
                                                    style.display!=='none' && style.visibility!=='hidden'};
                                    }""")
                                    assert state["visible"] and state["text"], state
                                    assert not re.search(r"\\[A-Za-z]+|\\[()\[\]]|\$\$?", state["text"]), state
                                    return state

                                initial_formula = visible_formula()
                                initial_static_math_count = main.locator(".math").count()

                            svg_index = 1 if figure_id == "5.4" else 0
                            svg = slot.locator("svg.responsive-figure").nth(svg_index)
                            marker = svg.locator('circle[data-selected-point="true"]')
                            assert marker.count() == 1, ("selected point missing", figure_id)

                            if figure_id == "5.4":
                                slider.evaluate("el => {el.value='1.5'; el.dispatchEvent(new Event('input',{bubbles:true}));}")
                                middle = json.loads(output.get_attribute("data-math-state"))
                                expected_middle_rmse = math.sqrt((2*1.5**2 + (9-2*1.5)**2)/3)
                                assert middle["t"] == 1.5 and middle["mae"] == 3 and middle["errors"] == [1.5, 1.5, 6], middle
                                assert math.isclose(middle["rmse"], expected_middle_rmse, rel_tol=0, abs_tol=1e-12), middle
                                assert f"RMSE = {expected_middle_rmse:.3f} 個/週" in output.inner_text()
                                middle_marker = svg.locator('circle[data-selected-point="true"]')
                                assert middle_marker.count() == 1
                                assert math.isclose(float(middle_marker.get_attribute("data-selected-x")), 1.5, abs_tol=1e-12)
                                assert math.isclose(float(middle_marker.get_attribute("data-selected-y")), expected_middle_rmse, abs_tol=1e-12)
                            old_point = (marker.get_attribute("cx"), marker.get_attribute("cy"))

                            slider.evaluate("el => {el.value=el.max; el.dispatchEvent(new Event('input',{bubbles:true}));}")
                            if figure_id == "5.4":
                                dynamic = json.loads(output.get_attribute("data-math-state"))
                                assert dynamic["t"] == 3 and dynamic["mae"] == 3 and dynamic["errors"] == [3,3,3], dynamic
                                assert math.isclose(dynamic["rmse"], 3, rel_tol=0, abs_tol=1e-12), dynamic
                                assert "MAE = 3.000 個/週" in output.inner_text() and "RMSE = 3.000 個/週" in output.inner_text()
                                assert output.locator(".math").count() == 0
                                assert not re.search(r"\\[A-Za-z]+|\\[()\[\]]|\$\$?", output.inner_text()), output.inner_text()
                                panels = slot.locator(".figure-panel")
                                assert panels.count() == 2
                                assert [panels.nth(i).locator(".figure-legend").count() for i in range(2)] == [1, 1]
                                assert [panels.nth(i).locator(".figure-legend-item").count() for i in range(2)] == [2, 4]
                                assert main.locator(".math").count() == initial_static_math_count, "static math wrappers changed after numeric update"
                                assert visible_formula() == initial_formula, "static formula changed after numeric update"
                            else:
                                assert output.inner_text() != initial_output, ("slider did not update value", figure_id)
                            marker = svg.locator('circle[data-selected-point="true"]')
                            new_point = (marker.get_attribute("cx"), marker.get_attribute("cy"))
                            assert new_point != old_point, ("slider did not move selected point", figure_id, old_point, new_point)
                            px, py = float(new_point[0]), float(new_point[1])
                            x, y = float(marker.get_attribute("data-selected-x")), float(marker.get_attribute("data-selected-y"))
                            xmin, xmax = float(svg.get_attribute("data-domain-xmin")), float(svg.get_attribute("data-domain-xmax"))
                            ymin, ymax = float(svg.get_attribute("data-domain-ymin")), float(svg.get_attribute("data-domain-ymax"))
                            bounds = json.loads(svg.get_attribute("data-plot-bounds"))
                            assert abs(px-(bounds["L"]+(x-xmin)/(xmax-xmin)*(bounds["W"]-bounds["L"]-bounds["R"]))) < .02, ("selected x coordinate mismatch", figure_id)
                            assert abs(py-(bounds["T"]+(bounds["H"]-bounds["T"]-bounds["B"])-(y-ymin)/(ymax-ymin)*(bounds["H"]-bounds["T"]-bounds["B"]))) < .02, ("selected y coordinate mismatch", figure_id)
                            if figure_id == "5.4":
                                selected_state = json.loads(output.get_attribute("data-math-state"))
                                assert math.isclose(x, selected_state["t"], abs_tol=1e-12)
                                assert math.isclose(y, selected_state["rmse"], abs_tol=1e-12)
                            if figure_id == "3.4":
                                assert math.isclose(y, 4/x, abs_tol=1e-12) and x == 100
                            elif figure_id == "4.5":
                                assert math.isclose(y, 45+50*x, abs_tol=1e-12) and x == 1
                                slider.evaluate("el => {el.value='80'; el.dispatchEvent(new Event('input',{bubbles:true}));}")
                                assert "85.0%" in output.inner_text()
                                assert math.isclose(float(svg.locator('circle[data-selected-point="true"]').get_attribute("data-selected-y")),85,abs_tol=1e-12)
                            guides = svg.locator(".interactive-guide")
                            assert guides.count() >= 2, ("selection guides missing", figure_id)
                            if figure_id in {"2.3", "3.4", "4.5", "5.4"}:
                                play = slot.get_by_role("button", name="Play", exact=True)
                                pause = slot.get_by_role("button", name="Pause", exact=True)
                                assert play.count() == pause.count() == 1, ("Play/Pause missing", figure_id)
                                before = output.inner_text()
                                before_state = output.get_attribute("data-math-state") if figure_id == "5.4" else None
                                play.click()
                                if figure_id == "5.4":
                                    page.wait_for_function("arg => document.querySelector(arg.selector)?.dataset.mathState !== arg.before", arg={"selector":f'[data-figure="{figure_id}"] output',"before":before_state}, timeout=2500)
                                else:
                                    page.wait_for_function("arg => document.querySelector(arg.selector)?.textContent !== arg.before", arg={"selector":f'[data-figure="{figure_id}"] output',"before":before}, timeout=2500)
                                pause.click()
                                if figure_id == "5.4":
                                    state = json.loads(output.get_attribute("data-math-state"))
                                    expected_rmse = math.sqrt(sum(value*value for value in state["errors"])/3)
                                    expected_errors = [state["t"], state["t"], 9-2*state["t"]]
                                    expected_mae = sum(abs(value) for value in expected_errors)/3
                                    assert 0 <= state["t"] <= 3 and abs(state["rmse"]-expected_rmse) < 1e-12, state
                                    assert state["errors"] == expected_errors and abs(state["mae"]-expected_mae) < 1e-12, state
                                    assert f"RMSE = {expected_rmse:.3f} 個/週" in output.inner_text()
                                    assert output.locator(".math").count() == 0
                                paused = output.inner_text()
                                paused_slider_value = slider.input_value()
                                paused_math_state = output.get_attribute("data-math-state") if figure_id == "5.4" else None
                                page.wait_for_timeout(220)
                                assert output.inner_text() == paused and slider.input_value() == paused_slider_value, ("Pause failed", figure_id)
                                if figure_id == "5.4":
                                    assert output.get_attribute("data-math-state") == paused_math_state, ("Pause changed numeric state", paused_math_state, output.get_attribute("data-math-state"))
                            if figure_id == "5.4":
                                slider.evaluate("el => {el.value='1.5'; el.dispatchEvent(new Event('input',{bubbles:true}));}")
                                assert json.loads(output.get_attribute("data-math-state"))["t"] == 1.5, "Reset setup did not change the state"
                            reset.click()
                            assert slider.input_value() == initial_value, ("slider Reset failed", figure_id)
                            if figure_id == "5.4":
                                state = json.loads(output.get_attribute("data-math-state"))
                                assert state["t"] == 0 and state["mae"] == 3 and state["errors"] == [0,0,9], state
                                assert math.isclose(state["rmse"], math.sqrt(27), rel_tol=0, abs_tol=1e-12), state
                                assert "RMSE = 5.196 個/週" in output.inner_text()
                                assert output.locator(".math").count() == 0
                                assert visible_formula() == initial_formula, "static formula changed after Reset"
                                record["figure_5_4"] = {"status": "pass", "formula": initial_formula, "initial": start_state, "middle": middle, "maximum": dynamic, "reset": state, "controls": "Play/Pause/Reset passed"}
                            else:
                                assert output.inner_text() == initial_output, ("slider Reset failed", figure_id)
                        if chapter_on_page == 4:
                            slot = main.locator('[data-figure="4.2"]')
                            resample = slot.get_by_role("button", name="Resample", exact=True)
                            reset = slot.get_by_role("button", name="Reset", exact=True)
                            output = slot.locator("output")
                            initial_output = output.inner_text()
                            sample_text = slot.locator("svg").evaluate("el => el.textContent")
                            assert "重複" in sample_text and "固定抽出" in sample_text, "overlapping sample membership missing"
                            assert resample.count() == reset.count() == 1 and "無作為抽出：" in initial_output
                            resample.click()
                            assert output.inner_text() != initial_output, "Resample did not change the sample"
                            reset.click()
                            assert output.inner_text() == initial_output, "sample Reset did not restore seeded values"
                        record["part_i_interactions"] = "figure references/captions, proofs, slider values and SVG coordinates, animation controls, and seeded resampling checked"
                    for fold in main.locator("details.code-fold").all():
                        if not fold.is_visible():
                            continue
                        assert fold.get_attribute("open") is None, "code initially open"
                        fold.locator("summary").click()
                        assert fold.get_attribute("open") is not None, "code fold did not open"
                        fold.locator("summary").click()
                    for lab in main.locator("[data-concept], #riemann-lab, #secant-lab").all():
                        slider = lab.locator("input[type=range]").first
                        slider.wait_for(state="visible")
                        svg = lab.locator("svg").first
                        svg.wait_for(state="visible")
                        initial = slider.input_value()
                        reset = lab.get_by_role("button", name="Reset", exact=True)
                        kind = lab.get_attribute("data-concept")
                        reset.click()
                        initial = slider.input_value()
                        slider.focus()
                        slider.press("End")
                        assert slider.input_value() != initial or initial == slider.get_attribute("max")
                        reset.click()
                        assert slider.input_value() == initial, "reset did not restore slider"
                        # Verify numerical geometry at reset.
                        if kind == "loss":
                            sliders = lab.locator("input[type=range]")
                            assert sliders.count() == 2, "loss lab must expose both cost coefficients"
                            cu_slider, co_slider = sliders.nth(0), sliders.nth(1)
                            assert (cu_slider.input_value(), co_slider.input_value()) == ("3", "1")
                            output=lab.locator("output")
                            def assert_loss_math(cu,co):
                                page.wait_for_function("""() => {
                                    const e=document.querySelector('[data-concept="loss"] output');
                                    if(!e || !e.dataset.mathSource || e.dataset.typesetSource!==e.dataset.mathSource) return false;
                                    const r=e.getBoundingClientRect(), text=(e.innerText||'').trim();
                                    return e.getClientRects().length>0 && r.width>0 && r.height>0 && text.length>0;
                                }""", timeout=10000)
                                source=output.get_attribute("data-math-source")
                                assert not re.search(r"\\[A-Za-z]+|\\[()\[\]]|\$\$?", output.inner_text()), output.inner_text()
                                assert f"L(e)={cu:.1f}" in source and f"+{co:.1f}" in source, source
                                assert "\\max(e,0)" in source and "\\max(-e,0)" in source, source
                                assert "\\(" not in output.inner_text(), "raw TeX delimiter shown to reader"
                                assert lab.locator("label span").count() >= 2
                                for label in lab.locator("label span").all():
                                    box = label.evaluate("el => {const r=el.getBoundingClientRect();return {width:r.width,height:r.height,text:(el.innerText||'').trim()}}")
                                    assert box["width"] > 0 and box["height"] > 0 and box["text"], box
                                    assert not re.search(r"\\[A-Za-z]+|\\[()\[\]]|\$\$?", box["text"]), box
                            assert lab.get_by_role("button", name="Play", exact=True).count() == 0
                            assert lab.get_by_role("button", name="Pause", exact=True).count() == 0
                            assert_loss_math(3,1)
                            def sampled_losses():
                                return {row["e"]: row["loss"] for row in json.loads(svg.get_attribute("data-loss-values"))}
                            assert svg.locator('polyline[stroke="#d97706"][stroke-dasharray="5 4"]').count() == 1
                            cu_slider.press("End")
                            values = sampled_losses()
                            assert values[0] == 0 and values[4] == 20 and values[-4] == 4, "cost slider does not match displayed curve at cu maximum"
                            co_slider.press("End")
                            values = sampled_losses()
                            assert values[4] == 20 and values[-4] == 20, "coefficient endpoints do not match displayed curve"
                            cu_slider.press("Home")
                            values = sampled_losses()
                            assert values[4] == 4 and values[-4] == 20, "cu minimum does not match displayed curve"
                            co_slider.press("Home")
                            values = sampled_losses()
                            assert values[4] == values[-4] == 4, "both minimum coefficients should match the baseline"
                            cu_slider.evaluate("el => {el.value='2'; el.dispatchEvent(new Event('input',{bubbles:true}))}")
                            co_slider.evaluate("el => {el.value='2'; el.dispatchEvent(new Event('input',{bubbles:true}))}")
                            values = sampled_losses()
                            assert values[2] == values[-2] == 4, "equal cost coefficients must restore symmetry"
                            assert_loss_math(2,2)
                            assert "L(2)=4.0" in output.get_attribute("data-math-source") and "L(-2)=4.0" in output.get_attribute("data-math-source")
                            reset.click()
                            assert (cu_slider.input_value(), co_slider.input_value()) == ("3", "1"), "loss reset did not restore both coefficients"
                            assert_loss_math(3,1)
                            assert "L(2)=6.0" in output.get_attribute("data-math-source") and "L(-2)=2.0" in output.get_attribute("data-math-source")
                            record["loss_lab"] = "numeric formula source, visible equation and labels, sampled values, both endpoints, symmetry, and reset passed"
                            continue
                        play = lab.get_by_role("button", name="Play", exact=True)
                        pause = lab.get_by_role("button", name="Pause", exact=True)
                        if kind == "projection":
                            pts = svg.locator("polyline").all()
                            def vector(poly):
                                a, b = [tuple(map(float, p.split(","))) for p in poly.get_attribute("points").split()]
                                return b[0]-a[0], b[1]-a[1]
                            u, r = vector(pts[-2]), vector(pts[-1])
                            assert abs(u[0]*r[0]+u[1]*r[1]) < 1e-6, "projection not orthogonal"
                        if kind == "binomial":
                            bars = svg.locator("rect").all()
                            assert len(bars) == 11
                            assert abs(sum(float(b.get_attribute("height")) for b in bars)/170-1) < 1e-9, "probability mass not normalized"
                        if kind == "descent":
                            assert abs(float(svg.locator("circle").first.get_attribute("cy"))-(200-170*(0.3/6.6))) < 1e-6, "initial signed error incorrect"
                        if kind in {"descent", "lln"}:
                            before = svg.inner_html()
                            play.click()
                            page.wait_for_timeout(800)
                            pause.click()
                            after = svg.inner_html()
                            assert before != after, "time/iteration animation did not update SVG"
                            page.wait_for_timeout(600)
                            assert svg.inner_html() == after, "pause did not stop SVG"
                        reset.click()
                    assert not page_errors, ("uncaught JavaScript exceptions", page_errors)
                    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 4"), "page horizontal overflow"
                    page.evaluate("document.fonts.ready")
                    record["svg_geometry"] = main.locator("svg[viewBox]").evaluate_all("""svgs => svgs.filter(s => s.getBoundingClientRect().width > 0).map((s,i) => {
                        const outer=s.getBoundingClientRect();
                        const labels=[...s.querySelectorAll('text')].filter(t => t.ownerSVGElement===s).map(t=>{
                            const r=t.getBoundingClientRect();
                            return {text:t.textContent,x:r.x,y:r.y,w:r.width,h:r.height};
                        }).filter(r=>r.w>0 && r.h>0);
                        const outside=labels.filter(r=>r.x<outer.x-2 || r.y<outer.y-2 || r.x+r.w>outer.right+2 || r.y+r.h>outer.bottom+2);
                        const overlaps=[];
                        for(let a=0;a<labels.length;a++) for(let b=a+1;b<labels.length;b++){
                            const p=labels[a],q=labels[b];
                            const w=Math.min(p.x+p.w,q.x+q.w)-Math.max(p.x,q.x);
                            const h=Math.min(p.y+p.h,q.y+q.h)-Math.max(p.y,q.y);
                            if(w>2 && h>2) overlaps.push([p.text,q.text]);
                        }
                        return {index:i,id:s.id,labels:labels.length,outside,overlaps,width:outer.width,height:outer.height};
                    })""")
                    page.evaluate("window.scrollTo(0,0)")
                    screenshot = f"{Path(path).stem}-{width}-pass.png"
                    page.screenshot(path=str(evidence / screenshot), full_page=True, animations="disabled", timeout=60000)
                    record["screenshot"] = screenshot
                    record["status"] = "pass"
                except Exception as exc:
                    record.update(status="fail", error=repr(exc), traceback=traceback.format_exc())
                    failures.append(record)
                    stem = f"{Path(path).stem}-{width}-failure"
                    try:
                        page.screenshot(path=str(evidence / f"{stem}.png"), full_page=False, timeout=15000)
                        record["screenshot"] = f"{stem}.png"
                    except Exception as capture_error:
                        record["screenshot_error"] = repr(capture_error)
                    try:
                        (evidence / f"{stem}.html").write_text(page.content(), encoding="utf-8")
                        record["dom"] = f"{stem}.html"
                    except Exception as capture_error:
                        record["dom_error"] = repr(capture_error)
                finally:
                    record.update(page_errors=page_errors, console_errors=console_errors, request_failures=request_failures)
                    results.append(record)
                    print(json.dumps(record, ensure_ascii=False), flush=True)
                    page.close()
            context.close()
        browser.close()
finally:
    server.shutdown()
    (evidence / "results.json").write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
assert not failures, json.dumps(failures, ensure_ascii=False)
