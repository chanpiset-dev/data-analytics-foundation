# Phase 2 — Batch 1 Reader Feedback Response

## Scope and source records

- Source branch: `review/reader-feedback`
- Source branch head inspected: `28c2239b7624046039222f98425ae9c87fda40b3`
- `review_001.md` source blob: `e46dd6badd0c990d50ea19df29e31e2d776a3782`
- `review_002.md` source blob: `a4dc68b4d283b60e2a4ecb7f4a683fdb3cb04c17`
- Both source review files are copied into this main-branch directory without editing their wording.
- Base main checkpoint inspected: `388b3261c2bd299a6e4b0d55593620d3260dd02b`

## Review 001 — Chapter 5

**Findings:** The asymmetric-loss quantile result appeared before its decision context; symbols, units, mean-versus-decision distinction, proof, and practical interpretation were too compressed.

**Implemented in `book/05-metrics.qmd`:**

- Introduced a demand-planning decision with shortage and surplus costs, stating units for demand, plan quantity, and per-unit cost.
- Added a fully specified discrete demand distribution and a table of expected shortage, surplus, and total loss for four candidate quantities.
- Calculated the mean (102 units) separately from the loss-minimizing decision (120 units), and connected that result to the 5/6 quantile level.
- Added a reproducible Python plot of the probability mass and expected loss, with assertions for the expected values and optimum.
- Stated distribution-function conventions for atoms and the discrete quantile condition.
- Added a convexity and one-sided derivative proof with the integrability and positive-cost assumptions; added a normal-model example and model limitations.

## Review 002 — Chapter 4

**Findings:** Group rates, denominators, population weights, and comparisons were unnamed or separated, making the aggregation reversal difficult to follow.

**Implemented in `book/04-population.qmd`:**

- Rebuilt the example around named returning-customer and new-customer groups.
- Put visit and purchase counts, denominators, within-group rates, and group proportions together.
- Calculated both period-wide rates and a fixed-composition standardized rate from the same data.
- Derived the within-rate/composition decomposition with consistent time-first subscripts and verified it numerically in Python.
- Placed the rate and composition plots directly beside the example, with labeled axes and a common 0–1 scale.
- Explicitly stated that the descriptive decomposition depends on its reference period and does not identify a causal effect.

## Cross-book improvements to apply in subsequent batches

For each mathematical or empirical claim, identify the object, unit, denominator, population, and weights before calculation; introduce notation where it is used; show the intermediate calculation; place matching data, figure, code, and interpretation together; state assumptions and a counterexample or limitation where relevant; and ensure the exercise is solvable without searching unrelated sections. Apply this rubric contextually rather than forcing every section into one template.

## Batch 1 validation status

Source-level Python cells in Chapters 1–11 were executed sequentially in a shared notebook-style namespace: 59 cells, 0 exceptions. The repository unittest suite passed (4 tests); `git diff --check` passed. Local Quarto was unavailable. Quarto build, rendered HTML, browser, CI, Pages deployment, and public-site checks remain **pending** until the content commit runs. This record does not mark those checks complete.

## Preserved audit status

No Track A evidence or status was changed. The Chapter 11–19 63-question acceptance review, 126 browser open/close checks, 9 independent Python/output comparisons, Part IV audit-evidence matching, and existing mathematical/educational residual issues remain open unless separately verified and recorded. Part V independent academic review remains open.
