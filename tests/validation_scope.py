"""Choose a conservative browser validation scope from the effective Git diff."""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess

PART_I = {1, 2, 3, 4, 5}
CHAPTER = re.compile(r"book/(\d{2})-[^/]+\.qmd$")

def classify(changes, part_i_isolated):
    chapters = set()
    for status, path in changes:
        if path.startswith("design/"):
            continue
        match = CHAPTER.fullmatch(path)
        if status == "M" and match and 1 <= int(match[1]) <= 56:
            chapters.add(int(match[1]))
        elif status == "M" and path == "assets/part-i-figures.js" and part_i_isolated:
            chapters.update(PART_I)
        else:
            return "full", set(), f"global, structural or unclassified change: {status} {path}"
    if not chapters:
        return "full", set(), "no chapter changes identified; fail closed"
    return "targeted", chapters, "modified chapters and verified Part I dependencies"

def isolated_part_i():
    # The asset must be loaded only by Part I sources, not injected book-wide.
    files = [Path("index.qmd"), *Path("book").rglob("*.qmd")]
    references = {p.as_posix() for p in files if "part-i-figures.js" in p.read_text(encoding="utf-8") or "data-part-figure" in p.read_text(encoding="utf-8")}
    expected = {p.as_posix() for p in files if CHAPTER.fullmatch(p.as_posix()) and int(CHAPTER.fullmatch(p.as_posix())[1]) in PART_I}
    config = Path("_quarto.yml").read_text(encoding="utf-8")
    # The current sole config reference is a resource-copy entry, not a script include.
    config_refs = [line.strip() for line in config.splitlines() if "part-i-figures.js" in line]
    global_refs = [p for p in Path("assets").rglob("*") if p.is_file() and p.suffix in {".html", ".js", ".css"} and p.name != "part-i-figures.js" and "part-i-figures.js" in p.read_text(encoding="utf-8")]
    return len(expected) == 5 and references == expected and config_refs == ["- assets/part-i-figures.js"] and not global_refs

def git_changes(base):
    if not base or not re.fullmatch(r"[0-9a-f]{40}", base) or base == "0" * 40:
        raise ValueError("no usable comparison SHA")
    raw = subprocess.check_output(["git", "diff", "--name-status", "-z", "--no-renames", base, "HEAD"]).decode("utf-8")
    fields = raw.rstrip("\0").split("\0") if raw else []
    if len(fields) % 2:
        raise ValueError("unexpected name-status format")
    return list(zip(fields[::2], fields[1::2]))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", default="")
    parser.add_argument("--manual", choices=["targeted", "full"])
    parser.add_argument("--chapters", default="")
    args = parser.parse_args()
    changes = []
    if args.manual == "targeted":
        if not re.fullmatch(r"\d{1,2}(,\d{1,2})*", args.chapters):
            parser.error("chapters must be comma-separated numbers")
        chapters = {int(x) for x in args.chapters.split(",")}
        if not chapters or not all(1 <= x <= 56 for x in chapters):
            parser.error("chapter outside 1..56")
        scope, reason = "targeted", "explicit manual diagnostic"
    elif args.manual == "full":
        scope, chapters, reason = "full", set(), "explicit full validation"
    else:
        try:
            changes = git_changes(args.base)
            scope, chapters, reason = classify(changes, isolated_part_i())
        except (ValueError, OSError, UnicodeError, subprocess.CalledProcessError) as exc:
            scope, chapters, reason = "full", set(), f"comparison unavailable: {type(exc).__name__}"
    record = {"scope": scope, "chapters": sorted(chapters), "reason": reason, "changes": changes}
    print(json.dumps(record, ensure_ascii=False))
    dest = Path("browser-evidence")
    dest.mkdir(exist_ok=True)
    (dest / "validation-scope.json").write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8")
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as out:
        out.write(f"scope={scope}\nchapters={','.join(map(str, sorted(chapters)))}\n")

if __name__ == "__main__":
    main()
