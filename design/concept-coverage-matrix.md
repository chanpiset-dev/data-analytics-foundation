# 全19章 概念と教育要素の対応表

> 2026-12-05。GitHub mainの章原稿から作成した概念レベルの一次監査。以下の「対応」は章内で関連要素が存在することを示し、個々の命題の完全性や図の数学的妥当性を保証しない。

| 章 | 主要概念 | 定義 | 定理・証明・導出 | 具体例 | 補助図・操作 |
|---|---|---|---|---|---|
| [1](../book/01-analysis.qmd) | 観測・分析の定義 | 尺度と観測値 | 平均の性質 | 観測要約 | 観測と推論 |
| [2](../book/02-question.qmd) | 問い・判断規則 | 目的と指標 | 加重変化率の範囲 | 方法比較 | 意思決定 |
| [3](../book/03-hypothesis.qmd) | 改善仮説・対応差 | 改善主張 | 改善主張の包含・標準誤差 | 対応比較 | 反例 |
| [4](../book/04-population.qmd) | 母集団・標本・重み | 母集団・標本 | 構成比と群内変化 | 標本の偏り | 推論単位 |
| [5](../book/05-metrics.qmd) | 損失・評価指標 | ME・MAE・MSE・RMSE・MAPE | MAE≤RMSE・絶対損失最小化 | 誤差分布比較 | 費用に応じた損失 |
| [6](../book/06-sets.qmd) | 集合・写像 | 単射・全射・全単射 | 逆写像・逆像 | 抽出と集約 | 写像の図 |
| [7](../book/07-vectors.qmd) | 内積・ノルム・射影 | 内積・ノルム | 直交射影の最小性 | ベクトル計算 | 射影図 |
| [8](../book/08-linear-maps.qmd) | 線形写像・固有対・SVD | 線形写像・固有対 | 切り詰めSVDの誤差・最良性 | 低ランク近似 | 線形変換の図 |
| [9](../book/09-calculus.qmd) | 微分・全微分・勾配 | 微分・全微分 | 全微分可能なら連続・最急上昇方向 | 数値微分 | 割線・等高線 |
| [10](../book/10-optimization.qmd) | 凸性・最適化 | 凸集合・凸関数 | 局所解の大域性・一次条件 | 勾配法 | 凸性の図 |
| [11](../book/11-distance.qmd) | 距離・コサイン・エントロピー | 距離・コサイン・エントロピー | Jensen・エントロピー上界 | 二値分布 | 距離と標準化 |
| [12](../book/12-probability.qmd) | 条件付き確率・全確率 | 条件付き確率 | 確率測度・全確率・Bayes | 条件付き確率 | 確率木 |
| [13](../book/13-distributions.qmd) | CDF・密度・二項分布 | CDF・確率質量・密度 | CDFの右連続・二項分布 | 密度と面積 | 分布図 |
| [14](../book/14-moments.qmd) | 期待値・分散・共分散 | 分散・共分散 | 和の分散・相関範囲 | 無相関と独立 | 相関の図 |
| [15](../book/15-descriptive.qmd) | 中心・散らばり・不偏分散 | 平均・中央値・IQR | 不偏分散 | 分布要約 | 箱ひげ図 |
| [16](../book/16-limit-theorems.qmd) | 収束・大数の法則・CLT | 確率収束・分布収束 | 弱大数の法則・確率収束⇒分布収束 | コイン標本平均 | CLTの図 |
| [17](../book/17-estimation.qmd) | 推定・尤度・信頼区間 | MSE | 最尤推定・偏り分散分解 | 被覆率 | 反復信頼区間 |
| [18](../book/18-testing.qmd) | 検定・p値・検出力 | 有意水準・p値・検出力 | p値の妥当性 | Bonferroni | 帰無分布・棄却域 |
| [19](../book/19-bayes.qmd) | 事前・尤度・事後 | 事前・尤度・事後 | Beta–Bernoulli共役性 | Beta更新 | 事後予測 |

## 今回の修正

- 第5章：ME・MAE・MSE・RMSE・MAPEの適用条件を定義ボックスとして整理。
- 第9章：全微分可能性から連続性への命題と折り畳み証明を追加。連続性の逆は不成立と明示。
- 第16章：確率収束・分布収束を明示的に定義。
- 第18章：有意水準、p値、検出力を区別する定義を追加。
- 第19章：事前分布、尤度、事後分布、正規化の仮定を定義。

## 未完了の監査

