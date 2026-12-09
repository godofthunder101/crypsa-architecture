# SPEC01J8B.5 — Preservation audit

Original baseline: `2aef1effa5ec29747d61444014625dfa97649648`.
Pre-restoration candidate: `fbc67648e45e55ce2d53901aa4b8de57ea9cbb75`.
Restored candidate: `0e833adc94c2f551b1be72192bc0a256c0b8a287`.
Corrected candidate: `3212cb0fd6367ccdc70ada2c03f7acb6dbdfb50e`.

Complete tree comparisons: zero original files deleted, zero teaching blobs changed, exactly 18 restoration files changed. All 18 pinned content comparisons passed exact prefix preservation of amended text. Subsequent Runtime Model diagram correction changes appended explanation only.

Scope: six architecture/terminology documents (Primer, Invariant Boundary, Observer Model, Observer Simulation and Security, Runtime Model, State Model); ten specifications (Truth vs State, Event, Validation, Consistency, Identity, Replay, Snapshot, Spec Version, Runtime Spec, Transport); two implementation guides (Minimal Validator and Validator Runtime Flow).

Restored rationale, examples, navigation and walkthroughs remain subordinate to approved contracts. Superseded authority assumptions, unconditional convergence, unsafe partitioning, historical eligibility revalidation and unsupported performance claims were excluded.

CI at restored candidate: Docs Gate 161 (48435024869), Link Audit 26 (48435024784), both success. CI at corrected candidate: Docs Gate 162 (48435360434), Link Audit 27 (48435360374), both success.

Limitations: prefix verification is not exhaustive semantic equivalence to original documents. Mermaid rendering and broader semantic sweep remain open under J8B.7. No runtime tests executed, no maturity promotion or merge. Scoped preservation verification passed; report revision readback and CI remain pending.
