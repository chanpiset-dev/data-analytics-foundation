from pathlib import Path
import re
import unittest

class SourceMathTests(unittest.TestCase):
    def test_all_numbered_chapters_linked_from_homepage(self):
        index = Path("index.qmd").read_text(encoding="utf-8")
        chapters = sorted(Path("book").glob("[0-9][0-9]-*.qmd"))
        self.assertEqual(len(chapters), 56)
        for chapter in chapters:
            with self.subTest(chapter=chapter.as_posix()):
                self.assertIn(f"({chapter.as_posix()})", index)

    def test_question_led_part_roadmap_covers_current_and_planned_parts(self):
        index = Path("index.qmd").read_text(encoding="utf-8")
        for part in range(1, 11):
            with self.subTest(part=part):
                self.assertIn(f"Part {['I','II','III','IV','V','VI','VII','VIII','IX','X'][part-1]}", index)
        self.assertEqual(index.count('class="roadmap-card"'), 12)
        self.assertIn("Part Xで得た結論や残った不確実性は、新しい問いを生みます", index)
        self.assertIn("Part XI — 生成AIとAI支援データ分析（予定）", index)
        self.assertIn("Part XII — 実践ケーススタディ（予定）", index)
        for first_chapter in [
            "01-analysis", "06-sets", "12-probability", "20-data-structure",
            "27-machine-learning", "37-part-6-37", "41-part-7-41",
            "45-part-8-45", "49-part-9-49", "53-part-10-53",
        ]:
            with self.subTest(first_chapter=first_chapter):
                self.assertIn(f'href="book/{first_chapter}.html"', index)

    def test_batch3_semantic_examples_and_high_priority_fixes_are_present(self):
        ch36 = Path("book/36-neural-networks.qmd").read_text(encoding="utf-8")
        self.assertIn("gradient-x-ticks", ch36)
        self.assertIn("gradient-y-ticks", ch36)
        self.assertIn("MathJax.typesetPromise", ch36)
        ch38 = Path("book/38-part-6-38.qmd").read_text(encoding="utf-8")
        self.assertIn("size=200_002", ch38)
        self.assertIn("assert len(d[:-1]) == 200_000", ch38)
        self.assertIn("隣接差分200,000組", ch38)
        ch42 = Path("book/42-part-7-42.qmd").read_text(encoding="utf-8")
        self.assertIn("費用最小の陽性判定は校正確率で決まる", ch42)
        self.assertIn(r"p>\frac{C_{FP}}{C_{FP}+C_{FN}}", ch42)
        self.assertNotIn("C_FP(1−p)<C_FN p を整理する", ch42)
        ch56 = Path("book/56-part-10-56.qmd").read_text(encoding="utf-8")
        for token in ["mae_test_reg", "mae_test_season", "coverage_test", "mean_width", "季節ナイーブ基準"]:
            with self.subTest(token=token):
                self.assertIn(token, ch56)

    def test_all_chapters_open_with_unique_question(self):
        chapters = sorted(Path("book").glob("[0-9][0-9]-*.qmd"))
        prompts = []
        for chapter in chapters:
            with self.subTest(chapter=chapter.name):
                lines = chapter.read_text(encoding="utf-8").splitlines()
                self.assertRegex(lines[0], r"^# ")
                self.assertEqual(lines[1], "")
                self.assertRegex(lines[2], r"^\*\*.+[？?]\*\*$")
                prompts.append(lines[2])
        self.assertEqual(len(prompts), 56)
        self.assertEqual(len(set(prompts)), 56)

    def test_chapter_delimiters_and_part_v_content(self):
        chapters = sorted(Path("book").glob("[0-9]*.qmd"))
        self.assertEqual(len(chapters), 56)
        for chapter in chapters:
            with self.subTest(chapter=chapter.name):
                text = chapter.read_text(encoding="utf-8")
                lines = text.splitlines()
                self.assertNotIn("$", [line.strip() for line in lines])
                self.assertEqual(sum(line.strip() == "$$" for line in lines) % 2, 0)
                if int(chapter.stem[:2]) >= 27:
                    self.assertEqual(len(re.findall(r'<figure class="concept-illustration"', text)), 1)
                    if int(chapter.stem[:2]) >= 37:
                        self.assertGreaterEqual(text.count("$$"), 2)
                    self.assertGreaterEqual(text.count(chr(96) * 3 + "{python}"), 2)
                    self.assertEqual(text.count('title="解答・解説：問題'), 5)
                    self.assertIn('title="解答・解説：確認問題"', text)
                    self.assertIn('title="解答・解説：発展問題"', text)
                    self.assertGreaterEqual(text.count('collapse="true"'), 7)
                    self.assertIsNone(re.search(r'(?m)^[^\n]+\n:::\s*\{\.callout', text))
