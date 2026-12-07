# Phase 2B — Reader feedback crosswalk (reviews 001–009)

## Source and status

The review source branch now points to `4808a206fdd7fe4b8178588dd49104340a8e3125`; main baseline before this batch was `a7656feab420fd8d1e7185a770926b4b3c77dc76`. Reviews 001–009 were compared across both refs. Main `review_006.md` blob `bc0e1df3caa4116b6bfc3bcb7eacfb4931d07db0` is newer than the branch copy (`47588e950079e1809d31b324e7454a80a1d60c03`) and remains authoritative; review_009 is identical on both (`27214b9a8690dae84a9f125d8fb124bf140895e1`). Do not replace main review_006 with the older branch version. This crosswalk separates source changes from outstanding academic and visual acceptance.

| Review | Main finding | Prior main response | Phase 2B response and current status | Still open |
|---|---|---|---|---|
| 001 | Chapter 5 introduces asymmetric loss and quantiles before the decision context and compresses notation, derivation, and interpretation. | `phase2-response-batch1.md` records the demand-cost motivation, discrete distribution, expected-loss table, code/plot, proof, and normal example. | The discrete demand/cost example, expected-loss table/plot, proof, and accepted compact two-sentence skip note remain in Chapter 5. Run #173 passed Quarto/HTML/browser and Pages; the public PC view confirmed the note, links, and §5.4 loss lab. Proof/teaching flow still need independent academic review. | Independent academic acceptance of the proof and teaching flow remains open; Run #173 and live PC inspection already confirmed the current note/links. |
| 002 | Chapter 4's group rates and weights are hard to interpret when the table is separated from the explanation. | The response record documents named customer groups, counts/denominators, within-group rates, weights, standardized rate, derivation, and nearby plots. | The requested content remains in Chapter 4. This batch did not reopen its detailed table/figure; Run #173 passed the current full-site render/browser suite. Focused human acceptance of Chapter 4's grouping remains open. | Verify the live paragraph/table/figure grouping at desktop and mobile widths and complete any remaining wording refinements. |
| 003 | Explain why RMSE reflects both average error and dispersion, with derivation and a comparison figure. | Review record 003 and existing Chapter 5 comparison. | **Implemented and rendered:** finite-set identity, derivation, numeric table, stacked decomposition chart, and sample-variance distinction. All 205 Python cells ran in chapter-isolated namespaces; Run #173 passed Quarto, HTML and Chromium. Independent mathematical acceptance remains open. | Independent academic acceptance of the proof and decomposition interpretation remains open; Run #173 and live PC Chapter 5 review confirmed rendered content. Manual mobile visual review is still open. |
| 004 | Repeated metric definitions and display math create avoidable duplication, whitespace, and indentation problems; asks for a contextual all-book pass. | The book's LaTeX and rendered-output checks remain enabled. | Replaced the identical generic limits boilerplate in Chapters 37–56 with chapter-specific assumptions/failure modes and replaced generic chapter-transition text with actual concept links. **Targeted only.** | Audit all 56 chapters, appendices, exercises, tables, and rendered HTML for local definitions, repeated formulas, math layout, nesting, and mobile overflow. |
| 005 | Improve applied motivation and connect mathematical examples to real analytical decisions across Chapters 1–19 and the rest of the book. | Batch 1 improved Chapters 4–5; later Phase 2 batch records cover selected additions to Chapters 20–56. | This batch strengthens domain limitations and concept transitions for Chapters 37–56 and turns Chapter 56 into an end-to-end demand-planning case. **Partial cross-book response.** | Apply the chapter-by-chapter recommendations throughout Chapters 1–56; add further authentic analysis cases and verify interpretation, plot, and report together. |
| 006 | A concise first-read skip note, relevant prerequisites, and return paths while retaining proof. | Latest main addendum requires short, natural notes; long formal “basic/advanced route” boxes and red warning styling are not the goal. | **Implemented and browser-checked for the representative case:** Chapter 5 has the accepted two-sentence note and prerequisite links; Chapter 52 and 56 return to Chapter 5. Generic route boxes were removed across the book. Run #173 checked 114 PC/mobile page visits; the live Chapter 5 PC page confirmed the note. The all-chapter educational judgment remains open. | Run #173 link/layout checks and the live Chapter 5 PC note review are complete. Full chapter-by-chapter judgment of where notes are needed and DCT prerequisite teaching remains open. |
| 007 | Standardize inline math, numeric notation, symbol meaning, units, and display-math use without blindly converting IDs/code. | Existing source-math tests guard delimiter compatibility. | `design/math-typesetting.md` records the shared notation policy and local LaTeX improvements were applied to changed sections. **No all-book semantic notation audit is claimed.** | Establish/apply the notation policy to all chapters, exercises, figures, and generated HTML; inspect actual MathJax output. |
| 008 | Full review of Chapters 1–56; P0 mathematical corrections and P1 content/teaching expansion, especially 37–56; Chapter 56 must be an integrated case. | Reviews 1–7 and Phase 2 batch records address only subsets. | **P0 source corrections implemented** in Chapters 38, 43, 46, 48, 49, 52, 54, and 56. **P1 changes implemented** in Chapters 39, 42, 49, 52, and 56. All Chapters 37–56 now have specific limit conditions and topic-linked transitions. Chapter 56 now includes data contract, temporal split, baseline/model selection, residual calibration, held-out testing, inventory loss, chart, and worked exercises. | Chapter-by-chapter suggestions for the rest of Chapters 1–56 remain open. Full proof audit, independent data/code reconciliation, live visual inspection, and the acceptance matrix in review_008 are not completed by this batch or by CI alone. |
| 009 | Scientific visuals across static Python plots, diagrams, SVG, interactive controls and simulations. | Review branch and main contain identical review_009 at blob `27214b9a8690dae84a9f125d8fb124bf140895e1`. | **Implemented, CI-checked and representative-public-viewed:** source inventory; revised Chapter 5 asymmetric-loss and absolute/squared-loss figures; weekly demand metrics comparison; RMSE decomposition visualization; dynamic slider formula and numerical browser assertions. All 205 chapter Python cells ran in isolated chapter namespaces. Run #173 passed Quarto/HTML/114 browser visits/Pages. The live PC view confirmed §5.4 controls and values. | Run #173 render/HTML/browser/Pages passed, and the public PC view confirmed the Chapter 5 operation figure. A source inventory is not semantic acceptance; mobile manual review and the remaining figures across 56 chapters still need staged visual review. |

