# Phase 2 — Batch 3 record (Chapters 20–36)

## Scope and revisions

Batch 3 applies the reader-feedback rubric to data representation, statistical exploration, machine learning, and model interpretation. Revisions place concrete counterexamples and derivations near the concepts they explain.

- **Chapter 20 — Data structures and types:** illustrates how a one-to-many join duplicates an order-level amount, with a hand calculation showing an incorrect total of 260 versus the correct 160.
- **Chapter 21 — SQL and aggregation:** demonstrates why group means need their denominators when recombined, including a 2-versus-8 observation example.
- **Chapter 22 — Missingness:** expands the inverse-probability example with an explicit weighted estimator and its MAR, positivity, and stability limits.
- **Chapter 23 — Preprocessing:** explains how log transformation changes the estimand from a raw difference to a log ratio and reiterates train-only transformation fitting.
- **Chapter 24 — EDA:** adds a same-mean/different-spread example and reminds readers to separate exploratory selection from confirmation; local plot labels are Japanese.
- **Chapter 25 — Visualization:** links quantity and share to their distinct denominators and localizes the plotted labels.
- **Chapter 26 — Reproducible pipelines:** formalizes the prediction-time information set using data availability time, with a future-arrival leakage example.
- **Chapter 27 — ML problem setup:** proves the empirical risk is unbiased for a fixed predictor under IID sampling, then identifies why data-dependent model selection changes the argument.
- **Chapter 28 — Linear regression:** derives residual orthogonality to the design columns and clarifies that it is algebraic, not evidence that model assumptions hold.
- **Chapter 29 — Logistic regression:** explains complete separation and why the likelihood can have an infimum without a finite maximizing coefficient.
- **Chapter 30 — Regularization:** works through unit rescaling to show why coefficient penalties depend on feature scale.
- **Chapter 31 — Nearest neighbors:** derives the conditional variance reduction of a neighbor average and connects increasing k to a bias–variance tradeoff.
- **Chapter 32 — Decision trees:** gives a numerical weighted-Gini split calculation and distinguishes training impurity gain from generalization.
- **Chapter 33 — Ensembles:** derives the variance of an equal-correlation ensemble and the nonzero error-correlation floor.
- **Chapter 34 — Clustering:** explains alternating k-means updates, non-increasing objective values, initialization dependence, and empty-cluster exceptions.
- **Chapter 35 — PCA:** distinguishes covariance-based and standardized PCA and warns that unsupervised variance need not preserve predictive information.
- **Chapter 36 — Neural networks:** derives a one-neuron binary cross-entropy gradient by the chain rule and notes the numerical reason for stable logit loss.

## Validation evidence

- Chapters 20–36 Python cells were executed in a shared IPython namespace: **41 cells, zero execution errors**. Noto Sans CJK JP was available locally; the new Japanese plot labels rendered without missing-glyph warnings.
- `python -m unittest discover -s tests`: **4 tests passed**.
- `git diff --check`: passed.
- Local Quarto is unavailable. Quarto rendering, rendered HTML checks, Chromium, GitHub Actions, Pages deployment, and live-site inspection are not claimed here; record their actual results after the GitHub run.

## Audit status

Track A is unchanged. Keep open the 63 individual Chapter 11–19 question decisions, 126 answer open/close records, nine independent Python/output comparisons, Part IV audit-evidence reconciliation, Part V independent academic review, and earlier mathematical/teaching residuals. The present cell execution does not replace those independent checks.

Phase 2 remains in progress. Chapters 37–44 and 45–56 are the next implementation batches; later integrated refinement and final acceptance remain pending.