- 章内の全概念を段落単位で列挙し、各定義と証明、具体例、図を一対一に結び直す作業。現表は章の代表概念単位であり、全概念の網羅表ではない。
- 定理の前提・例外・証明の各推論段階、図の座標・尺度・確率値の独立再計算。
- ソース上での存在確認と、デプロイされた図版の人手による目視確認は別の検査。
- 現時点で9〜10点の完成認定は行わない。

## 2026-12-05 継続監査

全19章の節見出しと定義・定理・証明のラベルを再抽出。第9章の連鎖律の定理・証明、第12章の排反と独立の命題・反例、第18章のBonferroni定理の仮定を補強。全節の本文・図の精密監査は未完了。

## 2026-12-05 優先5章の継続監査

Run #72は開始時pending。第8章SVD再構成と階数、第9章微積分の基本定理と短冊近似の数値チェック、第10章正定値二次関数の学習率条件、第11章L2/L∞三角不等式、第16章CLTの特性関数による導出を追加。スペクトル定理・Lévy連続性定理・強大数の法則の一般証明は未収録。残り14章の精密監査、図の全座標検証、最新CI・HTML・ブラウザ・公開確認は未完了。品質ゲートは変更しない。完成認定なし。

## 2026-12-05 残り14章の補強

基準 Run #80 成功・ddb944068a0841d8427ae6a8ef35131a5f7a4821。対象章の概念構造を確認し、今回の変更章: book/01-analysis.qmd, book/02-question.qmd, book/03-hypothesis.qmd, book/04-population.qmd, book/05-metrics.qmd, book/06-sets.qmd, book/07-vectors.qmd, book/12-probability.qmd, book/13-distributions.qmd, book/14-moments.qmd, book/15-descriptive.qmd, book/17-estimation.qmd, book/18-testing.qmd, book/19-bayes.qmd。全図の座標検証・全節の独立精査は未完了。新CIと公開は未確認。品質ゲート維持、完成認定なし。

## 2026-12-05 可視化監査

Run #81 成功を確認。全19章のインラインSVGラベルと操作図の種類を確認。第10章の符号付き偏差の静的図を初期値0に整合、第17章の区間図の無意味な縦目盛を除去、第16章の固定経路を明示。ブラウザ検査に射影直交性・二項質量・初期偏差の数値検査を追加。全静的図の座標、Python生成図、公開ページ目視は未完了。新CI未確認、完成認定なし。

## 2026-12-05 Python図の監査（Run #82成功後）

全19章のPython描画セルとSVGラベルを取得。第7章座標軸と射影検算、第8章行列色尺度と残差検算、第9章割線共通点・単位勾配、第15章ヒストグラム横軸と面積検算、第18章臨界値を描画格子に含め独立検定条件を明示。実際の画像の目視、全SVG座標の独立検算、新CI・公開確認は未完了。完成認定なし。

## 2026-12-05 生成物監査

Run #83成功。Pages artifact 15922325780 を取得・展開し全61 PNGを縮小一覧で目視。第8章のカラーバー重なりと負のゼロ表示、第15章の棒上ラベル余白、第11章のノルム図凡例を改善。公開URL直接取得は失敗。全SVG座標・モバイル個別目視・新CIは未確認。完成認定なし。

## Run #84 生成物再監査

第8・11・15章の16画像一覧を目視し、カラーバー分離・単位球凡例・ヒストグラム余白を確認。第11章エントロピーの負のゼロ表示を修正。全19章の生成HTMLから静的SVG43個を抽出し、数値指定のテキストアンカーがviewBox内にあることを確認（文字全体の境界・数学的座標の完全検算ではない）。独立ChromiumはローカルHTTPがERR_BLOCKED_BY_ADMINISTRATORで失敗。新CI・公開・完成認定は未確認。

## Run #85 後の検証基盤改訂

正常時も20ページ×2幅の全ページPNGを保存する処理を追加。SVG文字の実測境界・描画領域外候補・文字矩形交差候補をJSONへ記録する。候補は意図的配置もあるため自動不合格にはしない。既存CI検査は維持。新CIの実行結果、画像の目視、全章の独立した数学・教育品質監査は未確認。完成認定なし。

## Run #86 実測SVG監査

CI成功、成果物15923861012に40 PNGとresults.json。文字矩形交差候補は第3・9・10・13章の両幅、領域外候補なし。4章の静的SVGラベル位置を修正。第9章の別SVGの2/x候補は未修正。全画像の個別目視、全章の独立数学・教育品質評価、新CIは未完了。完成認定なし。