## Review 008 P0 corrections applied

- **Chapter 38:** Q1 now states weak stationarity's mean is constant over time and covariance depends on lag, rather than suggesting both are constant.
- **Chapter 43:** Reordered the transformation proof (standardize, multiply by a positive scale, then add the center); separated known-`\mu` prediction from intervals centered at an estimated sample mean; Q5 explicitly asks for the known-`\mu` setting.
- **Chapter 46:** The variance theorem now states sample sizes are positive, observations are IID within each group, groups are independent, and variances are finite; the text notes the covariance term under dependence.
- **Chapter 48:** The identification conditions now include no anticipation, consistency, no interference, untreated comparison, and stable composition for repeated cross-sections; the proof distinguishes diagnostics from proof of parallel trends.
- **Chapter 49:** The existence statement now requires a finite nonempty action set and finite conditional expected absolute losses, and permits ties. Its utility example compares certainty 50 with a 50/50 lottery over 0 and 100.
- **Chapter 52:** Replaced the reversed continuous one-unit marginal statement with the discrete expected-loss increment (R(q+1)-R(q)=(C_u+C_o)F(q)-C_u). The worked demand probabilities, costs, expectation table, and plotted optimum now agree.
- **Chapter 54:** Corrected FPR terminology and pooled weighting by the share of negative cases; Q5 distinguishes 0.065 under 90/10 negative-case weights from 0.075 for group counts 100/20.
- **Chapter 56:** The causal counterexample specifies independent Bernoulli(1/2) random assignment and displays the identical observed joint distribution with ATEs 1 and 0.

