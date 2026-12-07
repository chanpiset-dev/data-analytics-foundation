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
