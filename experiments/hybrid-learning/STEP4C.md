# Step 4C — v0.3 (2026-12-10)

User quality score v0.2: 3/10; approved four-mode UX remains. Chapter 5 only. Source reference: Phase B Step 8 `a8ef341732295a62ed8276950920fe722d66c7a2`, book/05-metrics.qmd.

- LaTeX authoring: pre-rendered MathJax 3.2.2 → native MathML, with TeX annotations; offline build artifact is pilot-build/index.html. No runtime CDN or font downloads. Modern MathML-capable browser required. Source ch05/index.html is the template, not the published file.
- Learn: same 9 slides and four quizzes; separate A/B forecast panels with shared axes and nested hollow-circle/square markers; paired signed-error chart; loss comparison starts at unchanged reference then permits meaningful input, explains 2x/4x only after action.
- Theory: ten sections, definitions, four propositions, proof steps, equality conditions, numeric examples, practical assumptions and links to Labs. Main/QMD untouched.
- Build once and test desktop/mobile in isolated pilot CI. Published file is exactly the verified generated artifact. Visual user acceptance and physical iPhone Safari not implied by CI. No expansion to Chapters 1–4.
