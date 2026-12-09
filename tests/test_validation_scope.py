import unittest
from validation_scope import classify

class ScopeTests(unittest.TestCase):
    def test_part_i_chapter_and_asset(self):
        self.assertEqual(classify([("M","book/03-hypothesis.qmd"),("M","assets/part-i-figures.js")], True)[:2], ("targeted",{1,2,3,4,5}))

    def test_future_part_is_not_hardcoded(self):
        self.assertEqual(classify([("M","book/12-probability.qmd"),("M","design/authoring/progress.md")], False)[:2], ("targeted",{12}))

    def test_global_unknown_or_structural_changes_are_full(self):
        for change in [("M","assets/style.css"),("M","assets/mermaid-sizing.html"),("M","assets/part-i-figures.js"),("M","_quarto.yml"),("M",".github/workflows/pages.yml"),("M","tests/check_browser.py"),("D","book/02-question.qmd"),("A","book/57-new.qmd"),("M","index.qmd")]:
            self.assertEqual(classify([change], False)[0], "full", change)

    def test_empty_diff_fails_closed(self):
        self.assertEqual(classify([], True)[0], "full")
        self.assertEqual(classify([("M","design/authoring/progress.md")], True)[0], "full")
