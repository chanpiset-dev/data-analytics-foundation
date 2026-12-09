Warning: truncated output (original token count: 15908)
Total output lines: 754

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
args = parser.parse_args()

root = Path("_book").resolve()
evidence = Path("browser-evidence")
evidence.mkdir(exist_ok=True)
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
else:
    assert len(paths) == 57
results = []
failures = []
try:
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        fixture_page = browser.new_page()
        fixture_page.set_content(Path("tests/fixtures/nested-callout-answers.html").read_text(encoding="utf-8"))
        fixture_answers = fixture_page.locator("#quarto-document-content .callout-title-container").filter(has_text="解答・解説：").locator("xpath=../..")
        assert fixture_answers.count() == 2, ("direct answer-callout selector returned the wrong nodes", fixture_answers.count())
        assert fixture_answers.first.get_attribute("id") == "answer-q1"
        assert fixture_answers.first.is_visible()
        hidden_fixture_answer = fixture_answers.nth(1)
        assert hidden_fixture_answer.get_attribute("id") == "answer-q2"
        assert not hidden_fixture_answer.is_visible(), "visibility guard failed to detect an answer inside a collapsed ancestor"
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
                errors = []
                page.on("pageerror", lambda error: errors.append(str(error)))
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
                        page.wait_for_function("document.querySelector('mjx-container') !== null", timeout=45000)
                        assert not main.locator("mjx-merror").count(), "MathJax error"
                    displays = main.locator('.math.display > mjx-container[display="true"]')
                    if path == "book/05-metrics.html":
                        assert displays.count() >= 10, "Chapter 5 should contain many rendered display equations"
                    if displays.count():
                        math_records = displays.evaluate_all("""els => els.map(el => {
                            const wrapper=el.closest('.math.display');
                            const p=wrapper.closest('p') || wrapper;
                            const cs=getComputedStyle(el), ps=getComputedStyle(p);
                            const fs=parseFloat(cs.fontSize);
                            const er=el.getBoundingClientRect(), pr=p.getBoundingClientRect();
                            const visible=el.getClientRects().length>0;
                            const isolated=[...p.childNodes].every(n=>n===wrapper||(n.nodeType===3&&!n.textContent.trim()));
                            return {
                              visible, isolatedMath:isolated,
                              text:el.innerText,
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
                              mathOverflow:el.scrollWidth-el.clientWidth,
                              mathClientWidth:el.clientWidth,
                              mathScrollWidth:el.scrollWidth,
                              mathOverflowMode:cs.overflowX,
                              x:el.getBoundingClientRect().x,
                              paragraphX:p.getBoundingClientRect().x
                            };
                        })""")
                        assert not main.locator("mjx-merror").count(), "MathJax error"
                        visible_math_records = [item for item in math_records if item["visible"]]
                        for item in math_records:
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
                            first_paragraph = first_heading.evaluate("el => el.nextElementSibling")
                            assert first_paragraph and first_heading.evaluate("el => el.nextElementSibling?.tagName.toLowerCase()") == "p", "Part I heading must lead into its explanation"
                            assert first_heading.evaluate("el => !el.nextElementSibling.querySelector('strong')"), "Part I must not start with a standalone bold question"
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
                                const overflow=p.scrollWidth-p.…5908 tokens truncated…                                     "B": {"S": metrics["pb"]["S"], "L": metrics["pb"]["L"]}}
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
                        captions = main.locator(".figure-caption")
                        assert captions.count() >= expected_slots, ("Quarto figure captions missing", path, captions.count())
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
                            initial_math_source = output.get_attribute("data-math-source") if figure_id == "5.4" else None
                            svg_index = 1 if figure_id == "5.4" else 0
                            svg = slot.locator("svg.responsive-figure").nth(svg_index)
                            marker = svg.locator('circle[data-selected-point="true"]')
                            assert marker.count() == 1, ("selected point missing", figure_id)
                            old_point = (marker.get_attribute("cx"), marker.get_attribute("cy"))
                            slider.evaluate("el => {el.value=el.max; el.dispatchEvent(new Event('input',{bubbles:true}));}")
                            assert output.inner_text() != initial_output, ("slider did not update value", figure_id)
                            if figure_id == "5.4":
                                page.wait_for_function("""() => {
                                    const o=document.querySelector('[data-figure="5.4"] output');
                                    return o && o.dataset.mathSource && o.dataset.typesetSource===o.dataset.mathSource && o.querySelector('mjx-container');
                                }""", timeout=15000)
                                dynamic = output.evaluate("el => ({source:el.dataset.mathSource, rendered:el.dataset.typesetSource, text:el.innerText})")
                                assert "RMSE" in dynamic["source"] and "=3.000" in dynamic["source"]
                                assert dynamic["source"] == dynamic["rendered"] and "$" not in dynamic["text"]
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
                            guides = svg.locator(".interactive-guide")
                            assert guides.count() >= 2, ("selection guides missing", figure_id)
                            if figure_id in {"2.3", "5.4"}:
                                play = slot.get_by_role("button", name="Play", exact=True)
                                pause = slot.get_by_role("button", name="Pause", exact=True)
                                assert play.count() == pause.count() == 1, ("Play/Pause missing", figure_id)
                                before = output.inner_text()
                                play.click()
                                if figure_id == "5.4":
                                    before = output.get_attribute("data-math-source")
                                    page.wait_for_function("arg => document.querySelector(arg.selector)?.dataset.mathSource !== arg.before", {"selector":f'[data-figure="{figure_id}"] output',"before":before}, timeout=2500)
                                else:
                                    page.wait_for_function("arg => document.querySelector(arg.selector)?.textContent !== arg.before", {"selector":f'[data-figure="{figure_id}"] output',"before":before}, timeout=2500)
                                pause.click()
                                if figure_id == "5.4":
                                    page.wait_for_function("""() => {
                                        const o=document.querySelector('[data-figure="5.4"] output');
                                        return o && o.dataset.mathSource && o.dataset.typesetSource===o.dataset.mathSource && o.querySelector('mjx-container');
                                    }""", timeout=15000)
                                paused = output.inner_text()
                                page.wait_for_timeout(220)
                                assert output.inner_text() == paused, ("Pause failed", figure_id)
                            reset.click()
                            assert slider.input_value() == initial_value, ("slider Reset failed", figure_id)
                            if figure_id == "5.4":
                                page.wait_for_function("""() => {
                                    const o=document.querySelector('[data-figure="5.4"] output');
                                    return o && o.dataset.mathSource===o.dataset.typesetSource && o.querySelector('mjx-container');
                                }""", timeout=15000)
                                assert output.get_attribute("data-math-source") == initial_math_source, ("dynamic formula Reset failed", initial_math_source, output.get_attribute("data-math-source"))
                            else:
                                assert output.inner_text() == initial_output, ("slider Reset failed", figure_id)
                        if chapter_on_page == 4:
                            slot = main.locator('[data-figure="4.2"]')
                            resample = slot.get_by_role("button", name="Resample", exact=True)
                            reset = slot.get_by_role("button", name="Reset", exact=True)
                            output = slot.locator("output")
                            initial_output = output.inner_text()
                            assert "重複" in slot.locator("svg").inner_text() and "固定抽出" in slot.locator("svg").inner_text(), "overlapping sample membership missing"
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
                                    return e && e.dataset.mathSource && e.dataset.typesetSource===e.dataset.mathSource && e.querySelectorAll('mjx-container').length>=2;
                                }""", timeout=10000)
                                source=output.get_attribute("data-math-source")
                                assert f"L(e)={cu:.1f}" in source and f"+{co:.1f}" in source, source
                                assert "\\max(e,0)" in source and "\\max(-e,0)" in source, source
                                assert "\\(" not in output.inner_text(), "raw TeX delimiter shown to reader"
                                assert lab.locator("label span mjx-container").count() >= 2, "cost-coefficient labels are not typeset"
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
                            record["loss_lab"] = "dynamic MathJax formula, rendered coefficient labels, sampled values, both endpoints, symmetry, and reset passed"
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
                    assert not errors, errors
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
                    page.screenshot(path=str(evidence / f"{Path(path).stem}-{width}-failure.png"), full_page=False)
                finally:
                    results.append(record)
                    print(json.dumps(record, ensure_ascii=False), flush=True)
                    page.close()
            context.close()
        browser.close()
finally:
    server.shutdown()
    (evidence / "results.json").write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
assert not failures, json.dumps(failures, ensure_ascii=False)
1d3db713f6ea614cdc1409403897dcbae2e87e1b