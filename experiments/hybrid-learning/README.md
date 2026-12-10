# Part I Hybrid Learning — pilot v0.1

Scope: Chapter 5 only. Base main: aa01043d87a4c42b48fabf14b164952e2baf6b1d. Existing QMD, exercises, CI and production Pages are not changed. Do not merge or expand to Chapters 1–4 before acceptance.

## Design contract
- Learn: one principal idea per slide; retain assumptions, units, data provenance and decision limits. Four mode controls and visible next/previous, hash links, keyboard navigation when focus is not in a control.
- Theory: collapsible definitions and proofs; pinned source is the authority for full examples, qualifications and original Python.
- Lab: native range inputs, numeric readouts, reset/presets, stable fixed scales and separate panels for different units. Use only meaningful interactions.
- Challenge: optional proof, aggregation and decision exercises; existing ten exercises remain in the original QMD.
- Quick Check: native buttons, visible ○/× and text feedback for each distractor, retry; no color-only encoding. Teal represents absolute-loss family, ochre squared-loss family; green/red are feedback states only.
- Mobile: no fixed aspect ratio; vertical scrolling, touch targets >=44px. No runtime external assets; references are online links. Use a standalone HTML pilot before extracting shared modules for Chapters 1–4. No swipe, dark theme or live Python in v0.1.
- Accessibility and technical acceptance: verify keyboard/hash navigation, quiz choices/reset, labs at endpoints and intermediate values, 390px mobile and 1440px desktop, no page errors or horizontal overflow; inspect screenshots separately. Automated checks cannot establish pedagogical or academic acceptance.

## Traceability
Learn slides 1–9 map to evaluation motivation, error, loss, aggregate measures, weekly comparison, relative error, asymmetry, classification, decision. Theory keeps the four propositions and aggregation conditions. Lab uses the Chapter 5 fixed-MAE example and a synthetic single observation. Challenge uses original exercises 3, 7, 10. The full S/L product example, original Python execution cells, additional proofs/examples and exercises remain in the pinned source; expanded migration is pending review.

## Reference
Inspired by Ryuya Hora's MIT-licensed [interactive-slide](https://github.com/hora-algebra/interactive-slide), especially its Skill and references on colors, interactions, navigation and QA. This is an original standalone implementation, not a copied template. No external media or code dependencies.

## Preview
Open ch05/index.html locally, or download the chapter-05-preview artifact of the isolated GitHub Actions workflow and open index.html. No production deployment. CI validates technical behavior and uploads screenshots; user review of actual rendering is still required.

## Next
1. Review actual desktop/mobile screenshots and interactive preview.
2. Resolve findings, consider a full offline Theory appendix if needed.
3. Only then extract reusable components and apply to Chapters 1–4.


## v0.3 build and preview
Use the generated `pilot-build/index.html` in the CI artifact, not the authoring template, for offline review. MathJax is pinned to 3.2.2 at build time, and native MathML is embedded in the output. See `STEP4C.md`. No changes to the main book.
