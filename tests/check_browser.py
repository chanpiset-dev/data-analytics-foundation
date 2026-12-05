"""Chromium acceptance checks on rendered Quarto pages (desktop and mobile)."""
from pathlib import Path
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from threading import Thread
import json
from playwright.sync_api import sync_playwright

root = Path("_book").resolve()
evidence = Path("browser-evidence")
evidence.mkdir(exist_ok=True)
server = ThreadingHTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory=str(root)))
Thread(target=server.serve_forever, daemon=True).start()
base = f"http://127.0.0.1:{server.server_port}"
paths = ["index.html"] + [f"book/{p.stem}.html" for p in sorted(Path("book").glob("[0-9]*.qmd"))]
assert len(paths) == 20
results = []
failures = []
try:
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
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
                    if main.locator(".math").count():
                        page.wait_for_function("document.querySelector('mjx-container') !== null", timeout=45000)
                        assert not main.locator("mjx-merror").count(), "MathJax error"
                    assert not main.locator("img").evaluate_all("(xs) => xs.some(x => x.complete && x.naturalWidth === 0)"), "broken image"
                    assert not main.locator("body").count()
                    assert not any(x in main.inner_text() for x in ["findfont: Font family", "UserWarning: Glyph"]), "font diagnostic"
                    for diagram in main.locator(".mermaid, .mermaid-js").all():
                        diagram.locator("svg").first.wait_for(state="visible", timeout=20000)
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
                        reset = lab.get_by_role("button", name="Reset", exact=True).or_(lab.get_by_role("button", name="リセット", exact=True))
                        play = lab.get_by_role("button", name="Play", exact=True).or_(lab.get_by_role("button", name="再生", exact=True))
                        pause = lab.get_by_role("button", name="Pause", exact=True).or_(lab.get_by_role("button", name="停止", exact=True))
                        reset.click()
                        initial = slider.input_value()
                        slider.focus()
                        slider.press("End")
                        assert slider.input_value() != initial or initial == slider.get_attribute("max")
                        reset.click()
                        assert slider.input_value() == initial, "reset did not restore slider"
                        before = svg.inner_html()
                        play.click()
                        page.wait_for_timeout(800)
                        pause.click()
                        after = svg.inner_html()
                        assert before != after, "animation did not update SVG"
                        page.wait_for_timeout(600)
                        assert svg.inner_html() == after, "pause did not stop SVG"
                        reset.click()
                    assert not errors, errors
                    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 4"), "page horizontal overflow"
                    record["status"] = "pass"
                except Exception as exc:
                    record.update(status="fail", error=str(exc))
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
