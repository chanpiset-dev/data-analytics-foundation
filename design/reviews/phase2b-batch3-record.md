# Phase 2B Batch 3 — Chapter 5 and scientific-visualization pass

## Scope

Resume from main `a7656feab420fd8d1e7185a770926b4b3c77dc76`, after verified Run #167 for the previous source checkpoint. This batch integrates the latest main review_006 addendum and review_009 from both main and `review/reader-feedback`. The main review_006 is authoritative because it is newer than the review-branch copy; review_009 is byte-identical on both refs.

## Changes

- Chapter 5 now states and proves, for a fixed finite set of `n >= 1` errors, `MSE = mean(error)^2 + variance(error)` using variance denominator `n`. The section distinguishes this identity from the classical model bias–variance decomposition, gives the relation to unbiased sample variance, and expands the existing `(0,0,9)` versus `(3,3,3)` example with ME, variance, MSE, RMSE, a table, and a two-panel chart. The stacked MSE figure explicitly uses squared units and does not suggest an additive RMSE decomposition.
- Chapter 5 asymmetric loss now gives the sign convention, piecewise cost function, quantity/cost units, both independent cost sliders, current substituted formula and `L(+/-2)` values, visual line styles, and fixed axes. This is a parameter sensitivity figure, so Play/Pause are omitted while Reset remains. The browser test checks slider endpoints, symmetry, samples, dynamic formula, displayed values, and reset.
- Chapter 5 absolute and squared loss plots now place `e = y - yhat`, both functions, domain, units, exact comparison values, and business interpretation near the chart. The weekly low-/high-demand product case compares ME, MAE, MSE, RMSE, MAPE, and WAPE, with table values and Python assertions aligned.
- Chapter 37 has a constructed four-panel decomposition example with centered seasonal terms, exact reconstruction assertions, and a clear distinction between a known synthetic decomposition and an estimated real decomposition.
- Removed the long, generic “basic/development/prerequisite/review route” boxes across the 56 chapters in line with the latest review_006. Retained the concise Chapter 5 two-sentence note, links to actual prerequisite chapters, and topic-specific Chapter 52/56 returns to Chapter 5. Formal statements and proofs are retained.
- Added `design/visualization-audit.md`, an inventory of 56 chapter sources and homepage figure elements. The inventory is heuristic and records sources, not semantic acceptance of every figure.

## Local evidence

- Executed all **205 Python code cells across all 56 chapters** in one isolated namespace per chapter, closing Matplotlib figures after every cell: 0 exceptions. This includes the new Chapter 5 code and assertions. Some Japanese glyphs are unavailable in the local scratch environment; the existing CI workflow explicitly installs `fonts-noto-cjk` before Quarto, so rendered figure typography must be assessed from CI/public output.
- Python unit tests: 4/4 passed.
- `node --check assets/concept-labs.js`: passed.
- `python -m py_compile tests/check_browser.py`: passed.
- `git diff --check`: passed.
- Local Quarto is not installed. No local Quarto render, HTML, Chromium, or Pages claim is made here.
- Generated local preview of the RMSE chart confirmed panel layout and numerical labels, but local Japanese glyph rendering was unavailable. CI and public screenshot inspection remain required.

## Pending evidence

Run the existing full workflow after the source commit. Record Quarto render, rendered-HTML gate, Chromium, GitHub Pages deployment, and public manual desktop/mobile checks separately. Inspect Chapter 5 formulas/plots and interactive controls, as well as the homepage and affected chapter links. Preserve previous Run #164–167 history. Do not infer academic completion from CI.

## Review status

Updated row-level matrix: `phase2b-acceptance-matrix.md`. Updated implementation crosswalk: `phase2b-review-crosswalk.md`. Review_009 has implementation statuses for the Chapter 5 representatives and explicit open status for the all-figure semantic audit. Review_008 full chapter-level suggestions remain partial. Track A remains open and unchanged: E3 63 question acceptances, 126 individual browser open/close checks, 9 independent Python executions/output comparisons, Part IV evidence reconciliation, Part V independent academic review, and prior mathematical/educational issues.
