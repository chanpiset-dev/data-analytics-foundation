from pathlib import Path
import unittest

class SourceMathTests(unittest.TestCase):
    def test_chapter_delimiters(self):
        chapters = sorted(Path("book").glob("[0-9]*.qmd"))
        self.assertEqual(len(chapters), 19)
        for chapter in chapters:
            with self.subTest(chapter=chapter.name):
                lines = chapter.read_text(encoding="utf-8").splitlines()
                self.assertNotIn("$", [s.strip() for s in lines])
                self.assertEqual(sum(s.strip() == "$$" for s in lines) % 2, 0)