## Evidence boundaries

The source-level unittest suite and the edited Chapters 37–56 Python cells are recorded in the batch record. The Run #162 result predates these edits and is not evidence for them. New GitHub Actions render, rendered-HTML, browser, and Pages results must be recorded after the content commit. Track A remains open as detailed in the recovery prompt.

## Historical Batch 2 status — Chapters 20–36, route boxes, and global math layout

Main code changes culminated in aeca951ac943ed78b049b96027514f314032c795, Run #167. The detailed row-by-row states are in phase2b-acceptance-matrix.md.

- Chapters 20–36 gained 17 applied analysis cases with mathematical setup and derivations, Python/SQL computations, visualizations, interpretation, limitations, and exercises where applicable. Fifty-eight Python code cells executed independently with zero exceptions.
- Chapter 5 received the accepted concise two-sentence reading note with prerequisite links; Chapters 52 and 56 retain topic-specific return links. Long generic basic/advanced route boxes were removed across all 56 chapters; proofs remain.
- Shared CSS and MathJax display configuration were adjusted for local 1.5em indentation and reduced vertical spacing. Run #167 measured all 56 chapters at PC/mobile widths: indentation 1.4992536–1.4998674em, max vertical margin/padding 0.55em; page-level overflow gate passed.
- Runs #164–166 failed on rendered NumPy output and browser-gate defects. The identified issues were corrected without disabling gates; Run #167 passed.
- Run #167: 58 Quarto entries rendered; HTML checks passed; Chromium visited 114/114 pages; 112 chapter/view routes and 112 math-layout records passed; Pages deployment succeeded. Artifact 16000242078 contains Chapter 5 desktop/mobile screenshots.
- Limitation: we could not retrieve and visually compare the post-change screenshot artifact after the execution environment went offline. The before/after visual check remains partial. Automated checks do not certify mathematical meaning.
- Track A and previous evidence remain open as detailed in the recovery prompt and acceptance matrix.

## Batch 3 source update — Chapter 5 and review_009 visualization requirements

- `review_009.md` was read from both main and `review/reader-feedback`; byte-identical content was confirmed. Its scope includes static Python plots, SVG/concept diagrams, interactive figures, simulations, and mathematical-function/distribution plots—not only simulations.
- `design/visualization-audit.md` inventories 56 chapters and the homepage: 103 Python figure cells, 78 inline SVGs, 10 Mermaid diagrams, 11 interactive instances, plus 202 detailed source figure entries. It is an inventory/triage artifact, not proof of semantic acceptance.
- Chapter 5 now includes RMSE² decomposition and proof for a fixed finite evaluation set; it distinguishes denominator-$n$ empirical variance from sample variance and from the classical model bias–variance decomposition. Example A/B values and decomposition plot are connected in the same subsection.
- Chapter 5 asymmetric loss now states sign, formula, units, both cost coefficients and their effect; the two controls and displayed values are checked by browser assertions. It has Reset but no Play/Pause because it is parameter sensitivity, not temporal evolution. Chapter 5 absolute/squared loss plots state formulas, domain, units, exact reference values and the implication for demand errors.
- Existing generic beginner/advanced route boxes were removed rather than expanded. The accepted concise Chapter 5 skip note and topic-specific links remain; Chapter 52 and 56 retain return paths. Formal proofs remain.
- Current local validation is in `phase2b-acceptance-matrix.md` and `phase2b-batch3-record.md`. CI render, HTML, Chromium, deployment, and post-deployment public inspection for these source changes are pending and must be recorded separately. Track A remains open.


## Run #173 and live-page acceptance update — 2026-12-07

Main head at verification: `28a31a141b15ac5e07f986f74f2cccdc3e0a99f4`; review branch head: `4808a206fdd7fe4b8178588dd49104340a8e3125`. Reviews 001–009 were fetched from both refs. Main review_006 remains newer than the branch copy (`bc0e1df3caa4116b6bfc3bcb7eacfb4931d07db0` vs `47588e950079e1809d31b324e7454a80a1d60c03`); review_009 is identical on both.

