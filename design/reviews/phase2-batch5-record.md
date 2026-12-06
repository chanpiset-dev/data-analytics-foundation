# Phase 2 — Batch 5 record (Chapters 45–56)

## Scope and review basis

This batch refines the initial manuscripts in Parts VIII–X while preserving the 56-chapter structure. It follows the cross-cutting reader-feedback themes recorded in `review_001.md` and `review_002.md`: define the analysis target and assumptions, show the derivation, attach units and denominators to examples, explain what the result does and does not support, and keep runnable code and its plot beside the explanation. This is a content pass, not an independent academic acceptance review.

## Chapter changes

| Chapter | Substantive changes |
|---|---|
| 45 | States the potential-outcomes estimand and consistency relation; derives identification under random assignment; distinguishes assignment effects from effects among treatment recipients; adds a reproducible randomized-assignment simulation. |
| 46 | Derives the Neyman allocation ratio under a fixed sample size and equal per-unit costs; ties standard error, detectable effect, and power to sample planning; adds a power-versus-sample-size plot. |
| 47 | States exchangeability, consistency, and positivity for standardization; derives the g-formula; distinguishes confounders from mediators and collider risks; adds crude-versus-standardized comparison. |
| 48 | Derives difference-in-differences from potential outcomes and parallel trends; calls out no anticipation and composition assumptions; adds a four-cell numerical example and plot. |
| 49 | Separates prediction from action; gives state-contingent losses with explicit probabilities and computes expected loss for two actions. |
| 50 | Connects feasible constraints, vertices, and a linear objective; evaluates candidate allocations and plots the feasible region and optimum. |
| 51 | Proves the sample-mean variance and standard-error formula under independent sampling; adds a seeded Bernoulli simulation and uncertainty display. |
| 52 | Replaces the continuous-only quantile equality with the correct discrete subgradient condition; derives left and right derivatives; tests an integer-demand example and plots expected loss. |
| 53 | Separates observed paired loss differences from population claims and decision statements; adds a paired comparison with explicit sign convention and units. |
| 54 | Defines group false-positive rates with denominators, derives the pooled weighted identity, and shows uncertainty for unequal group sizes; distinguishes group metrics from a complete fairness judgment and adds a privacy-budget trade-off example. |
| 55 | Makes pipeline determinism and provenance explicit; proves composition of deterministic stages by induction; adds a staged transformation, checksum, and conservation check. |
| 56 | Connects temporal validation, forecast-to-action conversion, causal design, and monitoring; gives an observational non-identification counterexample with two causal models and the same observed distribution. |

All inserted code remains initially folded. The cells and plots are adjacent to their chapter examples. No browser-side Python runtime was added.

## Validation performed for this batch (local)

- Python cells: 24/24 from Chapters 45–56 executed in Python, without exceptions. This is source execution and output generation; it does not establish equivalence with a Quarto-rendered page.
- Existing unit tests: 4/4 passed using `python -m unittest discover -s tests`.
- Whitespace/source diff check: `git diff --check` passed after edits.
- Chapter source recovery: Chapters 45–56 were checked for real line breaks; Chapters 51, 52, 54, and 56 have no literal `\\n` corruption. Chapter 52's left-limit notation was normalized to `F(q^{*-})`.
- Quarto build, rendered-HTML checks, browser/mobile inspection, and Pages deployment are tracked separately and are not claimed by this local record.

## Open work

- Independently audit proofs, assumptions, notation, and examples across every chapter; this broad pass is not a statement-by-statement academic sign-off.
- Render and inspect every touched mathematical display and collapsible element in the published HTML after CI.
- Improve remaining generic limitations/prerequisite language, chapter-local dependencies, visualizations, exercises, and Japanese prose during Phase 3/4.
- Preserve Track A: Ch. 11–19's 63 individual acceptance decisions, 126 browser open/close checks, nine independent Python/output comparisons, Part IV evidence reconciliation, and prior audit gaps remain unresolved unless individually evidenced elsewhere.
