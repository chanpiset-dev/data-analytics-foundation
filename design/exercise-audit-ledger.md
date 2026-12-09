# Exercise audit ledger

Prompt-only screening completed for numbered Q1–Q5 in all 19 chapters. Unnumbered exercises not yet reviewed. Status R = source revised, not rendered or execution verified; P = prompt screened, answer audit pending.

| Chapter | Q1 | Q2 | Q3 | Q4 | Q5 |
|---|---|---|---|---|---|
| 1 | P | P | P | P | R |
| 2 | P | P | P | P | R |
| 3 | P | P | P | P | R |
| 4 | P | P | P | P | P |
| 5 | P | P | P | P | P |
| 6 | P | P | P | P | P |
| 7 | P | R | P | P | R |
| 8 | P | P | P | P | P |
| 9 | P | P | P | P | P |
| 10 | P | P | P | P | P |
| 11 | P | P | P | P | P |
| 12 | P | P | P | R | R |
| 13 | P | P | P | P | P |
| 14 | P | P | P | P | P |
| 15 | P | P | P | P | P |
| 16 | P | P | P | P | P |
| 17 | P | P | P | P | P |
| 18 | P | P | P | P | P |
| 19 | P | P | P | P | P |

## Exercise audit — initial pass
All 19 chapter sources fetched and 95 numbered question prompts extracted; answers not exhaustively audited. Ch12 Q4/Q5 revised in 0737281e06e41447d6ba6f96a0d5cbd2d9237228. Ch1,2,3,7 Q5 revised with inputs, tasks, expected outputs, code inside answer; Ch7 Q2 direction clarified. Run107 success, Run108 in progress at check. Remaining exercises, 21 proof structures, fresh CI and visual checks pending.

## Integrated audit partial pass
Run 114 (e2ee7a5), 113 and 112 succeeded. Revised exact worked-example sections in chapters 3,10,16,17,18,19; revised Q5 prompts, answers and code placement in 10,16,17,18,19. Full paragraph-level review, other exercises and statement audit remain open. Fresh CI and visual evidence pending.

## Chapter 14 targeted exposition pass
Run 116 (6add829) succeeded. Chapter 14 full source retrieved; revised variance expansion proposition/proof/example, sum variance proof, correlation equality statement, Markov/Chebyshev derivations, worked-example question and Q2/Q5. Other paragraphs and exercises not certified. Artifact inspection and all-chapter example conversion remain pending.

## Worked example format batch 3
Chapters 15–19 exact worked-example sections converted to explicit questions and solutions, retaining equations. All 15 previously pending exact sections now revised; chapters 13–14 previously revised. Chapters 1–2 and embedded examples, full paragraph/statement/exercise audits and independent collapse verification remain open. New CI pending.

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

## E1 individual acceptance matrix — 5f1a67f114de779b736d6f7e84e0567303a7ab76
P=source criterion pass; F=revision required; N=N/A; U=unverified. Criterion 7 requires independent execution evidence; criterion 9 requires per-ID browser evidence. Q5 source nesting P, Run132/133 CI success but artifact not independently re-read in this session; criterion 9 U pending evidence linkage. No final acceptance while U remains.

