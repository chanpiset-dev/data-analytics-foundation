"""Render only the selected numbered chapters with the installed Quarto CLI."""
import argparse
from pathlib import Path
import re
import subprocess

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--chapters", required=True, help="comma-separated chapter numbers")
args = parser.parse_args()

chapters = {int(value.strip()) for value in args.chapters.split(",") if value.strip()}
if not chapters or any(chapter < 1 or chapter > 56 for chapter in chapters):
    parser.error("chapters must be a comma-separated set of values from 1 through 56")

sources = {int(path.stem[:2]): path for path in Path("book").glob("[0-9][0-9]-*.qmd") if re.match(r"^\d\d-", path.stem)}
missing = chapters - sources.keys()
if missing:
    parser.error(f"chapter sources not found: {sorted(missing)}")

for chapter in sorted(chapters):
    source = sources[chapter]
    print(f"Rendering Chapter {chapter}: {source}", flush=True)
    subprocess.run(["quarto", "render", str(source)], check=True)
