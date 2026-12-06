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
