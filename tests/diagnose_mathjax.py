"""Validate static MathJax plus numeric-only Figure 5.4 interactions."""
import argparse
import json
import math
import traceback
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
    expected_errors = [state["t"], state["t"], 9 - 2 * state["t"]]
    expected_mae = sum(abs(value) for value in expected_errors) / 3
    expected_rmse = math.sqrt(sum(value * value for value in expected_errors) / 3)
    assert all(math.isclose(a, b, abs_tol=1e-12) for a, b in zip(state["errors"], expected_errors)), state
    assert math.isclose(state["mae"], expected_mae, abs_tol=1e-12), state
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
            stage = "navigation"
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
                stage = "static_math_source"
                page.wait_for_function("() => document.querySelector('.math mjx-math[data-latex]')", timeout=15000)
                record["math_sources"] = page.locator(".math, script[type*='math/tex']").evaluate_all(
                    """els => els.map(el => {
                        const math = el.matches("mjx-math") ? el : el.querySelector("mjx-math");
                        return {tag:el.tagName, className:el.className, text:el.textContent,
                                latex:math?.getAttribute("data-latex") ?? el.getAttribute("data-latex"),
                                html:el.outerHTML};
                    })""")
                expected_latex = r"\mathrm{RMSE}(t)=\sqrt{\frac{2t^2+(9-2t)^2}{3}}"
                assert any(expected_latex in (item["latex"] or "") for item in record["math_sources"]), record["math_sources"]
                page.wait_for_function("() => document.querySelector('#quarto-document-content mjx-container')", timeout=15000)
                static_math = page.locator("#quarto-document-content mjx-container")
                record["static_math_count_initial"] = static_math.count()
                record["static_math_initial"] = static_math.evaluate_all("els => els.map(el => el.outerHTML)")
                record["mathjax_display"] = static_math.evaluate_all("""els => els.map(el => {
                    const r = el.getBoundingClientRect(), m = el.querySelector("mjx-math");
                    const content = document.querySelector("#quarto-document-content").getBoundingClientRect();
                    return {visible: !!(r.width > 0 && r.height > 0 && getComputedStyle(el).visibility !== "hidden"),
                            width: r.width, height: r.height, right: r.right, contentRight: content.right,
                            withinContent: r.left >= content.left - 1 && r.right <= content.right + 1,
                            latex: m?.getAttribute("data-latex") ?? null,
                            hasRoot: !!m, hasSquareRoot: !!m?.querySelector("mjx-sqrt"),
                            hasFraction: !!m?.querySelector("mjx-frac")};
                })""")
                assert record["static_math_count_initial"] >= 1
                assert any(item["visible"] and item["hasRoot"] and item["hasSquareRoot"] and item["hasFraction"]
                           and item["withinContent"] and expected_latex in (item["latex"] or "")
                           for item in record["mathjax_display"]), record["mathjax_display"]
                stage = "initial_numeric_state"
                start_state = read_state(output)
                assert_state(start_state, expected_t=0)
                assert start_state["errors"] == [0, 0, 9] and math.isclose(start_state["rmse"], math.sqrt(27)), start_state
                record["initial_output"] = output.inner_text()
                assert "MAE = 3.000 個/週" in record["initial_output"]
                assert "RMSE = 5.196 個/週" in record["initial_output"]
                record["output_mjx_initial"] = output.locator("mjx-container").count()
                assert record["output_mjx_initial"] == 0

                slider = slot.locator('input[type="range"]')
                assert slider.get_attribute("min") == "0" and slider.get_attribute("max") == "3"
                assert slider.get_attribute("step") == "0.1" and slider.input_value() == "0"
                first_svg = slot.locator("svg.responsive-figure").nth(0)
                svg = slot.locator("svg.responsive-figure").nth(1)
                marker = svg.locator('circle[data-selected-point="true"]')
                assert marker.count() == 1
                initial_series = json.loads(first_svg.get_attribute("data-series-data"))
                assert initial_series[0]["points"] == [[1, 0], [2, 0], [3, 9]], initial_series
                initial_point = (marker.get_attribute("cx"), marker.get_attribute("cy"))
                stage = "middle_slider_graph"
                slider.evaluate("el => {el.value='1.5'; el.dispatchEvent(new Event('input',{bubbles:true}));}")
                middle_state = read_state(output)
                assert_state(middle_state, expected_t=1.5)
                assert middle_state["errors"] == [1.5, 1.5, 6]
                assert math.isclose(middle_state["rmse"], math.sqrt(13.5), abs_tol=1e-12), middle_state
                assert "RMSE = 3.674 個/週" in output.inner_text()
                record["middle_state"] = middle_state
                assert "MAE = 3.000 個/週" in output.inner_text()
                assert "RMSE = 3.674 個/週" in output.inner_text()
                selected_x = float(marker.get_attribute("data-selected-x"))
                selected_y = float(marker.get_attribute("data-selected-y"))
                assert math.isclose(selected_x, 1.5, abs_tol=1e-12)
                assert math.isclose(selected_y, math.sqrt(13.5), abs_tol=1e-12)
                middle_series = json.loads(first_svg.get_attribute("data-series-data"))
                assert middle_series[0]["points"] == [[1, 1.5], [2, 1.5], [3, 6]], middle_series
                rmse_points = json.loads(svg.get_attribute("data-series-data"))[0]["points"]
                assert rmse_points[15][0] == 1.5 and math.isclose(rmse_points[15][1], math.sqrt(13.5), abs_tol=1e-12)
                middle_point = (marker.get_attribute("cx"), marker.get_attribute("cy"))
                assert middle_point != initial_point
                record["graph_marker_changed_at_middle"] = True
                record["graph_middle_data"] = {"selected_x": selected_x, "selected_y": selected_y,
                                               "error_points": middle_series[0]["points"],
                                               "rmse_curve_point": rmse_points[15]}

                stage = "maximum_slider_graph"
                slider.evaluate("el => {el.value=el.max; el.dispatchEvent(new Event('input',{bubbles:true}));}")
                record["slider_after_max"] = slider.input_value()
                max_state = read_state(output)
                assert_state(max_state, expected_t=3)
                assert max_state["errors"] == [3, 3, 3]
                record["max_state"] = max_state
                record["max_output"] = output.inner_text()
                panels = slot.locator(".figure-panel")
                legend_counts = [panels.nth(i).locator(".figure-legend").count() for i in range(panels.count())]
                legend_items = [panels.nth(i).locator(".figure-legend-item").count() for i in range(panels.count())]
                record["legend_counts"] = legend_counts
                record["legend_item_counts"] = legend_items
                assert panels.count() == 2 and legend_counts == [1, 1] and legend_items == [2, 4], (legend_counts, legend_items)
                assert "選択値：t = 3.0 個/週" in record["max_output"]
                assert "MAE = 3.000 個/週" in record["max_output"]
                assert "RMSE = 3.000 個/週" in record["max_output"]
                assert "$" not in record["max_output"]
                assert output.locator("mjx-container").count() == 0
                point_at_max = (marker.get_attribute("cx"), marker.get_attribute("cy"))
                assert point_at_max != initial_point, (initial_point, point_at_max)
                assert float(marker.get_attribute("data-selected-x")) == 3
                assert float(marker.get_attribute("data-selected-y")) == 3
                max_series = json.loads(first_svg.get_attribute("data-series-data"))
                assert max_series[0]["points"] == [[1, 3], [2, 3], [3, 3]], max_series
                record["graph_marker_changed"] = True
                record["graph_max_data"] = max_series[0]["points"]
                record["static_math_count_after_slider"] = static_math.count()
                record["static_math_after_slider"] = static_math.evaluate_all("""els => els.map(el => {
                    const math = el.querySelector("mjx-math");
                    return {latex: math?.getAttribute("data-latex") ?? null,
                            hasSquareRoot: !!math?.querySelector("mjx-sqrt"),
                            hasFraction: !!math?.querySelector("mjx-frac")};
                })""")
                assert [item["latex"] for item in record["static_math_after_slider"]] == [item["latex"] for item in record["mathjax_display"]]
                assert all(item["hasSquareRoot"] and item["hasFraction"] for item in record["static_math_after_slider"])
                screenshot = out_dir / f"figure-5.4-{width}-max.png"
                page.screenshot(path=str(screenshot), full_page=True, animations="disabled")
                record["max_screenshot"] = str(screenshot)

                stage = "play_pause"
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
                paused_values = json.loads(paused_state)
                assert_state(paused_values)
                assert f"選択値：t = {paused_values['t']:.1f} 個/週" in output.inner_text()
                assert f"MAE = {paused_values['mae']:.3f} 個/週" in output.inner_text()
                assert f"RMSE = {paused_values['rmse']:.3f} 個/週" in output.inner_text()
                page.wait_for_timeout(250)
                assert output.get_attribute("data-math-state") == paused_state, "Pause did not stop numeric updates"
                record["play_pause_state"] = paused_values

                stage = "reset"
                reset.click()
                assert slider.input_value() == "0"
                reset_state = read_state(output)
                record["reset_state"] = reset_state
                record["reset_output"] = output.inner_text()
                record["slider_after_reset"] = slider.input_value()
                assert_state(reset_state, expected_t=0)
                assert reset_state == start_state
                assert "MAE = 3.000 個/週" in output.inner_text()
                assert "RMSE = 5.196 個/週" in output.inner_text()
                assert output.locator("mjx-container").count() == 0
                record["static_math_after_reset"] = static_math.evaluate_all("""els => els.map(el => {
                    const math = el.querySelector("mjx-math");
                    return {latex: math?.getAttribute("data-latex") ?? null,
                            hasSquareRoot: !!math?.querySelector("mjx-sqrt"),
                            hasFraction: !!math?.querySelector("mjx-frac")};
                })""")
                assert [item["latex"] for item in record["static_math_after_reset"]] == [item["latex"] for item in record["mathjax_display"]]
                assert all(item["hasSquareRoot"] and item["hasFraction"] for item in record["static_math_after_reset"])
                assert not page_errors, page_errors
                assert not console_errors, console_errors
                assert not request_failures, request_failures
                record["status"] = "pass"
            except Exception as exc:
                record["status"] = "fail"
                record["failure_stage"] = stage
                record["error"] = repr(exc)
                record["traceback"] = traceback.format_exc()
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
