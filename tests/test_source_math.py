from pathlib import Path
import re
import subprocess
import unittest

APPROVED_MANUSCRIPT_SHA = "94f36278cdfcfc9c88bd32b81500200f52e69594"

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
        roadmap = index.split('<div class="whole-book-roadmap"', 1)[1].split("\n</div>", 1)[0]
        # Four-space indentation inside raw HTML becomes an indented code block
        # in Quarto/Pandoc, silently removing the links from the rendered DOM.
        self.assertFalse(any(line.startswith("    <a class=\"roadmap-card\"") for line in roadmap.splitlines()))
        self.assertFalse(any(line.startswith("    <div class=\"roadmap-card\"") for line in roadmap.splitlines()))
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

    def test_part_v_cases_have_chapter_specific_derivations_and_figures(self):
        expectations = {
            "27-machine-learning": ["最小値を選べば", "候補数を増やすほど", "Selection makes the reported minimum optimistic"],
            "28-linear-regression": [r"\beta_{YX}", "交絡", "Confounding shifts the observational slope"],
            "29-logistic-regression": [r"\frac{C_{FP}}{C_{FP}+C_{FN}}", "確率の順位付けと閾値判断", "cost ratio determines"],
            "30-regularization": ["完全に等しく", "Ridgeは", "A penalty changes coefficient allocation"],
            "31-nearest-neighbors": [r"\sigma^2/k", "局所的な曲がり", "Increasing k smooths noise"],
            "32-decision-trees": [r"\Delta G", "重み付き子不純度", "Compare child nodes by their sample sizes"],
            "33-ensemble-methods": [r"\rho+\frac{1-\rho}{m}", "共分散項", "Correlated errors limit averaging gains"],
            "34-clustering": [r"W_{k+1}\le W_k", "肘法", "Training fit improves monotonically"],
            "35-dimensionality-reduction": ["高分散の方向が予測に重要とは限らない", "小分散の $X_2$", "discards the predictive signal"],
        }
        for chapter, tokens in expectations.items():
            source = Path("book", f"{chapter}.qmd").read_text(encoding="utf-8")
            with self.subTest(chapter=chapter):
                for token in tokens:
                    self.assertIn(token, source)

    def test_dynamic_gradient_math_delimiters_are_constructed_for_mathjax(self):
        ch36 = Path("book/36-neural-networks.qmd").read_text(encoding="utf-8")
        self.assertIn("String.fromCharCode(92,40)", ch36)
        self.assertIn("MathJax.typesetPromise", ch36)
        self.assertNotRegex(ch36, r"\\[()]", "MathJax inline delimiters must not appear literally in source")

    def test_part_vii_extensions_are_chapter_specific_and_quantitative(self):
        expectations = {
            "41-part-7-41": ["需要の上昇期では無作為分割", "Temporal cutoff", "固定済みモデルの独立評価平均は不偏"],
            "42-part-7-42": [r"\operatorname{PPV}", "母集団比率", "Predictive value depends on population prevalence"],
            "43-part-7-43": ["交換可能", r"\left\lceil(n+1)(1-\alpha)\right\rceil", "Empirical coverage"],
            "44-part-7-44": [r"n_{eff}", "36/17", "effective sample size ="],
        }
        for chapter, tokens in expectations.items():
            source = Path("book", f"{chapter}.qmd").read_text(encoding="utf-8")
            with self.subTest(chapter=chapter):
                for token in tokens:
                    self.assertIn(token, source)

    def test_roadmap_links_resolve_absolute_and_relative_destinations(self):
        browser_test = Path("tests/check_browser.py").read_text(encoding="utf-8")
        self.assertIn("parsed_href = urlparse(href)", browser_test)
        self.assertIn("target_url = href", browser_test)
        self.assertIn("target = page.request.get(target_url)", browser_test)
        self.assertNotIn('page.request.get(f"{base}/{href}")', browser_test)

    def test_part_ix_uses_chapter_specific_decision_math_and_figures(self):
        expectations = {
            "49-part-9-49": [r"\frac{C_{FP}}{C_{FP}+C_{FN}}", "期待費用", "追加発注", "p=0.25"],
            "50-part-9-50": [r"u+2v\ge3", "双対価格", "利益9", "最適基底"],
            "51-part-9-51": [r"\hat p\approx N(0.30", "標準誤差", "正規近似密度", "比率⁻¹"],
            "52-part-9-52": [r"F(q^{*-})", "臨界分位点", "累積確率 F(q)", "期待損失"],
        }
        ch49 = Path("book/49-part-9-49.qmd").read_text(encoding="utf-8")
        self.assertIn(r"60p=12(1-p)", ch49)
        self.assertRegex(ch49, r'<path d="M55 160L355 30" fill="none" stroke="#287f9c"')
        self.assertRegex(ch49, r'<path d="M55 134L355 160" fill="none" stroke="#b45309"')
        self.assertIn("通常発注：60p", ch49)
        self.assertIn("緊急発注：12(1−p)", ch49)
        generic = "この章の式を実データに当てるとき、最初に固定すべき条件は何か。"
        for chapter, tokens in expectations.items():
            source = Path("book", f"{chapter}.qmd").read_text(encoding="utf-8")
            with self.subTest(chapter=chapter):
                for token in tokens:
                    self.assertIn(token, source)
                self.assertNotIn(generic, source)
        lp = Path("book/50-part-9-50.qmd").read_text(encoding="utf-8")
        self.assertNotIn('title="命題：有界で空でない多面体上の線形関数は最"', lp)

    def test_part_i_opens_naturally_and_other_chapters_keep_their_questions(self):
        chapters = sorted(Path("book").glob("[0-9][0-9]-*.qmd"))
        self.assertEqual(len(chapters), 56)
        prompts = []
        for chapter in chapters:
            lines = chapter.read_text(encoding="utf-8").splitlines()
            number = int(chapter.stem[:2])
            self.assertRegex(lines[0], r"^# ")
            self.assertEqual(lines[1], "")
            if number <= 5:
                self.assertFalse(re.match(r"^\*\*.+[？?]\*\*$", lines[2]), chapter.name)
                self.assertTrue(lines[2].strip() and not lines[2].startswith("#"), chapter.name)
                self.assertTrue(any(line.startswith("## ") for line in lines[3:]), chapter.name)
            else:
                self.assertRegex(lines[2], r"^\*\*.+[？?]\*\*$", chapter.name)
                prompts.append(lines[2])
        self.assertEqual(len(prompts), 51)
        self.assertEqual(len(set(prompts)), 51)

    def test_part_i_figure_labels_captions_and_references_are_consistent(self):
        expected = {1: 3, 2: 5, 3: 5, 4: 6, 5: 7}
        for chapter, count in expected.items():
            source = Path(f"book/{chapter:02d}-{'analysis' if chapter == 1 else 'question' if chapter == 2 else 'hypothesis' if chapter == 3 else 'population' if chapter == 4 else 'metrics'}.qmd").read_text(encoding="utf-8")
            labels = re.findall(r"^::: \{#(fig-[^}]+)\}$", source, re.M)
            wrappers = re.findall(r"^::: \{#(fig-[^}]+)\}\s*\n(.*?)^:::\s*$", source, re.M | re.S)
            captions = []
            for label, body in wrappers:
                lines = [line.strip() for line in body.splitlines() if line.strip()]
                self.assertTrue(lines, (source, label, "empty figure wrapper"))
                captions.append((label, lines[-1]))
            refs = set(re.findall(r"@(fig-[A-Za-z0-9-]+)", source))
            self.assertEqual(len(labels), count)
            self.assertEqual(len(labels), len(set(labels)))
            self.assertEqual(len(captions), count)
            self.assertEqual(len({caption.strip() for _, caption in captions}), count)
            self.assertEqual(set(labels), refs)
            for label in labels:
                self.assertIn(f'data-part-figure data-figure="{chapter}.', source)
        ch1 = Path("book/01-analysis.qmd").read_text(encoding="utf-8")
        self.assertIn('<span id="fig-ch1-1-3"></span>', ch1, "legacy figure anchor should resolve to the replacement table")
        self.assertNotIn('data-figure="1.3"', ch1, "the removed chart should not be rendered")

    def test_part_i_multiline_math_aligns_at_first_equality(self):
        for source in sorted(Path("book").glob("0[1-5]-*.qmd")):
            text = source.read_text(encoding="utf-8")
            blocks = re.findall(r"\\begin\{(aligned|align\*?)\}(.*?)\\end\{\1\}", text, re.S)
            for environment, body in blocks:
                for line in body.splitlines():
                    line = line.strip()
                    if not line or "=" not in line:
                        continue
                    first_eq = line.index("=")
                    first_amp = line.find("&")
                    self.assertGreaterEqual(first_amp, 0, (source, environment, line))
                    self.assertLess(first_amp, first_eq, (source, environment, line))
        ch2 = Path("book/02-question.qmd").read_text(encoding="utf-8")
        self.assertIn("p_A&=p_B=3/4=0.75", ch2)
        ch3 = Path("book/03-hypothesis.qmd").read_text(encoding="utf-8")
        self.assertIn(r"&=\frac{n\sigma_D^2}{n^2}\\" + "\n" + r"&=\frac{\sigma_D^2}{n}.", ch3)

    def test_answer_callout_titles_include_legacy_and_numbered_forms(self):
        for source in sorted(Path("book").glob("[0-9][0-9]-*.qmd")):
            chapter = int(source.stem[:2])
            titles = re.findall(r'(?m)^:{3,}\s*\{[^\n]*title="(解答・解説[^"]*)"[^\n]*\}', source.read_text(encoding="utf-8"))
            expected = {1: 8, 2: 9, 3: 9, 4: 9, 5: 10}.get(chapter, 7)
            self.assertEqual(len(titles), expected, (source, titles))
            numbered = titles if chapter <= 5 else titles[2:]
            self.assertEqual(len(numbered), expected if chapter <= 5 else 5)
            for i, title in enumerate(numbered, 1):
                self.assertIn(f"問題{i}", title, (source, title))

    def test_part_i_chapter_five_starts_with_metric_definition_before_forecast_example(self):
        chapter = Path("book/05-metrics.qmd").read_text(encoding="utf-8")
        self.assertEqual(next(line for line in chapter.splitlines() if line.startswith("## ")), "## 評価指標とは何か")
        self.assertLess(chapter.index("評価指標とは、評価対象"), chapter.index("需要予測は誤差"))
        self.assertNotIn("評価指標の役割", chapter)
        self.assertNotIn("## 5.1", chapter)

    def test_part_i_qmd_tracks_approved_article_headings_proofs_and_excludes_work_notes(self):
        names = {1: "analysis", 2: "question", 3: "hypothesis", 4: "population", 5: "metrics"}
        for number, name in names.items():
            manuscript_path = f"design/authoring/part-01/chapter-{number:02d}.md"
            result = subprocess.run(
                ["git", "show", f"{APPROVED_MANUSCRIPT_SHA}:{manuscript_path}"],
                check=False,
                capture_output=True,
                text=True,
                encoding="utf-8",
            )
            self.assertEqual(result.returncode, 0, f"approved manuscript unavailable at {APPROVED_MANUSCRIPT_SHA}:{manuscript_path}: {result.stderr}")
            manuscript = result.stdout
            article = manuscript.split("## 掲載原稿", 1)[1].split("\n## ", 1)[0]
            qmd = Path(f"book/{number:02d}-{name}.qmd").read_text(encoding="utf-8")
            approved_headings = re.findall(r"^#{2,4} (.+)$", article, re.M)
            qmd_headings = re.findall(r"^#{2,4} (.+)$", qmd, re.M)
            normalize = lambda heading: re.sub(r"^\d+(?:\.\d+)*\s+", "", heading)
            self.assertEqual([normalize(h) for h in approved_headings], qmd_headings, (number, "article heading sequence changed"))
            md_cells = re.findall(r"(?ms)^~~~python\n(.*?)^~~~[ \t]*$", article)
            qmd_cells = re.findall(r"(?ms)^```\{python\}\n(.*?)^```[ \t]*$", qmd)
            strip_meta = lambda body: "\n".join(line for line in body.splitlines() if not line.startswith("#|")).strip()
            self.assertEqual([strip_meta(cell) for cell in md_cells], [strip_meta(cell) for cell in qmd_cells], (number, "approved Python cell changed"))
            self.assertEqual(len(re.findall(r"\*\*証明", article)), len(re.findall(r'collapse="true" title="証明：', qmd)), (number, "proof missing or duplicated"))
            self.assertNotRegex(qmd, r"(?m)^:::\*", "a callout closing fence must be alone; otherwise the following exercise can nest inside it")
            for excluded in ["執筆設計", "Work実装仕様", "実装仕様", "移設管理", "レビュー記録"]:
                self.assertNotIn(excluded, qmd, (number, "authoring-only material entered the textbook", excluded))

    def test_step7_acceptance_ledger_tracks_all_44_review_items(self):
        ledger = Path("design/authoring/part-01/evidence/step7-acceptance-matrix.md").read_text(encoding="utf-8")
        identifiers = re.findall(r"^\| (U\d{2}|I\d{2}) \|", ledger, re.M)
        self.assertEqual(len(identifiers), 44)
        self.assertEqual(set(identifiers), {f"U{i:02d}" for i in range(1, 33)} | {f"I{i:02d}" for i in range(1, 13)})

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
