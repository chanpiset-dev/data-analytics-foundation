# Phase 2 — Batch 4 record (Chapters 37–44)

## Scope and revisions

- **Chapter 37 — Time-series components:** formalizes equal-spaced observations, seasonal phase indexing, the zero-sum seasonal constraint, and the fact that the constraint alone does not identify a unique decomposition. The weekly example remains explicitly too short to establish annual seasonality.
- **Chapter 38 — Stationarity and autocorrelation:** states the finite-variance definition and gives a causal AR(1) theorem for |φ|<1. A folded proof establishes L² convergence, variance, autocovariance, and the geometric ACF. The plot now shows the theoretical ACF at φ=0.72 rather than an unrelated series.
- **Chapter 39 — Smoothing and ARIMA:** expands exponential smoothing as a weighted sum including its initial value; proves the weights are nonnegative and sum to one; and replaces the unrelated line plot with an observed-versus-smoothed comparison with a checked first-two-period calculation.
- **Chapter 40 — Anomaly detection:** distinguishes Chebyshev's distribution-free upper bound from the much smaller Gaussian tail probability, and warns about repeated monitoring. The plot now uses the declared μ=100, σ=10 and marks the 135 observation at z=3.5.
- **Chapter 41 — Validation design:** adds the loss standard error under independent evaluation and explains group/time dependence, overlapping cross-validation folds, and why macro fold averages differ from pooled row-level MAE. The plot's five fold values and mean agree with the text.
- **Chapter 42 — Classification decisions:** states the calibrated-probability and fixed-cost assumptions behind the threshold rule; adds tie, capacity, and threshold-selection cautions. Replaces a generic rate plot with the two expected-cost curves and the derived 0.20 threshold.
- **Chapter 43 — Uncertainty:** separates confidence intervals for the mean from prediction intervals for a future value using their respective variances σ²/n and σ²(1+1/n). Adds a proof for the known-parameter normal interval and updates the comparison plot.
- **Chapter 44 — Monitoring and shift:** defines the covariate-shift density ratio, derives the risk identity by change of measure, and states support-overlap and conditional-invariance requirements. Replaces a generic trend line with a discrete P/Q distribution comparison whose weighted risk equals the Q risk.

## Validation evidence

- Chapters 37–44 Python cells were executed sequentially in one IPython namespace: **16 cells, 0 execution errors**. Assertions confirmed the Chapter 37 mean, AR(1) ACF values, smoothing updates, z score, fold MAE mean, cost threshold, interval widths, and density-ratio risk identity.
- `python -m unittest discover -s tests`: **4 tests passed**.
- `git diff --check`: passed.
- Local Quarto is unavailable. Rendered-HTML, Chromium, GitHub CI, Pages deployment, and live-site checks remain pending for this batch.

## Audit status

Track A remains unchanged and open: the 63 individual question decisions, 126 answer open/close records, nine independent Python/output checks, Part IV evidence reconciliation, Part V independent academic review, and earlier mathematics/education issues. No item is closed by this batch's checks.

Phase 2 remains in progress. Continue with Batch 5 (Chapters 45–56), then use Phase 3/4 for whole-book dependency, proof, education, visualization, exercise, and browser refinement.
