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


## Run #173 / 公開画面受入追記（2026-12-07）

Source checkpoint: `28a31a141b15ac5e07f986f74f2cccdc3e0a99f4`; Run #173, ID `47741080880`, buildとdeploy両job成功。Python unit tests 4/4、JavaScript syntax checks、Quarto render、rendered-HTML checks、Chromium browser checks、Pages deploymentを個別stepで確認。Browser evidence artifact: `16027011194`。114/114訪問（ホーム＋全56章のPC/モバイル）がpass。Chapter 5で27件の表示数式、10件の折り畳み数式、1.4993〜1.4999emのcomputed indent、余白最大0.55em（PC）/0.40em（mobile）、ページ全体overflowなし。182件の章内リンク、初読注記、各回答折り畳み、操作図の係数端点・対称条件・表示値・Resetを検査した。モバイル13件の局所数式スクロールは長式を読むための局所overflowで、ページ全体の横溢れとは別である。

公開PCの手動確認では、第5章5.4の数式・軸・単位・凡例を読み、`c_u`と`c_o`を個別に最大へ動かして数値を照合し、Resetで初期値に戻ることを確認。トップページでは全56章とPart I–Xのナビゲーション、目的別学習順を確認した。手動モバイル目視と修正前後スクリーンショットの同幅比較は未完了。

失敗記録を保持：#168 Unicode転送、#169–#172のbrowser assertion失敗（#172のtracebackでPart II・III文字列条件と特定）。#173は受入済み文言にbrowser assertionを合わせ、品質ゲートや教材内容を緩和せず成功した。

残る学術・教育受入：全章の定理・証明・仮定・境界条件、図の意味とコード/本文の一致、数値記法の意味的監査、演習解答、Chapters 20–56の内容深化とreview_008の全章受入条件。Track Aの63問、126件開閉、9件Python独立照合、Part IV証拠照合、Part V独立レビューは未完了のまま維持する。