Run #173 / `47741080880` for source commit `28a31a141b15ac5e07f986f74f2cccdc3e0a99f4` completed successfully. Unit tests 4/4, JS checks, Quarto render, HTML checks, Chromium and Pages deployment passed. Browser evidence artifact: `16027011194`; all 114 PC/mobile visits passed. Chapter 5 computed math indent was 1.4993–1.4999em, spacing within 0.55em desktop / 0.40em mobile; page overflow checks passed. The public Chapter 5 PC view was manually inspected: displayed formula and axes/units/legend are visible; both loss parameters were moved to maximum and the symmetric values checked; Reset restored documented defaults. The homepage showed Parts I–X navigation and 56 chapter links. Manual mobile visual inspection is not claimed.

Earlier failed Runs #168–#172 remain in Actions history. #173 fixed a brittle browser assertion: accepted wording uses “Part II・III,” rather than repeating “Part III.” No quality gate was disabled or weakened.

Academic and pedagogical acceptance remains incomplete: full-56 proof and figure semantics reviews; semantic math-notation audit; review_008 chapter-level conditions; Chapter 4 focused visual acceptance; a valid Chapter 5 pre-CSS screenshot baseline; manual mobile visual inspection. Run #167 and #173 screenshots at 1440px and 390px were visually compared at matching widths, but #167 already includes the 1.5em math-indent change, so that pair cannot establish before/after acceptance for the CSS change. Track A remains open. CI verifies configured execution/render/browser conditions, not overall 9–10/10 academic quality.

## Phase 2C Batch 1 — 最新review_010・011統合と進捗

`review/reader-feedback`のhead `2f68bfc9a461ac984a5c39a8c0a0218a53ab0ccb`からreview_010・011を取得した。review_001〜009の内容・既存履歴は保持し、main側でより新しいreview_006を優先した。review_010の質問型PartロードマップはPhase 3へ未対応として残す。XI・XIIは現在の正式な章登録ではなく設計案として記録。

