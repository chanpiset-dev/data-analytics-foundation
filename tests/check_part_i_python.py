"""Execute every Part I Python cell in a fresh namespace and save readable output."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "design/authoring/part-01/evidence/step8-python-execution.txt"
records = []

for source in sorted((ROOT / "book").glob("0[1-5]-*.qmd")):
    text = source.read_text(encoding="utf-8")
    cells = re.findall(r"^```\{python\}\n(.*?)^```\s*$", text, re.M | re.S)
    for number, cell in enumerate(cells, 1):
        code = "\n".join(line for line in cell.splitlines() if not line.startswith("#|"))
        namespace = {"__name__": "__main__"}
        capture = StringIO()
        try:
            with redirect_stdout(capture):
                exec(compile(code, f"{source.name}:cell-{number}", "exec"), namespace)
        except Exception as exc:
            raise AssertionError(f"{source.name} Python cell {number} failed: {exc}") from exc
        output = capture.getvalue().strip() or "(no stdout; assertions passed)"
        records.append(f"{source.stem} cell {number}: PASS\n{output}")

# Recompute the Chapter 5.6 comparison directly from the displayed raw arrays.
actual = [10, 12, 8, 10, 100, 120, 80, 100]
forecasts = {
    "A": [8, 10, 6, 8, 90, 110, 70, 90],
    "B": [9, 11, 7, 9, 85, 105, 65, 85],
}
for method, predicted in forecasts.items():
    for product, indexes in (("S", range(4)), ("L", range(4, 8))):
        errors = [abs(actual[i] - predicted[i]) for i in indexes]
        mae = sum(errors) / len(errors)
        mape = 100 * sum(errors[j] / actual[i] for j, i in enumerate(indexes)) / len(errors)
        records.append(f"Figure 5.6 {method}/{product}: MAE={mae:.6f} items/week; MAPE={mape:.6f}%")

expected = {
    ("A", "S"): (2.0, 20.416666666666668),
    ("B", "S"): (1.0, 10.208333333333334),
    ("A", "L"): (10.0, 10.208333333333334),
    ("B", "L"): (15.0, 15.3125),
}
for method, predicted in forecasts.items():
    for product, indexes in (("S", range(4)), ("L", range(4, 8))):
        errors = [abs(actual[i] - predicted[i]) for i in indexes]
        mae = sum(errors) / len(errors)
        mape = 100 * sum(errors[j] / actual[i] for j, i in enumerate(indexes)) / len(errors)
        target = expected[(method, product)]
        assert abs(mae - target[0]) < 1e-12 and abs(mape - target[1]) < 1e-12

assert len(records[:]) == 21, f"expected 17 source cells and 4 independent Figure 5.6 calculations, got {len(records)} records"
OUTPUT.parent.mkdir(parents=True, exist_ok=True)
OUTPUT.write_text("\n\n".join(records) + "\n", encoding="utf-8")
print(f"Part I Python: {len(records)-4}/17 cells passed; independent Figure 5.6 MAE/MAPE: 4/4 passed")
print(f"Evidence: {OUTPUT.relative_to(ROOT)}")