| ID | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Evidence / rationale |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C01-C | P | P | P | P | P | N | N | N | U | P | アンケート例、130/5と160/6、将来の不確実性 |
| C01-A | P | P | P | P | P | N | N | N | U | P | 観測2件平均26、ゼロ補完の限界 |
| C01-Q1 | P | P | P | P | N | N | N | N | U | P | 正午観測と未観測の日内変動 |
| C01-Q2 | P | P | P | P | P | N | N | N | U | P | 平均21、範囲6 |
| C01-Q3 | P | P | P | P | P | N | N | N | U | P | 非空有限集合の平行移動 |
| C01-Q4 | P | P | P | P | N | N | N | N | U | P | 同日同地点の対応差、欠測 |
| C01-Q5 | P | P | P | P | P | P | U | P | U | P | 平均21、範囲6と0 |
| C02-C | F | P | P | P | P | N | N | N | U | P | 図書館例への依存、共通基準bの式 |
| C02-A | P | P | P | P | N | N | N | N | U | P | 難易度交絡と比較設計 |
| C02-Q1 | P | P | P | P | N | N | N | N | U | P | 過去・未来・介入の区別 |
| C02-Q2 | P | P | P | P | P | N | N | N | U | P | 10ポイント、相対12.5% |
| C02-Q3 | P | P | P | P | P | N | N | N | U | P | 正分母の加重平均導出 |
| C02-Q4 | P | P | F | F | N | N | N | N | U | P | 時間集計母集団と不確実性の扱い不足 |
| C02-Q5 | P | P | P | P | P | P | U | P | U | P | 群率.8,.9、単純.85、全体13/15 |
| C03-C | P | P | P | P | P | N | N | N | U | P | 平均4/3、第二対象悪化 |
| C03-A | F | P | P | P | P | N | N | N | U | P | 改善量の符号定義を設問内に再掲すべき |
| C03-Q1 | P | P | P | P | N | N | N | N | U | P | 対応組と対象間独立性 |
| C03-Q2 | P | P | P | P | P | N | N | N | U | P | 差1,-2,3、平均2/3 |
| C03-Q3 | P | P | P | P | P | N | N | N | U | P | 有限二次モーメント、共分散展開 |
| C03-Q4 | P | P | F | F | N | N | N | N | U | P | ブロック内依存を扱う推定方法が不足 |
| C03-Q5 | P | P | P | P | P | P | U | P | U | P | 標本分散19/3、SE sqrt(19)/3 |
| C04-C | P | P | P | P | P | N | N | N | U | P | 固定重み率.90 |
| C04-A | P | P | P | P | P | N | N | N | U | P | 記録17.5、人15 |
| C04-Q1 | P | P | P | P | N | N | N | N | U | P | 人と記録の重み |
| C04-Q2 | P | P | P | P | F | N | N | N | U | P | 計算正しいが複数段階を独立数式化 |
| C04-Q3 | F | P | P | P | P | N | N | N | U | P | 設問は群別率が異なる条件を明示すべき |
| C04-Q4 | P | P | P | P | N | N | N | N | U | P | 層別確率抽出、欠測記録 |
| C04-Q5 | P | P | P | P | P | P | U | P | U | P | 群内.05、構成-.30、差-.25 |
| C05-C | P | P | P | P | P | N | N | N | U | P | MAE=RMSE=2 |
| C05-A | P | P | P | P | P | N | N | N | U | P | ME0、MAE/RMSE3 |
| C05-Q1 | P | P | P | P | N | N | N | N | U | P | 符号相殺 |
| C05-Q2 | P | P | P | P | P | N | N | N | U | P | ME0、MAE8/3、RMSE sqrt(32/3) |
| C05-Q3 | P | P | P | P | P | N | N | N | U | P | 絶対値一定、n>=1 |
| C05-Q4 | P | P | P | P | P | N | N | N | U | P | 符号定義と非対称損失 |
| C05-Q5 | P | P | P | P | P | P | U | P | U | P | MAE2、RMSE sqrt12と2 |

## E1 six source corrections
C02-C,Q4; C03-A,Q4; C04-Q2,Q3 revised. Self-contained search setting, explicit time population and uncertainty rule, signed improvement definition, cluster resampling assumptions, aligned means, unequal group rates and changed weights. Display delimiter parity and no standalone dollar checked. Previous matrix retained as historical evidence; these six source findings addressed, independent execution and all 35 answer interaction checks pending. E2 and mathematical backlog retained; no final acceptance.

## E1 full answer interaction gate
Added per-ID open/close checks for seven E1 answer blocks per chapter, both viewport widths, preserving Q5 nested checks. Expected 70 records; actual CI evidence pending. Independent Python and matrix finalization, E2 revisions and deduplicated cumulative count remain open. Preserve mathematical backlog.