review_011では、P0-01（第36章）、P1-02〜06の対象原稿に実変更を行った。P1-07の全定型図・演習整理は一部にとどまる。P1-08の第5章MathJax動的再描画と検査、P1-11の全56章問い導入はソース実装済みだがCI/公開検証待ち。P1-09/10の全章意味監査は未完了。個別状態と根拠は[受入管理表のPhase 2C行](phase2b-acceptance-matrix.md#phase-2c--review_010review_011の継続管理batch-1)および[章別マトリクス](phase2c-chapter-coverage.md)を参照。

ローカルで37 Python cells/17 chaptersを実行し、5/5 unit tests、JS/Python構文、全56章の図SVGソース構造、git diff checkが通った。ローカルQuartoは利用できないため、現時点でHTML/Chromium、GitHub Actions、Pages、公開画面の検証はしていない。CI成功を数学・教育受入の代替としない。


## Phase 2C Run #174 — 受入証拠のクロスウォーク（2026-12-07）

| 対象 | 教材/記録 | 自動証拠 | 公開目視 | 状態境界 |
|---|---|---|---|---|
| Run #174 | 教材SHA `d0e3a12dc50ca3e239f1e9ef7134098d75f0d792` | Run ID `47752511270`: build・deploy success | なし（CIと別） | CIの成功は学術的完成を意味しない |
| Python・unit tests | 第36、39〜56章の対象セル／source tests | 37/37 Pythonセル、unit tests 5/5、構文検査pass | 不要 | 第20〜35章の全セル独立実行はしていない |
| Quarto/HTML | 56章の教材ページ | render、`check_rendered.py` pass | Ch5/36/56で描画の目視 | 構造検査の対象範囲に限定 |
| Chromium | 全章とホーム | 57ルート（ホーム＋56章）×PC/390px=114 pass。Browser artifact `16030714482` | 手動全ページ目視ではない | モバイルは自動検査のみ |
| Pages deploy | Run #174 | deploy job success、artifact `16031990081` | 公開URLへのアクセス確認 | デプロイ成功と本文受入を分離 |
| 第5章 | 動的非対称損失 | MathJax再描画、係数・曲線・値・ResetのCI検査 | PC画面で (c_u=5,c_o=1) の表示値10/2と初期値3/1へのReset | 代表例の確認。全操作図の目視ではない |
| 第36章 | 二次損失の勾配降下 | 真の二次曲線、頂点、5学習率、再帰と座標のCI照合 | PCで η=1.5の状態、Pause/Resetを確認 | 代表操作図の確認 |
| 第56章 | 統合需要予測ケース | 予測期間・MAE・費用感度セル、HTML/Chromium | PCで数式・12週基準・表・出力・問いを確認 | 内容の独立学術審査は未完了 |
| 全56章の問い導入 | chapter coverage/source | 一意性・rendered HTML・Chromium全56頁 | 代表ページを確認 | 問いの教育的有効性は未独立評価 |

review_001〜009の既存状態と根拠は各既存行を保持する。review_008の章別要件、review_011-P1-07/09/10、review_010の質問型Partロードマップは未完了のまま継続。Track A（63問、126開閉、9 Python照合、Part IV証拠、Part V独立レビュー等）は未変更・未完了。

## Phase 2C Batch 2 — 第37・38章

第37章の季節分解に識別可能性の導出と販促交絡の実務解釈を追加。第38章では独立水準の一次差分に生じる負のラグ1相関を証明し、seed付きシミュレーション図で理論値と照合した（標本相関 −0.5014、理論値 −0.5）。Pythonセルと5件のunit testは通過。GitHub Actions Run #175成功。Quarto/HTML/Chromium 114/114/Pagesを確認し、第37・38章の公開PC画面を確認済み。モバイル手動目視と学術受入は残る。Phase 2C全体の受入やreview_001〜011全項目の完了とはみなさない。


## Run #175 成功・公開確認（追記）

Run #175（ID `47756276669`、source SHA `92ee8a44b09c593968db92e97d0ea0c77afb1a23`）はbuild/deploy成功。Quarto/HTML、Python unittest 5/5、JavaScript構文、Chromium 114/114（57ページ×PC/390px）、Pagesデプロイが成功。公開PCで第37・38章を確認し、季節成分とトレンドの再配分式、差分の相関−1/2の証明、理論−0.500と再現出力−0.501、MathJaxエラー0件を観察した。公開モバイルの人手目視および全教材の学術的受入は未完了。先行欄にある検証待ちは本追記時点で解消済み。

## Phase 2C Batch 3 — Part IVとreview_010の反映

review_010の全体問いロードマップをPhase 3まで延期せず、`index.qmd`冒頭に実装した。Part I〜Xは中心的な問いを主表示するリンクカード、学習内容と章範囲を補足表示し、Part XからPart Iへ戻る循環を明記した。Part XI/XIIは「予定」と表示した非リンクの発展・実践カードとして区別し、Quartoの章構成は変更していない。元の依存関係図・目的別順序・全章ガイドはロードマップ下へ再整理した。

第20〜26章には、履歴属性のas-of結合、率の正しい再集約、欠品で打ち切られた需要、標準化距離の重み、群構成による集計逆転、Wilson区間と分母、冪等な再実行の本格例を追加した。新規Pythonセル7件は個別実行済みで、期待値をassert照合。ソース単体テスト6/6、JS構文、テストPython構文、`git diff --check`成功。ローカル環境にNoto CJKフォントがないため図の日本語ラベルでMatplotlib警告が出たが、既存CIはNoto CJKを導入する。Quartoはこの実行環境にないため、CI後にrender/HTML/Chromium/Pagesと公開表示を別々に記録する。

review_008/011の第20〜56章全体に関する受入、review_001〜009の既存受入状態、Track Aの63問・126開閉・9 Python照合・Part IV証拠・Part V独立レビュー等は未完了のまま保持する。今回のPart IV変更を全章完成とは扱わない。

Batch 3では優先表示課題も追加修正した。第36章の動的ステータスをMathJax再描画する経路と、数学的に対応する軸目盛りを実装し、Chromiumに関数とピクセル座標の照合を追加。第38章は差分系列の個数と隣接差分ペア数の1件差を明示的に修正。第42章は閾値命題・証明を数式化。第56章はテストで季節ナイーブとのMAEを比較し、経験的区間の被覆率と平均幅を併記した。これらはソース・ローカル実行の段階で、CIおよび公開表示受入を待つ。第20〜56章全体、review_008/011の独立学術受入、Track Aを完了扱いしない。

Run #176では教材のrenderは通過したが、第22章の追加グラフに日本語フォント指定がなくHTML検査が停止した。原因は描画セル固有の設定漏れと特定し、共通ゲートを変えずに修正。修正コミット後の再実行でHTML・Chromium・Pagesを確認する。

### Batch 3追加 — Part VとRun #177の再発防止

第27〜35章に章固有の導出、成立条件、数値例、図、実務解釈・限界を追加。対象は候補選択による楽観性、省略変数バイアス、費用最小の確率閾値、Ridge/Lassoの重複特徴、kNN平滑化、Gini減少、アンサンブル誤差共分散、k-meansのk選択、PCAの低分散予測信号である。Part Vの36/36掲載Pythonセルがローカル実行成功。独立学術受入と公開表示は未完了。

Run #177は第36章の動的MathJax区切りがソース文字列にliteralで現れ、既存HTML検査に検出され失敗した。区切り文字コードを実行時に構成する修正とsource testを加えた。検査を弱めず、Run #178のHTML/Chromium/Pages結果を確認する。

### Batch 3追加 — Part VII（第41〜44章）

第41章は命題名を修正し、増加需要の時間holdoutと無作為holdoutの推定対象差を追加。第42章は母集団率からPPVを導出。第43章はsplit conformalの交換可能性・順位保証・限界、第44章は重み付きリスクのESS診断を追加。固有図を含むPython 12セルすべて成功、unit tests 10/10。CI/公開受入は別途確認する。


### review_008/009/011 — Batch 3 Part IX追記

- 第49章：費用比から判断閾値を導出し、確率推定を行動選択へつないだ。期待費用線を図示。
- 第50章：実例に合わない概念SVGを数値・制約と整合させた。主問題・双対問題・影価格の導出と感度を追加。
- 第51章：一般的な分析経路図を、指定分布・パラメータ・理論SEを持つ標本平均の正規近似密度図に置換。
- 第52章：離散需要CDFと臨界比率の交点で最適分位点を読み取る図・例を追加。
- 4章の機械的確認問題は章固有の計算・仮定検査へ変更。追加指摘に基づくソース改訂とローカル数値検証を実施した段階。全レビュー項目の統合受入、公開画面の目視、独立学術審査は未完了。

### review_010 — Run #180診断・修正

ロードマップ外枠は出力されたが、カード内HTMLの4スペース字下げがPandocにコードブロックとして解釈され、ブラウザDOM上の全Partカードとリンクが0件となる問題をRun #180で特定した。index.qmdのHTML字下げを除き、source regression testを追加。これは修正実装済み・ローカル単体テスト済みの段階で、Quarto再レンダリング、Chromium PC/モバイル、公開画面の受入は次のRun待ち。review_010の受入完了とはしない。


### review_010 — URL検査の失敗原因と修正

Run #185でロードマップのカード/分類数とレイアウト検査は通過。リンク先検査は絶対localhost URLへローカルoriginを重ねて404を起こすテスト実装上の誤りだった。絶対URLの既知host、Pages base URL、相対URLを別々に解決し、未知hostを拒否するよう検査を改めた。修正を含むQuarto/Chromium/Pagesと公開画面での受入は未完了。


### review_010 — Run #186自動検証結果

全PartカードとリンクがDOMに存在し、PC・モバイルの列数/横溢れ、10リンク先のHTTP応答がChromiumで通過。Run #186のBuildとPages deployも成功。公開URLの直接取得はWeb取得ツールでアクセス不可となり、独立した公開画面の目視確認は未実施。よってソース実装・CI・デプロイは検証済みだが、公開画面受入は未完了。