## Run #87 本文監査

全19章のソースを取得し、1–3章の本文中心、4–19章の導入・定義定理証明見出し・Pythonセル数を確認。1章重複削減、2章失敗検索の時間定義と数値例、3章対応差の表とPythonの統一、18章第2種誤りの塗り境界を修正。4–19章の証明全文の独立検算、章別採点、Run #87画像再検査、最新CI・公開は未完了。完成認定なし。

## Batch Q2 — 定義・証明ブロック監査

Run #88成功を基準に6–11章のcallout-noteを精査。6章逆写像の逆命題・一意性、7章CS等号条件、8章SVD最良近似の重み下界、9章全微分の導入順序と連鎖律剰余、10章収束先、11章Jensen定義域とL1三角不等式を補強。本文全体・全Python・全図の独立検算、章別数値採点、新CI・公開確認は未完了。完成認定なし。

## Batch Q3 — targeted academic revision

Ch12: remove duplicate conditional measure proof; pairwise versus mutual independence counterexample. Ch13: induced distribution measure and equal-law distinct variables. Ch14: prove Markov/Chebyshev inequalities before their use in Ch16; repair exercise notation. Ch15: prove median absolute-loss minimization, distinguish nonunique minimizers and convention; correct random statistic notation. Ch16: counterexample to converse of probability-to-distribution convergence. Existing UI untouched. Source text review targeted; full SVG coordinate audit, execution, rendered review and CI pending. No final chapter acceptance or numeric quality rating claimed.

## Batch Q4 — targeted academic revision

Q3 Run #99 (47507762660), commit 5533ac05b36f3b2c4bbae88b18b67b1b1638eee9: build, rendered checks, browser checks and deployment succeeded. Ch17: consistency definition, MSE implication proof, unbiased inconsistent and biased consistent counterexamples, theoretical MSE plot; corrected interval color description. Ch18: finite-support p-value validity proof, discrete conservative example, composite-null supremum construction, exact enumeration. Ch19: beta-binomial predictive mass derivation and normalization, predictive variance, comparison plot with plug-in distribution and assertions, posterior mean under squared loss. Existing HTML and UI preserved. New Python execution, rendered SVG/HTML and independent public inspection pending. Targeted source review only, no final acceptance. Next: integrated academic and visual validation of all 19 chapters.

## Global Academic Audit — structural pass (not final acceptance)

Run #100 (47508350304) at 660c43eb654f884fa415ffc91b1b716a20bd00a9: unit tests, Quarto render, rendered checks, browser checks and deployment all succeeded. Reviewed headings and theorem inventory of chapters 1–18 and targeted source excerpts of 5, 11, 13, 19; not a full statement-level audit. Ch5: forward references and notation for expected asymmetric loss and Cauchy–Schwarz. Ch11 already introduces finite probability before formal probability. Ch13: move measurability definition to first section and align two-toss prose with existing figure. Ch15: link repeated median optimization to Ch5. Ch19: distinguish prior density from distribution and conditional independence. Existing raw HTML unchanged. Chapter-level structural assessment: 1–4 applied foundations present; 5 forward dependencies clarified; 6–10 mathematical definitions/proofs present; 11 finite probability preview present; 12 probability foundations present; 13 ordering corrected; 14–16 moment and limit theorem sequence present; 15 loss connection clarified; 17–18 inference proofs present; 19 Bayesian assumptions clarified. All chapters require full statement-level proof, exercise and figure audit before numerical acceptance. New commit CI pending.

## Deep Global Academic Audit — partial proof pass

Run #101 (47508999699) at eb599ca3001d0c42db044741f39bf78ca3f7d5b9 succeeded. Retrieved Ch1–11 source; output truncation prevented complete inspection of Ch2–4, and Ch6–11 inspection focused on definition/proof blocks (some truncated). Ch5 absolute integrability explicit; Ch7 projection residual orthogonal to direction even when projection is zero; Ch9 scalar derivative domain clarified; Ch11 mutual independence condition explicit. Ch12–19 not independently re-audited in this pass. No numerical chapter ratings: exercise, code, figure and full proof verification incomplete. Existing UI unchanged. Next: full source in individual chapter calls, statement-level evidence, then ratings. New CI pending.

## Deep audit — chapters 12–13
Run #102 (47509561426) at ee158de2cadb091d3ca66bf6e552d190eb1fefdd: success. Source review, not new runtime execution. See design/statement-audit-ledger.md. Chapters 14–19 pending. New CI pending.