## E1 Run136 acceptance evidence
Run 47606531681 at 291c145 success. Browser artifact 15969701602 results.json parsed locally: all 35 IDs pass at 1440 and 390 (70/70). Pages artifact 15968759236 extracted; exact Q5 HTML code executed in separate Python processes, all exit 0 and stdout exactly matches HTML: C01 21 6 / 21 0; C02 [.8,.9], .8500000000000001,.8666666666666667; C03 [1,-2,3], .6666666666666666,1.4529663145135578; C04 .04999999999999995,-.3,-.25000000000000006; C05 2,3.4641016151377544 / 2,2. Six source findings corrected at 0252bc7. E1 acceptance scoped to ten criteria, not whole book. E2 and mathematical backlog remain open. Public URL independent inspection pending.

| ID | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Evidence |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C01-C | P | P | P | P | P | N | N | N | P | P | アンケート例、130/5と160/6、将来の不確実性 (historical rationale; six findings corrected at 0252bc7); Run136 both widths |
| C01-A | P | P | P | P | P | N | N | N | P | P | 観測2件平均26、ゼロ補完の限界 (historical rationale; six findings corrected at 0252bc7); Run136 both widths |
| C01-Q1 | P | P | P | P | N | N | N | N | P | P | 正午観測と未観測の日内変動 (historical rationale; six findings corrected at 0252bc7); Run136 both widths |
| C01-Q2 | P | P | P | P | P | N | N | N | P | P | 平均21、範囲6 (historical rationale; six findings corrected at 0252bc7); Run136 both widths |
| C01-Q3 | P | P | P | P | P | N | N | N | P | P | 非空有限集合の平行移動 (historical rationale; six findings corrected at 0252bc7); Run136 both widths |
| C01-Q4 | P | P | P | P | N | N | N | N | P | P | 同日同地点の対応差、欠測 (historical rationale; six findings corrected at 0252bc7); Run136 both widths |
| C01-Q5 | P | P | P | P | P | P | P | P | P | P | 平均21、範囲6と0 (historical rationale; six findings corrected at 0252bc7); Run136 both widths; exact HTML stdout match |
| C02-C | P | P | P | P | P | N | N | N | P | P | 図書館例への依存、共通基準bの式 (historical rationale; six findings corrected at 0252bc7); Run136 both widths |
| C02-A | P | P | P | P | N | N | N | N | P | P | 難易度交絡と比較設計 (historical rationale; six findings corrected at 0252bc7); Run136 both widths |
| C02-Q1 | P | P | P | P | N | N | N | N | P | P | 過去・未来・介入の区別 (historical rationale; six findings corrected at 0252bc7); Run136 both widths |
| C02-Q2 | P | P | P | P | P | N | N | N | P | P | 10ポイント、相対12.5% (historical rationale; six findings corrected at 0252bc7); Run136 both widths |
| C02-Q3 | P | P | P | P | P | N | N | N | P | P | 正分母の加重平均導出 (historical rationale; six findings corrected at 0252bc7); Run136 both widths |
| C02-Q4 | P | P | P | P | N | N | N | N | P | P | 時間集計母集団と不確実性の扱い不足 (historical rationale; six findings corrected at 0252bc7); Run136 both widths |
| C02-Q5 | P | P | P | P | P | P | P | P | P | P | 群率.8,.9、単純.85、全体13/15 (historical rationale; six findings corrected at 0252bc7); Run136 both widths; exact HTML stdout match |
| C03-C | P | P | P | P | P | N | N | N | P | P | 平均4/3、第二対象悪化 (historical rationale; six findings corrected at 0252bc7); Run136 both widths |
| C03-A | P | P | P | P | P | N | N | N | P | P | 改善量の符号定義を設問内に再掲すべき (historical rationale; six findings corrected at 0252bc7); Run136 both widths |
| C03-Q1 | P | P | P | P | N | N | N | N | P | P | 対応組と対象間独立性 (historical rationale; six findings corrected at 0252bc7); Run136 both widths |
| C03-Q2 | P | P | P | P | P | N | N | N | P | P | 差1,-2,3、平均2/3 (historical rationale; six findings corrected at 0252bc7); Run136 both widths |
| C03-Q3 | P | P | P | P | P | N | N | N | P | P | 有限二次モーメント、共分散展開 (historical rationale; six findings corrected at 0252bc7); Run136 both widths |
| C03-Q4 | P | P | P | P | N | N | N | N | P | P | ブロック内依存を扱う推定方法が不足 (historical rationale; six findings corrected at 0252bc7); Run136 both widths |
| C03-Q5 | P | P | P | P | P | P | P | P | P | P | 標本分散19/3、SE sqrt(19)/3 (historical rationale; six findings corrected at 0252bc7); Run136 both widths; exact HTML stdout match |
| C04-C | P | P | P | P | P | N | N | N | P | P | 固定重み率.90 (historical rationale; six findings corrected at 0252bc7); Run136 both widths |
| C04-A | P | P | P | P | P | N | N | N | P | P | 記録17.5、人15 (historical rationale; six findings corrected at 0252bc7); Run136 both widths |
| C04-Q1 | P | P | P | P | N | N | N | N | P | P | 人と記録の重み (historical rationale; six findings corrected at 0252bc7); Run136 both widths |
| C04-Q2 | P | P | P | P | P | N | N | N | P | P | 計算正しいが複数段階を独立数式化 (historical rationale; six findings corrected at 0252bc7); Run136 both widths |
| C04-Q3 | P | P | P | P | P | N | N | N | P | P | 設問は群別率が異なる条件を明示すべき (historical rationale; six findings corrected at 0252bc7); Run136 both widths |
| C04-Q4 | P | P | P | P | N | N | N | N | P | P | 層別確率抽出、欠測記録 (historical rationale; six findings corrected at 0252bc7); Run136 both widths |
| C04-Q5 | P | P | P | P | P | P | P | P | P | P | 群内.05、構成-.30、差-.25 (historical rationale; six findings corrected at 0252bc7); Run136 both widths; exact HTML stdout match |
| C05-C | P | P | P | P | P | N | N | N | P | P | MAE=RMSE=2 (historical rationale; six findings corrected at 0252bc7); Run136 both widths |
| C05-A | P | P | P | P | P | N | N | N | P | P | ME0、MAE/RMSE3 (historical rationale; six findings corrected at 0252bc7); Run136 both widths |
| C05-Q1 | P | P | P | P | N | N | N | N | P | P | 符号相殺 (historical rationale; six findings corrected at 0252bc7); Run136 both widths |
| C05-Q2 | P | P | P | P | P | N | N | N | P | P | ME0、MAE8/3、RMSE sqrt(32/3) (historical rationale; six findings corrected at 0252bc7); Run136 both widths |
| C05-Q3 | P | P | P | P | P | N | N | N | P | P | 絶対値一定、n>=1 (historical rationale; six findings corrected at 0252bc7); Run136 both widths |
| C05-Q4 | P | P | P | P | P | N | N | N | P | P | 符号定義と非対称損失 (historical rationale; six findings corrected at 0252bc7); Run136 both widths |
| C05-Q5 | P | P | P | P | P | P | P | P | P | P | MAE2、RMSE sqrt12と2 (historical rationale; six findings corrected at 0252bc7); Run136 both widths; exact HTML stdout match |

