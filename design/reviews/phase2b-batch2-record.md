# Phase 2B — Batch 2 implementation and verification record

Date: 2026-12-06
Repository: chanpiset-dev/data-analytics-foundation
Latest deployed code commit: aeca951ac943ed78b049b96027514f314032c795.

## Delivered

- Chapters 20–36 received 17 applied analysis cases with mathematical setup/derivation, examples, Python/SQL, visualization, interpretation, limitations, and exercises where applicable.
- Basic/advanced reading routes, prerequisite links, and revisit links were added to all 56 chapter guides. Chapter 5 is the representative route; formal proof content was retained.
- Shared CSS/MathJax settings and Chromium checks were extended for display math alignment, indentation, vertical spacing, responsive overflow, and local route links.

## Local/source checks

| Check | Result | Scope |
|---|---|---|
| Independent Python execution | 58/58, zero exceptions | Chapters 20–36 |
| Python unit tests | 4/4 passed | Existing source test suite |
| JavaScript syntax checks | Passed | Three project JavaScript files |
| Browser test py_compile | Passed | tests/check_browser.py |
| git diff --check | Passed | Before environment went offline |
| Local Quarto render | Not run | Quarto unavailable in environment |

## CI history and corrections

| Run | Result | Finding/correction |
|---:|---|---|
| #164 | Failed | Rendered HTML gate found NumPy scalar representation in Chapter 24 output; cast values to Python floats. |
| #165 | Failed | Browser math selector did not match Quarto MathJax DOM and absolute links were mishandled; corrected selector and link handling. |
| #166 | Failed | Hidden formulas have zero visible coordinates and some links remained unresolved; corrected visible-coordinate handling and route diagnostics. |
| #167 | Success | Build, Python, JavaScript, Quarto, rendered HTML, browser checks, artifact upload, and Pages deployment all succeeded. Gates were not disabled. |

Run #167 ID: 47677814197. Quarto rendered 58 entries. Chromium visited 114/114 pages: home plus 56 chapters at 1440px and 390px. The browser suite produced 112/112 chapter-and-viewport route records and 112/112 math-layout records.

## Browser measurements

- 626 visible display formulas and 324 formulas hidden in collapsed sections.
- Computed display indentation: 1.4992536–1.4998674em.
- Maximum combined display formula margin/padding: 0.55em.
- Page-level horizontal overflow gate passed at desktop and mobile widths.
- Chapter 5: 21 visible and 10 collapsed display formulas at each width; max vertical gap 0.55em desktop / 0.40em mobile; zero local scroll containers desktop and eight mobile.
- All 56 chapter routes exposed 2–10 local links; every checked link target resolved at both widths.

These results verify DOM layout and links, not mathematical meaning, proof validity, whether each short expression belongs inline, or pedagogical suitability.

## Chapter 5 screenshot and manual visual status

The pre-change public screenshot was captured in an earlier session. Run #167 artifact 16000242078 contains 05-metrics-1440-pass.png and 05-metrics-390-pass.png. The environment went offline before the artifact could be retrieved for visual comparison. Therefore the before/after appearance comparison and direct live-page visual inspection are not completed. Keep review_004-F as partial.

Public site: https://chanpiset-dev.github.io/data-analytics-foundation/
Chapter 5: https://chanpiset-dev.github.io/data-analytics-foundation/book/05-metrics.html

## Residual work

- Itemized review_001–008 status is maintained in phase2b-acceptance-matrix.md; cross-review status is in phase2b-review-crosswalk.md.
- Semantic inline/display LaTeX audit across 56 chapters and independent proof/derivation review remain incomplete. Chapter 5 RMSE decomposition and its numerical reconciliation remain open.
- Review_008 chapter recommendations, practical case integration, chart interpretation, exercises, and Chapter 56 integrated case are not fully accepted.
- Exercise-level open/close acceptance is not inferred from route-link checks.
- Preserve Track A: 63 acceptances (Chapters 11–19), 126 browser open/close checks, 9 independent Python/output reconciliations, Part IV evidence reconciliation, Part V independent academic review, and legacy math/pedagogy backlog remain open.
- No academic completion score is inferred from successful CI.