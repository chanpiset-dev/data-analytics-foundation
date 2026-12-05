# Statement-level audit ledger

Baseline ee158de2cadb091d3ca66bf6e552d190eb1fefdd; Run #102 success. Status refers to source inspection, not fresh execution or rendered visual acceptance.

| ID | Statement / exercise | Status | Evidence |
|---|---|---|---|
|12.01|Probability space|Reviewed|Normalization, sigma algebra, countable additivity stated|
|12.02|Conditional probability measure|Reviewed|Positive denominator, disjoint intersections, normalization|
|12.03|Total probability and Bayes|Reviewed|Positive partition masses and observation mass; disjoint union|
|12.04|Disjointness and independence|Revised|Positive conditioning caveat; zero mass exception retained|
|12.05|Pairwise vs mutual independence|Reviewed|Two fair coins, three-way intersection 1/4 not 1/8|
|12.06|Exercises 1–5 and preliminary exercises|Revised|Box posterior malformed fraction corrected to 0.20/0.35=4/7; other numeric answers consistent|
|12.07|Python and SVG|Source reviewed|Dice 2/3; posterior 4/7 assertion; 16-cell independence counts; fresh execution and rendered review pending|
|13.01|Measurability and distribution|Reviewed|Half-line preimages, induced measure, density caveat|
|13.02|CDF interval and right continuity|Revised|Added countable additivity justification for continuity from above|
|13.03|Binomial theorem|Reviewed|Independent equal p, endpoint cases, normalization|
|13.04|Exercises|Revised|Copy counterexample restricted to n>=2 and interior p; endpoint mean checkpoints|
|13.05|Python|Source reviewed|Binomial mass and mean assertions; CDF step and normal interval; fresh execution pending|
|13.06|Raw HTML and rendered figures|Pending|Not visually inspected this pass|
|14–19|All items|Pending|Not retrieved this pass|

No final numeric ratings until complete evidence.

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