## E2 source corrections
Revised C06-A,Q1,Q3,Q4; C08-C,A,Q1,Q2,Q3; C09-C,A,Q1,Q4 (13 IDs, C08-C and C09-C previously revised). Display delimiter parity and no standalone dollar checked. E2 full matrix, exact independent execution, browser evidence and global deduplication pending. Preserve E1 historical evidence and mathematical backlog.

## E2 source acceptance matrix
P=source pass; N=N/A; U=unverified. Criterion 7 independent execution and 9 browser evidence pending. C10-Q5 corrected in this commit; verify generated output. Criterion 8 source nesting only. No final acceptance.

| ID | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Evidence |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C06-C | P | P | P | P | P | N | N | N | U | P | union/differences |
| C06-A | P | P | P | P | P | N | N | N | U | P | distinct products inverse image |
| C06-Q1 | P | P | P | P | P | N | N | N | U | P | preimage vs bijection |
| C06-Q2 | P | P | P | P | P | N | N | N | U | P | union/intersection/complement |
| C06-Q3 | P | P | P | P | P | N | N | N | U | P | De Morgan membership proof |
| C06-Q4 | P | P | P | P | N | N | N | N | U | P | two splits same total |
| C06-Q5 | P | P | P | P | P | P | U | P | U | P | both sets {1,2,4,5} |
| C07-C | P | P | P | P | P | N | N | N | U | P | projection residual dot zero |
| C07-A | P | P | P | P | P | N | N | N | U | P | axis projection |
| C07-Q1 | P | P | P | P | P | N | N | N | U | P | self inner product |
| C07-Q2 | P | P | P | P | P | N | N | N | U | P | projection (1,2) |
| C07-Q3 | P | P | P | P | P | N | N | N | U | P | orthogonality proof |
| C07-Q4 | P | P | P | P | P | N | N | N | U | P | numeric scale 2 vs 10001 |
| C07-Q5 | P | P | P | P | P | P | U | P | U | P | projection and Pythagoras |
| C08-C | P | P | P | P | P | N | N | N | U | P | singular values 4,1; error 1 |
| C08-A | P | P | P | P | P | N | N | N | U | P | characteristic polynomial and Gram |
| C08-Q1 | P | P | P | P | P | N | N | N | U | P | real negative/complex eigenvalues |
| C08-Q2 | P | P | P | P | P | N | N | N | U | P | optimal error 4 |
| C08-Q3 | P | P | P | P | P | N | N | N | U | P | PSD proof |
| C08-Q4 | P | P | P | P | N | N | N | N | U | P | discarded components |
| C08-Q5 | P | P | P | P | P | P | U | P | U | P | SVD reconstruction |
| C09-C | P | P | P | P | P | N | N | N | U | P | partial derivative 12 |
| C09-A | P | P | P | P | P | N | N | N | U | P | one-sided limits |
| C09-Q1 | P | P | P | P | P | N | N | N | U | P | differentiability implies continuity |
| C09-Q2 | P | P | P | P | P | N | N | N | U | P | secant 4.1 |
| C09-Q3 | P | P | P | P | P | N | N | N | U | P | difference quotient |
| C09-Q4 | P | P | P | P | P | N | N | N | U | P | discontinuous counterexample |
| C09-Q5 | P | P | P | P | P | P | U | P | U | P | central difference 4 |
| C10-C | P | P | P | P | P | N | N | N | U | P | one-step convergence |
| C10-A | P | P | P | P | P | N | N | N | U | P | signed geometric errors |
| C10-Q1 | P | P | P | P | P | N | N | N | U | P | stationary counterexample |
| C10-Q2 | P | P | P | P | P | N | N | N | U | P | updates 2,2.5 |
| C10-Q3 | P | P | P | P | P | N | N | N | U | P | induction recurrence |
| C10-Q4 | P | P | P | P | P | N | N | N | U | P | oscillatory convergence/divergence |
| C10-Q5 | P | P | P | P | P | P | U | P | U | P | all seven checkpoints now printed |