## Pedagogical exposition audit — initial correction
User screenshot identified dense definitions, undefined terms, missing axiom separation and unexplained A/B. Ch12 reorganized sample points/events, sigma algebra, measure, probability axioms, proof and conditional example. Ch13 measurable mapping motivation, notation and counterexample added. Raw HTML/Mermaid unchanged. All other chapters require systematic first-use terminology, notation, assumptions, definition/theorem/proof layout and beginner exposition review. Ch14–19 statement audit still pending. New CI pending.

## Global exposition audit — initial Part II pass
Baseline 9869aec61bedb0a7a55b96a1d5a0aa7f021a5e39; Run #104 pending at initial check. Ch6–8 opening excerpts inspected, not full chapters. Ch6 set-operation table, example, domain/codomain/preimage; Ch7 separated inner product/norm/orthogonality with numerical example; Ch8 explains real vector spaces and scalar and specifies domain/codomain. Existing HTML and Python untouched. Other chapters and remaining sections pending; statement ledger statuses retained. Public URL direct access failed. New CI pending.

## Exposition audit — Ch14–16 partial pass
Run #104 success; #105 pending at check. Ch14 absolute integrability, second moments, centering, indicator and inequality assumptions separated. Ch15 quantile interpolation explicit with endpoint-safe formula and example. Ch16 iid/SE introduced, convergence definition moved before WLLN and separated. Source excerpts inspected; combined output truncated; no complete statement audit or fresh execution/visual acceptance. Ch1–5,9–11,17–19 and remaining sections pending. UI/code unchanged. New CI pending.

## Exercise audit — initial pass
All 19 chapter sources fetched and 95 numbered question prompts extracted; answers not exhaustively audited. Ch12 Q4/Q5 revised in 0737281e06e41447d6ba6f96a0d5cbd2d9237228. Ch1,2,3,7 Q5 revised with inputs, tasks, expected outputs, code inside answer; Ch7 Q2 direction clarified. Run107 success, Run108 in progress at check. Remaining exercises, 21 proof structures, fresh CI and visual checks pending.

## Readability audit — partial worked-example pass
At 0f60249, Run 112 succeeded; Run 113 in progress. Fetched chapters 1–18, extracted exact 具体例 sections where present; chapter 19 and full paragraph review pending. Expanded worked examples in chapters 4,6,7,8,9,12 with explicit inputs, equations and interpretation. No new chapter or UI change. Fresh CI, rendered HTML, public visual review, remaining exercises and propositions pending. This is not a full academic acceptance.

## Integrated audit partial pass
Run 114 (e2ee7a5), 113 and 112 succeeded. Revised exact worked-example sections in chapters 3,10,16,17,18,19; revised Q5 prompts, answers and code placement in 10,16,17,18,19. Full paragraph-level review, other exercises and statement audit remain open. Fresh CI and visual evidence pending.

## Chapter 14 targeted exposition pass
Run 116 (6add829) succeeded. Chapter 14 full source retrieved; revised variance expansion proposition/proof/example, sum variance proof, correlation equality statement, Markov/Chebyshev derivations, worked-example question and Q2/Q5. Other paragraphs and exercises not certified. Artifact inspection and all-chapter example conversion remain pending.

## Worked example format batch 1
Chapters 3–7 exact worked-example sections revised to explicit questions and solutions; existing calculations retained. Run 117 is baseline; new CI pending. Remaining chapters and full paragraph, statement, exercise audits remain open.

## Worked example format batch 2
Chapters 8–12 exact worked-example sections converted to explicit questions and solutions, retaining equations. Chapter 11 clarifies zero-mass entropy convention; chapter 10 explicitly states limit. CI and rendered verification pending. Other sections not certified.

## Worked example format batch 3
Chapters 15–19 exact worked-example sections converted to explicit questions and solutions, retaining equations. All 15 previously pending exact sections now revised; chapters 13–14 previously revised. Chapters 1–2 and embedded examples, full paragraph/statement/exercise audits and independent collapse verification remain open. New CI pending.

## Embedded examples pass
Chapters 1–2: inspected embedded examples; revised temperature summary and search comparison questions/solutions, expanded affine variance derivation and store rate calculation, added explicit propositions before proofs. Full paragraph and exercise audit remains open. New CI pending.

