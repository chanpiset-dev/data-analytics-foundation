# Phase 2B — Batch 1 implementation and validation record

## Baseline and scope

- Started from latest main `06960785fb03334b19ab8dc4f37a794d5a8f5af4`, which follows the Run #162 code commit `d7c596897d4621be55b0e91e97f846c9f37d5a88`.
- Run #162 (`47653733469`) passed before this batch; it is baseline evidence only.
- Retrieved all eight reader-feedback records from `review/reader-feedback` head `b1dfab11c132f48d6627ec11f58ef370cafb0d2a`. See `phase2b-review-crosswalk.md`.
- This is a targeted first refinement batch, not an acceptance claim for all 56 chapters.

## Implemented changes

- **Chapters 37–56:** Replaced the same generic limitations paragraph with chapter-specific assumptions, operational failure modes, and interpretation boundaries. Replaced repeated generic next-chapter text with topic-specific concept transitions; Chapter 56 now closes with concrete deployment/re-evaluation responsibilities.
- **Chapter 38:** Corrected the weak-stationarity answer to distinguish constant mean from lag-dependent covariance.
- **Chapter 39:** Shows one-step-ahead forecasts before each observation separately from post-observation updated levels, with matching numerical checks and a time-aligned plot.
- **Chapter 42:** Defines score calibration and its distinction from (P(Y=1\mid X=x)); states the cost-threshold conditions and a fully specified example.
- **Chapter 43:** Gives a correctly ordered standardization proof and separate known-mean versus estimated-mean intervals; clarifies the Q5 data-generating assumptions.
- **Chapter 46:** States IID, group independence, positive sample sizes, and finite variance in the difference-in-means theorem.
- **Chapter 48:** Adds the no-anticipation and related assumptions required for the two-period identification statement and clarifies diagnostic limitations.
- **Chapter 49:** Adds finite action/loss conditions for existence and corrects the utility comparison to equal-mean prospects.
- **Chapter 52:** Corrects the one-unit marginal condition, states nonnegative finite-mean demand, aligns probabilities/costs/table/plot, and includes intermediate expected-cost calculations.
- **Chapter 54:** Defines FPR with the negative-case denominator, gives the correct pooled weighting identity, and distinguishes denominator-weighted examples in Q5.
- **Chapter 56:** Replaced its short demonstration with a reproducible, 48-week synthetic demand-planning case: data dictionary; no-stockout/data-timing assumptions; separate training, model-selection, calibration, and untouched test windows; seasonal-naive and regression comparison; residual-based empirical interval; held-out MAE; asymmetric inventory cost; Japanese labeled plots; and multi-stage solved exercises. The case explicitly avoids causal claims.

## Validation completed in this environment

- Source/unit tests: `python -m unittest discover -s tests` — **4/4 passed** after correcting a display-math delimiter found by the test.
- Python execution: **40/40 fenced Python cells** from Chapters 37–56 executed with no exceptions in chapter order. Chapter 56 independently printed validation MAE 5.16 (regression) versus 10.62 (seasonal naive), held-out MAE 4.12 units/week, empirical interval median width 15.6 units, and representative-week order 129 units; the Q5 hand-check printed expected losses [55, 17, 9] and selected 140.
- `git diff --check`: passed.
- Local Quarto executable: unavailable. Therefore no local Quarto render, HTML, or browser check is claimed.
- GitHub Actions, rendered HTML, Chromium, Pages deployment, and live-site inspection for this batch: pending until a content commit triggers the existing workflow.

## Remaining Phase 2B work

The review crosswalk identifies open feedback. This batch does not complete every chapter-specific expansion from review_008, an independent mathematical audit of all proofs, a full source/rendered-math and layout audit, complete exercise acceptance, or a manual public-site visual review. Track A items remain open unchanged: 63 individual question decisions, 126 question-specific open/close checks, nine independent Python/output comparisons, Part IV evidence reconciliation, Part V independent academic review, and the prior mathematical/educational backlog.


## CI, deployment, and live-site evidence (2026-12-06)

- Code commit: `ba11db87c31b3e8dc23adb435451081875240823`.
- GitHub Actions Run #163, ID `47663283294`: **success**. Build and deploy jobs completed successfully. Steps passed: Python unit tests, JavaScript checks, Quarto render, rendered-HTML inspection, Chromium/browser quality checks, Pages artifact upload, and deploy-pages.
- Run artifacts: browser-quality-evidence `15993967755`; github-pages `15994262708`.
- Public browser inspection: homepage roadmap/navigation and Chapter 56 rendered page were inspected. Chapter 56 equation and Japanese-labeled plots displayed; Python source began collapsed; the individual Q5 solution was opened and its execution result `[55.0, 17.0, 9.0] 140` matched the documented example. This is a targeted live-page inspection, not a manual visual/interaction audit of all 56 chapters or a complete mobile review.
- The build was performed by hosted CI; local Quarto was unavailable. The separate local checks remain 4/4 source tests, 40/40 Chapter 37–56 Python fences without exceptions, and clean `git diff --check`.
- The successful workflow deploys the code commit above. Subsequent documentation-only updates are excluded by `.github/workflows/pages.yml` via `paths-ignore: design/**`; no full-book CI rerun is expected for those docs-only commits.

## Review completion status and next batch

The crosswalk at `phase2b-review-crosswalk.md` is the source of truth for each of reviews 001–008. Review_008's specific P0 corrections and selected P1 improvements described above are implemented, but its broad per-chapter recommendations and acceptance conditions remain open unless separately evidenced in the crosswalk. The remaining all-book mathematical, educational, rendered-math/layout, visual, and exercise audits are not accepted as complete. Track A remains unchanged and open: 63 question decisions, 126 open/close checks, nine independent Python/output checks, Part IV evidence reconciliation, Part V independent academic review, and prior residuals.

This checkpoint records a first targeted refinement batch, not Phase 2B completion or a numeric textbook quality rating. Continue with a chapter-bounded pass, prioritizing open review items, and record each verification type separately.