## Run139 E2 evidence and concentrated corrections
Run 47612631048 success. Browser artifact 15972088656 results.json actually parsed: 35 E2 IDs at each width 1440 and 390, all 70 pass. Pages artifact 15971729993 extracted; exact Q5 HTML code executed in five separate Python processes, exit 0, stdout matches after stripping trailing whitespace for all five. C10-Q5 all 28 rows match. E2 scoped acceptance evidence complete. Revised C14-C,Q3,Q5; C16-Q3; C17-C,Q3; C18-Q3,Q5; C19-C,Q3. Delimiter parity checked. C15, C11–13, remaining chapter audit and mathematical backlog remain open. Public URL independent verification pending.

| ID | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Evidence |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C06-C | P | P | P | P | P | N | N | N | P | P | union/differences; Run139 both widths |
| C06-A | P | P | P | P | P | N | N | N | P | P | distinct products inverse image; Run139 both widths |
| C06-Q1 | P | P | P | P | P | N | N | N | P | P | preimage vs bijection; Run139 both widths |
| C06-Q2 | P | P | P | P | P | N | N | N | P | P | union/intersection/complement; Run139 both widths |
| C06-Q3 | P | P | P | P | P | N | N | N | P | P | De Morgan membership proof; Run139 both widths |
| C06-Q4 | P | P | P | P | N | N | N | N | P | P | two splits same total; Run139 both widths |
| C06-Q5 | P | P | P | P | P | P | P | P | P | P | both sets {1,2,4,5}; Run139 both widths; exact HTML stdout match |
| C07-C | P | P | P | P | P | N | N | N | P | P | projection residual dot zero; Run139 both widths |
| C07-A | P | P | P | P | P | N | N | N | P | P | axis projection; Run139 both widths |
| C07-Q1 | P | P | P | P | P | N | N | N | P | P | self inner product; Run139 both widths |
| C07-Q2 | P | P | P | P | P | N | N | N | P | P | projection (1,2); Run139 both widths |
| C07-Q3 | P | P | P | P | P | N | N | N | P | P | orthogonality proof; Run139 both widths |
| C07-Q4 | P | P | P | P | P | N | N | N | P | P | numeric scale 2 vs 10001; Run139 both widths |
| C07-Q5 | P | P | P | P | P | P | P | P | P | P | projection and Pythagoras; Run139 both widths; exact HTML stdout match |
| C08-C | P | P | P | P | P | N | N | N | P | P | singular values 4,1; error 1; Run139 both widths |
| C08-A | P | P | P | P | P | N | N | N | P | P | characteristic polynomial and Gram; Run139 both widths |
| C08-Q1 | P | P | P | P | P | N | N | N | P | P | real negative/complex eigenvalues; Run139 both widths |
| C08-Q2 | P | P | P | P | P | N | N | N | P | P | optimal error 4; Run139 both widths |
| C08-Q3 | P | P | P | P | P | N | N | N | P | P | PSD proof; Run139 both widths |
| C08-Q4 | P | P | P | P | N | N | N | N | P | P | discarded components; Run139 both widths |
| C08-Q5 | P | P | P | P | P | P | P | P | P | P | SVD reconstruction; Run139 both widths; exact HTML stdout match |
| C09-C | P | P | P | P | P | N | N | N | P | P | partial derivative 12; Run139 both widths |
| C09-A | P | P | P | P | P | N | N | N | P | P | one-sided limits; Run139 both widths |
| C09-Q1 | P | P | P | P | P | N | N | N | P | P | differentiability implies continuity; Run139 both widths |
| C09-Q2 | P | P | P | P | P | N | N | N | P | P | secant 4.1; Run139 both widths |
| C09-Q3 | P | P | P | P | P | N | N | N | P | P | difference quotient; Run139 both widths |
| C09-Q4 | P | P | P | P | P | N | N | N | P | P | discontinuous counterexample; Run139 both widths |
| C09-Q5 | P | P | P | P | P | P | P | P | P | P | central difference 4; Run139 both widths; exact HTML stdout match |
| C10-C | P | P | P | P | P | N | N | N | P | P | one-step convergence; Run139 both widths |
| C10-A | P | P | P | P | P | N | N | N | P | P | signed geometric errors; Run139 both widths |
| C10-Q1 | P | P | P | P | P | N | N | N | P | P | stationary counterexample; Run139 both widths |
| C10-Q2 | P | P | P | P | P | N | N | N | P | P | updates 2,2.5; Run139 both widths |
| C10-Q3 | P | P | P | P | P | N | N | N | P | P | induction recurrence; Run139 both widths |
| C10-Q4 | P | P | P | P | P | N | N | N | P | P | oscillatory convergence/divergence; Run139 both widths |
| C10-Q5 | P | P | P | P | P | P | P | P | P | P | all seven checkpoints now printed; Run139 both widths; exact HTML stdout match |

## Concentrated final-chapter corrections
Run140 success at 8efdc25. Revised C12-C, C13-Q1/Q5, C15-C/Q1/Q3/Q5. C15-C uses explicit standalone dataset, not an assumed prior example. Delimiter parity checked. Extended all-answer browser gate through chapter 19 with e3_answer_folds for 11–19 (126 expected). E3 matrix, exact execution and artifact evidence pending; preserve earlier acceptance and mathematical backlog. No completion claim.
