# B01 local verification record

Date: 2026-12-08 (Asia/Phnom_Penh)
Scope: approved Part I manuscripts, Chapters 1–5.

## Completed

- Independently executed every Python fence in the approved manuscript bodies: **17/17**. Full stdout is in `python-execution.txt`.
- `python -m unittest discover -s tests`: **12/12 passed**.
- `quarto render --no-execute`: rendered all 58 numbered chapter sources and the supplement into `_book`.
- `python tests/check_rendered.py`: **57/57 chapter pages passed** the rendered HTML checks. The source set includes 56 numbered chapters plus the supplement; the checker reports numbered pages according to its own scope.
- `node --check assets/part-i-figures.js`: passed.
- `git diff --check`: passed.
- Legacy Chapter 5 was preserved at `relocation/chapter-05-legacy-pre-phase-b.qmd`; its Git blob ID matches the source blob from checkpoint `6c284ab54da1b0334bb532baaf824d1deb5a6d18` (`f32608f068cbf696a0e1bc1abca54a4da2458346`). Migration manifest records Part XII C01 as the destination and keeps the source until migration and verification are complete.

## Not completed locally

- Executing Quarto build: attempted, but the isolated environment rejected Jupyter/ZeroMQ kernel socket creation. This is an environment limitation, not a successful execution check. GitHub Actions must execute the code cells.
- Chromium desktop/mobile interaction, answer open/close, and viewport checks: no usable local Chromium binary was available. Awaiting the repository's Playwright CI checks and published-page inspection.
- GitHub Actions, Pages deploy, and live chapter inspection: not yet run/confirmed at the time of this record.
- Academic acceptance and user final approval: intentionally open for the next review step.

CI success alone is not considered academic acceptance.

## GitHub Actions Run #187 (initial publication attempt)

- Commit: `65eebdf12ea4c340064a8a24380928d56b9d8275`.
- Unit tests, JavaScript syntax, full executed Quarto render, and generated HTML checks passed.
- Chromium desktop/mobile browser step failed because `tests/check_browser.py` still asserted a legacy seven-answer format, a code/output cell specifically in every chapter's Problem 5, and a Chapter 5 optional-proof note. These expectations do not match the approved Part I manuscripts (8/9/9/9/10 exercise answers; Chapter 5 is now metrics-focused).
- The run did not reach Pages deployment. No first publication is claimed.
- Browser acceptance was updated to validate the actual Part I answer counts, each answer's open/close behavior, and all five Part I interactive figures. Run #188 is required for the revised check.

## GitHub Actions Run #188 (interactive-control verification)

- Commit `af9e323c047c44bb57c432471b3c0962b87fcd63` updated the Chromium acceptance test for Part I's approved answer counts and interactions.
- Unit tests, JavaScript syntax, full executed Quarto render, and rendered HTML checks passed.
- Chromium found an implementation defect: slider/Reset and Resample controls were created but not appended to their figures. The browser checks failed, so Pages deployment did not run.
- PR #4 fixed this in `assets/part-i-figures.js`; the fix was published in commit `3a3fd07ccda20582dadee103070f5ea7ee392de1`.

## GitHub Actions Run #189 (final verification and first publication)

- Run ID `48085605205`, commit `3a3fd07ccda20582dadee103070f5ea7ee392de1`.
- Unit tests, JavaScript checks, full executed Quarto render, rendered HTML checks, Chromium quality checks, and Pages deployment all passed.
- Chromium checked desktop (1440 px) and mobile (390 px) layouts, Part I figures and interactions, answer open/close behavior, math display, Mermaid diagrams, and links. Browser evidence artifact: `16178929318` (`browser-quality-evidence`).
- Direct live-site review on 2026-12-08 confirmed Chapters 1–5 loaded with expected headings and figure counts. No MathJax errors appeared. Chapter 5's RMSE slider changed the output and Reset restored the initial value. The manual browser viewport was 1363 px; mobile was verified in CI.
- Technical verification and first publication: complete. Academic acceptance and user final approval: intentionally open for the next review step.
