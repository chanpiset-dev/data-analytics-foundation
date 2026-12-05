# Paragraph audit ledger

Only the exact worked-example sections listed below were revised in this pass. All other paragraphs remain unverified in this pass; no exhaustive paragraph inventory yet.

| Chapter | Section | Status |
|---|---|---|
| 03-hypothesis | 具体例 | Revised, rendered verification pending |
| 10-optimization | 具体例 | Revised, rendered verification pending |
| 16-limit-theorems | 具体例 | Revised, rendered verification pending |
| 17-estimation | 具体例 | Revised, rendered verification pending |
| 18-testing | 具体例 | Revised, rendered verification pending |
| 19-bayes | 具体例 | Revised, rendered verification pending |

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