## Run 121 recovery / chapter 10 focused audit
Run 121 failed test_chapter_delimiters: standalone single-dollar delimiters in chapter 10 limit display. Fixed both; no test weakening. Expanded convexity definitions, explicit first-order lower-bound theorem, exercise 3 self-contained statement and induction. Checked no standalone single-dollar line in revised chapter. New CI pending; all other paragraph/statement/exercise coverage and independent browser verification remain open.

## Focused chapters 6–7 exposition pass
Run 122 source unit tests passed; render/deploy not yet confirmed at inspection. Revised chapter 6 finite union cardinality proposition/proof, inverse bijection iff and notation, preimage definition and intersection proposition, exercise 3 elementwise proof; chapter 7 Cauchy–Schwarz theorem and equality definition, exercise 3 assumptions and derivation. Checked paired display delimiters and no standalone single-dollar lines in changed chapters. Python cells unchanged and not independently executed; remaining paragraphs/exercises and browser interaction verification open.

## Chapters 8–9 targeted pass
Runs 122 and 123 successful. Chapter 8: explicit Eckart–Young statement, Frobenius inner product, delta and singular-value definitions. Chapter 9: fundamental theorem and steepest ascent statements, chain rule aligned expansion, exercise 3 derivation and exercise 5 explicit inputs. Display delimiter parity checked. Python execution, independent browser interaction and remaining audit open.

## Chapters 12–13 exercise pass
Run 124 succeeded at 9490869; Pages artifact 15935985925. Chapter 12 Q2–3 explicit conditional probability calculations; chapter 13 Q2–3 expanded binomial calculations and normalization, Q5 explicit inputs and code inside solution. Delimiter parity checked. Full independent browser and Python execution, remaining chapters and paragraphs not certified.

## Exercise-first audit: chapter 11
All seven chapter 11 exercise prompts and solutions revised, including confirmation and advanced problems, Q1–5. Q5 code and output nested in solution, code-fold true; explicit inputs and expected values. Display delimiters checked. Remaining 126 exercises require individual audit; prior mathematical exposition backlog retained. CI, independent Python and browser checks pending.

## E1 partial pass
Fetched all 35 exercise blocks in chapters 1–5; targeted revisions to calculations, proofs, self-contained prompts and Q5 nesting in chapters 4–5. Not all 35 revised or accepted. Run 126 succeeded. Full per-question acceptance, independent Python/browser checks and mathematical exposition backlog remain open.

## E1 chapter 1 individual source audit
Run 127 success at 3a05173. Criteria 1–10: source review only; browser criterion 9 pending for every question. Python criteria 6–8 N/A for non-code questions. IDs C01-C confirmation: fixed missing mean difference; C01-A advanced: explicit denominator and missingness limitation; C01-Q1: retained, observation scope clear; C01-Q2: retained, aligned arithmetic correct; C01-Q3: retained, finite nonempty assumption in solution; C01-Q4: explicit paired times and missingness; C01-Q5: aligned arithmetic, both range assertions, nested code retained; execution pending. No final acceptance. Existing mathematical backlog retained.

## E1 chapters 2–5 source pass
Run 128 success. Reviewed 28 exercise blocks. IDs C/A/Q1–5 per chapter; modified C02-Q2,Q4,Q5; C03-C,A,Q5; C04-A,Q3; C05-C,A,Q4. Other blocks retained on this targeted pass, not fully certified. Python criteria 6–8 N/A for non-code questions; Q5 source nesting and code-fold confirmed, execution and browser criterion 9 pending. Delimiter parity checked. Full ten-criterion per-ID matrix and final acceptance pending; retain mathematical backlog.

## E2 targeted pass
Fetched 35 exercise blocks C06–C10. Revised C06-Q5, C08-C and Q5, C09-C and Q5. Corrected C08-C rank-one squared error to 1; nested Python in C06/C08/C09. Delimiter parity checked. E1 acceptance and independent execution/browser/public verification pending; Run129 in progress at inspection. Other E2 questions not certified. Retain prior mathematical backlog.

## Exercise browser acceptance gate
Run 130 success at defe3a2; Pages artifact 15963922757. Prior session reported Q5 independent execution/output/DOM checks 11/11, local browser blocked; those reports are not newly reproduced here. Added CI Q5 nested answer/code/output interaction checks at both existing viewport widths for all chapters. New CI result pending; E1 per-ID ten-criterion matrix and E2 remaining source revisions still open. No new acceptance counts. Preserve mathematical backlog.

