"""Validate static MathJax plus numeric-only Figure 5.4 interactions."""
import argparse
import json
import math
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
records, failed = [], False

def read_state(output):
    return json.loads(output.get_attribute("data-math-state"))

def assert_state(state, expected_t=None):
    if expected_t is not None:
        assert math.isclose(state["t"], expected_t, abs_tol=1e-12), state
    expected_rmse = math.sqrt(sum(value * value for value in state["errors"]) / 3)
    assert math.isclose(state["mae"], 3, abs_tol=1e-12), state
    assert math.isclose(state["rmse"], expected_rmse, abs_tol=1e-12), state
    assert len(state["errors"]) == 3, state

try:
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for width, height in [(1440, 1000), (390, 844)]:
            context = browser.new_context(viewport={"width": width, "height": height}, locale="ja-JP")
            page = context.new_page()
            page_errors, console_errors, request_failures = [], [], []
            page.on("pageerror", lambda error: page_errors.append(str(error)))
            page.on("console", lambda message: console_errors.append(message.text) if message.type == "error" else None)
            page.on("requestfailed", lambda request: request_failures.append({"url": request.url, "failure": request.failure}))
            record = {"viewport": width, "html": str(html), "status": "pending"}
            slot = page.locator('[data-figure="5.4"]')
            output = slot.locator("output")
            try:
                response = page.goto(f"http://127.0.0.1:{server.server_port}/{relative_html}", wait_until="load", timeout=60000)
                record["http_status"] = response.status if response else None
                record["slot_count"] = slot.count()
                record["slider_count"] = slot.locator('input[type="range"]').count()
                record["output_count"] = output.count()
                assert record["http_status"] == 200
                assert record["slot_count"] == record["slider_count"] == record["output_count"] == 1
                record["math_sources"] = page.locator(".math, script[type*='math/tex']").evaluate_all(
                    "els => els.map(el => ({tag:el.tagName, className:el.className, text:el.textContent, html:el.outerHTML}))")
                assert any("2t^2" in item["text"] and "9-2t" in item["text"] for item in record["math_sources"]), record["math_sources"]
                page.wait_for_function("() => document.querySelector('#quarto-document-content mjx-container')", timeout=15000)
                static_math = page.locator("#quarto-document-content mjx-container")
                record["static_math_count_initial"] = static_math.count()
                record["static_math_initial"] = static_math.evaluate_all("els => els.map(el => el.outerHTML)")
                assert record["static_math_count_initial"] >= 1
                start_state = read_state(output)
                assert_state(start_state, expected_t=0)
                assert start_state["errors"] == [0, 0, 9] and math.isclose(start_state["rmse"], math.sqrt(27)), start_state
                record["initial_output"] = output.inner_text()
                assert "MAE = 3.000 個/週" in record["initial_output"]
                assert "RMSE = 5.196 個/週" in record["initial_output"]
                record["output_mjx_initial"] = output.locator("mjx-container").count()
                assert record["output_mjx_initial"] == 0

                slider = slot.locator('input[type="range"]')
                svg = slot.locator("svg.responsive-figure").nth(1)
                marker = svg.locator('circle[data-selected-point="true"]')
                assert marker.count() == 1
                initial_point = (marker.get_attribute("cx"), marker.get_attribute("cy"))
                slider.evaluate("el => {el.value='1.5'; el.dispatchEvent(new Event('input',{bubbles:true}));}")
                middle_state = read_state(output)
                assert_state(middle_state, expected_t=1.5)
                assert middle_state["errors"] == [1.5, 1.5, 6]
                assert math.isclose(middle_state["rmse"], math.sqrt(13.5), abs_tol=1e-12), middle_state
                assert "RMSE = 3.674 個/週" in output.inner_text()
                record["middle_state"] = middle_state
                middle_point = (marker.get_attribute("cx"), marker.get_attribute("cy"))
                assert middle_point != initial_point
                record["graph_marker_changed_at_middle"] = True

                slider.evaluate("el => {el.value=el.max; el.dispatchEvent(new Event('input',{bubbles:true}));}")
                record["slider_after_max"] = slider.input_value()
                max_state = read_state(output)
                assert_state(max_state, expected_t=3)
                assert max_state["errors"] == [3, 3, 3]
                record["max_state"] = max_state
                record["max_output"] = output.inner_text()
                assert "MAE = 3.000 個/週" in record["max_output"]
                assert "RMSE = 3.000 個/週" in record["max_output"]
                assert "$" not in record["max_output"]
                assert output.locator("mjx-container").count() == 0
                point_at_max = (marker.get_attribute("cx"), marker.get_attribute("cy"))
                assert point_at_max != initial_point, (initial_point, point_at_max)
                record["graph_marker_changed"] = True
                record["static_math_count_after_slider"] = static_math.count()
                record["static_math_after_slider"] = static_math.evaluate_all("els => els.map(el => el.outerHTML)")
                assert record["static_math_after_slider"] == record["static_math_initial"]
                screenshot = out_dir / f"figure-5.4-{width}-max.png"
                slot.screenshot(path=str(screenshot), animations="disabled")
                record["max_screenshot"] = str(screenshot)

                play = slot.get_by_role("button", name="Play", exact=True)
                pause = slot.get_by_role("button", name="Pause", exact=True)
                reset = slot.get_by_role("button", name="Reset", exact=True)
                assert play.count() == pause.count() == reset.count() == 1
                before_play = output.get_attribute("data-math-state")
                play.click()
                page.wait_for_function("arg => document.querySelector(arg.selector)?.dataset.mathState !== arg.before",
                                       arg={"selector": '[data-figure="5.4"] output', "before": before_play},
                                       timeout=2500)
                pause.click()
                paused_state = output.get_attribute("data-math-state")
                assert_state(json.loads(paused_state))
                page.wait_for_timeout(250)
                assert output.get_attribute("data-math-state") == paused_state, "Pause did not stop numeric updates"
                record["play_pause_state"] = json.loads(paused_state)

                reset.click()
                assert slider.input_value() == "0"
                reset_state = read_state(output)
                assert_state(reset_state, expected_t=0)
                assert reset_state == start_state
                assert "RMSE = 5.196 個/週" in output.inner_text()
                assert output.locator("mjx-container").count() == 0
                assert static_math.evaluate_all("els => els.map(el => el.outerHTML)") == record["static_math_initial"]
                assert not page_errors, page_errors
                assert not console_errors, console_errors
                assert not request_failures, request_failures
                record["status"] = "pass"
            except Exception as exc:
                record["status"] = "fail"
                record["error"] = repr(exc)
                try:
                    record["slot_dom"] = slot.evaluate("el => el.outerHTML")
                    if output.count():
                        record["output_state"] = output.evaluate("el => ({text:el.innerText, html:el.innerHTML, state:el.dataset.mathState, mjxCount:el.querySelectorAll('mjx-container').length})")
                    record["mathjax_state"] = page.evaluate("""() => ({
                        version: window.MathJax?.version ?? null,
                        startupPromise: !!window.MathJax?.startup?.promise,
                        typesetPromise: typeof window.MathJax?.typesetPromise,
                        startupState: window.MathJax?.startup?.document?.state ?? null,
                        mathItemCount: window.MathJax?.startup?.document?.math?.length ?? null,
                        staticMathCount: document.querySelectorAll('#quarto-document-content mjx-container').length,
                        mathSources: Array.from(document.querySelectorAll('.math, script[type*="math/tex"]')).map(el => ({tag:el.tagName, className:el.className, text:el.textContent, html:el.outerHTML}))
                    })""")
                except Exception as diagnostic_error:
                    record["diagnostic_capture_error"] = repr(diagnostic_error)
                screenshot = out_dir / f"figure-5.4-{width}-failure.png"
                page.screenshot(path=str(screenshot), full_page=False)
                record["failure_screenshot"] = str(screenshot)
            record["page_errors"] = page_errors
            record["console_errors"] = console_errors
            record["request_failures"] = request_failures
            records.append(record)
            (out_dir / f"figure-5.4-{width}.json").write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8")
            print(json.dumps({"viewport": width, "status": record["status"], "initial_math": record.get("static_math_count_initial"),
                              "state": record.get("max_state"), "page_errors": page_errors, "console_errors": console_errors,
                              "request_failures": request_failures}, ensure_ascii=False), flush=True)
            failed = failed or record["status"] != "pass"
            context.close()
        browser.close()
finally:
    server.shutdown()
(out_dir / "summary.json").write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8")
if failed:
    raise SystemExit("Figure 5.4 stable-display diagnostic failed; evidence was saved")
