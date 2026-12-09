# Phase 2 — Batch 2 record (Chapters 12–19)

## Scope and changes

This batch extends the reader-feedback rubric from the first batch: define the sample space and denominators; distinguish probability mass from density; state the assumptions behind moment and sampling formulas; show intermediate calculations next to their interpretation; and connect conclusions to analysis limits and later chapters.

- **Chapter 12 — Probability:** adds a non-uniform die example showing why conditional probability uses probability mass rather than counts, and states the positive-denominator condition.
- **Chapter 13 — Distributions:** adds a mixed distribution with an atom at zero and a continuous component, deriving its CDF and identifying the jump and continuous increase.
- **Chapter 14 — Moments:** states the finite-second-moment vector setting and proves that a covariance matrix is positive semidefinite through the variance of an arbitrary linear combination; links this to PCA.
- **Chapter 15 — Descriptive statistics:** replaces ambiguous English plot labels with Japanese labels naming the maximum values shown.
- **Chapter 16 — Limit theorems:** gives and proves the exact variance identity for a dependent sample mean, explains when covariance terms vanish, and connects positive serial dependence to the time-series chapter.
- **Chapter 17 — Estimation:** derives the sample-size requirement for a target two-sided normal confidence-interval half-width, works a 95% numerical example, and states assumptions and what larger samples cannot repair.
- **Chapter 18 — Testing:** explains why choosing hypotheses or metrics after inspecting data is not repaired automatically by correcting only a declared finite test family.
- **Chapter 19 — Bayesian inference:** quantifies the dependence between future observations after integrating over a shared uncertain parameter in a Beta–Bernoulli example.

## Validation evidence

- Chapters 1–19 Python cells were executed sequentially in one IPython namespace: **105 cells, 0 execution errors**. Output includes numerical assertions for the new Simpson reversal and asymmetric-loss calculations (from Batch 1); the new Batch 2 material is prose and mathematical derivation, with no added Python cells.
- `python -m unittest discover -s tests`: **4 tests passed**.
- `git diff --check`: passed.
- Local Quarto is unavailable; no local render, rendered-HTML, browser, CI, deployment, or public-page outcome is claimed here. Those results are tracked separately against the GitHub workflow.

## Audit status

This batch does not change or close Track A. The 63 individual Chapter 11–19 question decisions, 126 answer open/close checks, nine independent Python/output comparisons, Part IV evidence reconciliation, Part V independent academic review, and prior mathematics/education items remain open unless separately evidenced in their original records. The 105-cell sequential check is not a substitute for the nine independent answer/output reconciliations.

Phase 2 remains in progress. Continue with Batch 3 (Chapters 20–36), then Chapters 37–56. Final chapter-level review and Phase 3/4 integration remain future work.
