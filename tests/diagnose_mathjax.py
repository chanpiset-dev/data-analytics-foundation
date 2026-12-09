"""Diagnose the Figure 5.4 dynamic MathJax path in a real Chromium page."""
import argparse
import json
from pathlib import Path
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright

parser = argparse.ArgumentParser()
parser.add_argument("--html", required=True)
parser.add_argument("--output", default="browser-evidence/mathjax-diagnostic")
args = parser.parse_args()

root = Path.cwd().resolve()
html = Path(args.html).resolve()
relative_html = html.relative_to(root).as_posix()
out_dir = Path(args.output)
out_dir.mkdir(parents=True, exist_ok=True)
server = ThreadingHTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory=str(root)))
Thread(target=server.serve_forever, daemon=True).start()
records = []
failed = False
try:
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for width, height in [(1440, 1000), (390, 844)]:
            context = browser.new_context(viewport={"width": width, "height": height}, locale="ja-JP")
            page = context.new_page()
            page_errors, console_errors, request_failures = [], [], []
            page.on("pageerror", lambda error: page_errors.append(str(error)))
            page.on("console", lambda message: console_errors.append(message.text) if message.type == "error" else None)
            page.on("requestfailed", lambda request: request_failures.append({"url":request.url,"failure":request.failure}))
            record = {"viewport":width, "html":str(html), "status":"pending"}
            try:
                response = page.goto(f"http://127.0.0.1:{server.server_port}/{relative_html}", wait_until="load", timeout=60000)
                record["http_status"] = response.status if response else None
                slot = page.locator('[data-figure="5.4"]')
                slider = slot.locator('input[type="range"]')
                output = slot.locator("output")
                record["slot_count"] = slot.count()
                record["slider_count"] = slider.count()
                record["output_count"] = output.count()
                if slot.count() != 1 or slider.count() != 1 or output.count() != 1:
                    raise AssertionError("Figure 5.4 slot/slider/output missing")
                record["before"] = output.evaluate("el => ({text:el.innerText, mathSource:el.dataset.mathSource, typesetSource:el.dataset.typesetSource})")
                slider.evaluate("el => {el.value=el.max; el.dispatchEvent(new Event('input',{bubbles:true}));}")
                record["slider_value_after"] = slider.input_value()
                try:
                    page.wait_for_function(
                        "arg => document.querySelector(arg.selector)?.dataset.mathSource !== arg.before",
                        arg={"selector":'[data-figure="5.4"] output',"before":record["before"]["mathSource"]},
                        timeout=2500,
                    )
                    record["source_changed"] = True
                except Exception as exc:
                    record["source_changed"] = False
                    record["source_wait_error"] = repr(exc)
                record["value_changed"] = output.inner_text() != record["before"]["text"]
                try:
                    page.wait_for_function("""() => {
                        const o=document.querySelector('[data-figure="5.4"] output');
                        return o && o.dataset.mathSource && o.dataset.typesetSource===o.dataset.mathSource && o.querySelector('mjx-container');
                    }""", timeout=15000)
                    record["predicate_passed"] = True
                except Exception as exc:
                    record["predicate_passed"] = False
                    record["wait_error"] = repr(exc)
                record["output_after"] = output.evaluate("el => ({text:el.innerText, html:el.innerHTML, mathSource:el.dataset.mathSource, typesetSource:el.dataset.typesetSource, mjxCount:el.querySelectorAll('mjx-container').length})")
                record["mathjax"] = page.evaluate("""async () => {
                    const m=window.MathJax;
                    const startup=m?.startup?.promise;
                    let startupPromiseState='absent';
                    if (startup && typeof startup.then==='function') {
                      startupPromiseState=await Promise.race([
                        Promise.resolve(startup).then(()=> 'resolved',e=>'rejected: '+String(e)),
                        new Promise(resolve=>setTimeout(()=>resolve('pending after 500ms'),500))
                      ]);
                    }
                    let documentMathCount=null;
                    try { documentMathCount=m?.startup?.document?.math?.length ?? null; } catch(e) {}
                    return {
                      globalType:typeof m, version:m?.version ?? null,
                      typesetPromiseType:typeof m?.typesetPromise,
                      typesetClearType:typeof m?.typesetClear,
                      startupType:typeof m?.startup,
                      startupPromiseState, documentMathCount,
                      mjxContainers:document.querySelectorAll('mjx-container').length,
                      mjxErrors:document.querySelectorAll('mjx-merror').length
                    };
                }""")
                record["slot_dom"] = slot.evaluate("el => el.outerHTML")
                record["status"] = "pass" if record["predicate_passed"] and record["value_changed"] else "fail"
                screenshot = out_dir / f"figure-5.4-{width}-{record['status']}.png"
                slot.screenshot(path=str(screenshot), animations="disabled")
                record["screenshot"] = str(screenshot)
            except Exception as exc:
                record["status"] = "fail"
                record["error"] = repr(exc)
                record["slot_dom"] = page.locator('[data-figure="5.4"]').evaluate("el => el.outerHTML") if page.locator('[data-figure="5.4"]').count() else None
                record["mathjax"] = page.evaluate("""() => ({
                  globalType:typeof window.MathJax,
                  version:window.MathJax?.version ?? null,
                  typesetPromiseType:typeof window.MathJax?.typesetPromise,
                  startupPromiseAvailable:!!window.MathJax?.startup?.promise,
                  mjxContainers:document.querySelectorAll('mjx-container').length,
                  mjxErrors:document.querySelectorAll('mjx-merror').length
                })""")
                screenshot = out_dir / f"figure-5.4-{width}-failure-page.png"
                page.screenshot(path=str(screenshot), full_page=False)
                record["screenshot"] = str(screenshot)
            record["page_errors"] = page_errors
            record["console_errors"] = console_errors
            record["request_failures"] = request_failures
            records.append(record)
            failed = failed or record["status"] != "pass"
            (out_dir / f"figure-5.4-{width}.json").write_text(json.dumps(record,ensure_ascii=False,indent=2),encoding="utf-8")
            print(json.dumps({"viewport":width,"status":record["status"],"predicate_passed":record.get("predicate_passed"),"mathjax":record.get("mathjax"),"page_errors":page_errors,"console_errors":console_errors,"request_failures":request_failures},ensure_ascii=False),flush=True)
            context.close()
        browser.close()
finally:
    server.shutdown()
(out_dir / "summary.json").write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding="utf-8")
if failed:
    raise SystemExit("Figure 5.4 diagnostic failed; full DOM/state/screenshots saved as artifacts")
