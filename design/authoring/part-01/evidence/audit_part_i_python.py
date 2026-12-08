"""Run every Python example in the five approved published manuscript sections."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[4]
lines = []
count = 0
for chapter in range(1, 6):
    source = ROOT / "design" / "authoring" / "part-01" / f"chapter-{chapter:02}.md"
    body = source.read_text(encoding="utf-8").split("## 掲載原稿\n", 1)[1].split("\n## Work実装仕様（非掲載）", 1)[0]
    blocks = re.findall(r"^~~~python\s*\n(.*?)^~~~\s*$", body, re.M | re.S)
    for index, code in enumerate(blocks, 1):
        output = StringIO()
        count += 1
        with redirect_stdout(output):
            exec(compile(code, f"chapter-{chapter:02}-example-{index}", "exec"), {})
        lines.append(f"Chapter {chapter}, example {index}: PASS")
        lines.extend(f"  {line}" for line in output.getvalue().splitlines())
print("\n".join([f"Python blocks executed: {count}/17", *lines]))