## Run 131 exercise gate failure
Artifact 15964692486 results.json inspected: 12/38 exercise passes, 22 close visibility timeouts, 4 nesting failures C14/C15 at both widths. Moved C14/C15 Q5 code inside answer and wait for Bootstrap transition completion before subsequent toggles; timing hypothesis pending CI. E1 matrix and C07/C10 revisions remain open. No final acceptance. Preserve prior backlog.

## Run132 evidence and E2 C07/C10 revisions
Run132 at fe61523 success; artifact 15964723550 results.json independently parsed: page passes 20/20 each width; C01–C19 Q5 fold passes 19/19 each width (38/38). Revised C07-C,A,Q1,Q4,Q5 and C10-C,A,Q1,Q4,Q5; display delimiter parity checked. New CI pending. E1 full ten-criterion matrix and independent Python rerun remain open; no final acceptance. Preserve mathematical backlog.

## E1 individual matrix
35 unique IDs audited against ten criteria in exercise-audit-ledger.md at 5f1a67f114de779b736d6f7e84e0567303a7ab76. Run133 success. Six IDs require further source revision; independent execution and per-ID interaction evidence linkage pending. E2 remaining revisions and cumulative deduplication open. Preserve mathematical backlog; no final acceptance.

## E1 six source corrections
C02-C,Q4; C03-A,Q4; C04-Q2,Q3 revised. Self-contained search setting, explicit time population and uncertainty rule, signed improvement definition, cluster resampling assumptions, aligned means, unequal group rates and changed weights. Display delimiter parity and no standalone dollar checked. Previous matrix retained as historical evidence; these six source findings addressed, independent execution and all 35 answer interaction checks pending. E2 and mathematical backlog retained; no final acceptance.

## E1 full answer interaction gate
Added per-ID open/close checks for seven E1 answer blocks per chapter, both viewport widths, preserving Q5 nested checks. Expected 70 records; actual CI evidence pending. Independent Python and matrix finalization, E2 revisions and deduplicated cumulative count remain open. Preserve mathematical backlog.

## E1 Run136 acceptance evidence
Run 47606531681 at 291c145 success. Browser artifact 15969701602 results.json parsed locally: all 35 IDs pass at 1440 and 390 (70/70). Pages artifact 15968759236 extracted; exact Q5 HTML code executed in separate Python processes, all exit 0 and stdout exactly matches HTML: C01 21 6 / 21 0; C02 [.8,.9], .8500000000000001,.8666666666666667; C03 [1,-2,3], .6666666666666666,1.4529663145135578; C04 .04999999999999995,-.3,-.25000000000000006; C05 2,3.4641016151377544 / 2,2. Six source findings corrected at 0252bc7. E1 acceptance scoped to ten criteria, not whole book. E2 and mathematical backlog remain open. Public URL independent inspection pending.

## E2 source corrections
Revised C06-A,Q1,Q3,Q4; C08-C,A,Q1,Q2,Q3; C09-C,A,Q1,Q4 (13 IDs, C08-C and C09-C previously revised). Display delimiter parity and no standalone dollar checked. E2 full matrix, exact independent execution, browser evidence and global deduplication pending. Preserve E1 historical evidence and mathematical backlog.

## E2 matrix and browser gate
35 ID source matrix recorded in exercise-audit-ledger.md. C10-Q5 all iterations table and stdout fixed. Browser gate extended to chapters 6–10, expected 70 E2 records. CI, independent execution, actual browser evidence and global deduplication pending. Preserve E1 and mathematical backlog.

## Run139 E2 evidence and concentrated corrections
Run 47612631048 success. Browser artifact 15972088656 results.json actually parsed: 35 E2 IDs at each width 1440 and 390, all 70 pass. Pages artifact 15971729993 extracted; exact Q5 HTML code executed in five separate Python processes, exit 0, stdout matches after stripping trailing whitespace for all five. C10-Q5 all 28 rows match. E2 scoped acceptance evidence complete. Revised C14-C,Q3,Q5; C16-Q3; C17-C,Q3; C18-Q3,Q5; C19-C,Q3. Delimiter parity checked. C15, C11–13, remaining chapter audit and mathematical backlog remain open. Public URL independent verification pending.

## Concentrated final-chapter corrections
Run140 success at 8efdc25. Revised C12-C, C13-Q1/Q5, C15-C/Q1/Q3/Q5. C15-C uses explicit standalone dataset, not an assumed prior example. Delimiter parity checked. Extended all-answer browser gate through chapter 19 with e3_answer_folds for 11–19 (126 expected). E3 matrix, exact execution and artifact evidence pending; preserve earlier acceptance and mathematical backlog. No completion claim.
