# SPEC01J8B.6E — Consolidated development gates

Candidate verification plan subordinate to [approved amendments](../CrypSA_Contract_Amendments_v0.1.md). Registers: [original traceability](SPEC01J7_Traceability.md), [negative coverage](SPEC01J8B6_Negative_Coverage.md), [fault recovery](SPEC01J8B6_Fault_Recovery.md), [semantic workshop](SPEC01J8B6_Semantic_Workshop.md).

Pinned inventory at fa9ec7e7ad115238af35ea9a56185724d7754bc4: 100 unique original scenario IDs, 21 N rows, 20 F rows, 18 S rows. Total 159 registered entries, overlapping by design. CI Docs Gate 167 and Link Audit 32 passed. No runtime tests executed.

## Stage gates

| Stage | Primary original groups | Supplemental obligations | Exit evidence |
|---|---|---|---|
| DEV01 volatile core | C01–C12,C35 | N01–N04,N06,N07 volatile,N09,N12,F01 volatile; N10,N11,N17 if applicable; N21 | Explicit bootstrap, 4x4 grid, two actors, claim/rejection/retry, independent expected projection, no bypass, headless replay |
| DEV02 conflicts | C13–C16 | N05,N16; earlier obligations | Controlled contention schedules, compatible operations, resource/transfer fixtures, atomic effects, dependent prediction |
| DEV03 durability | C17–C20 | N07 durable,N08,N09 restart,F01–F11 | Declared failure model, durable outcomes, crash/restart evidence, no stale projection acceptance |
| DEV04 transport | C21–C23 | N15,F12–F16 | Separate-process delivery, gap/duplicate/conflict recovery, outcome correlation, local/remote semantic parity |
| DEV05 snapshots | C24,C25 | N13,N14,F17–F19 | Verified checkpoint derivation and full replay equivalence at every small fixture boundary |
| DEV06 workshop | Additional S01–S18 | N18; applicable earlier obligations | Fresh operator discovery, authorized inspection/submission, human/AI parity, evidence reproduction |
| DEV07 expanded Mint | C26–C30 | N10,N11,N17 where applicable | Lifetime identity, nested immutable definitions, historical semantics, atomic minting |
| DEV08 independent replay | C31,C32 | N19,F20 | Independently implemented reconstruction and package integrity; no implied continuation authority |

C33,C34 deferred unless implemented. N20 clone conditional. N21 applies to every gate. First-use obligations N10,N11,N17 and foundational original checks apply whenever the corresponding feature appears, regardless of primary gate. Continuation and clone implementation not implied by DEV08. Earlier gates remain partial profiles. No stage may silently waive applicable contracts.

## Entry and exit protocol

SPEC02 resolves exact schemas, encoding, limits, equality, bootstrap closure and error precedence. DESIGN01 selects implementation technology, declared failure model and fixture mechanisms. Both precede DEV01. Each stage pins specification, implementation, fixtures and previous accepted baseline. Before execution, enumerate applicable scenario IDs, map each to executable cases or static review, define independent expected results and justify conditional exclusions. Record PASS, FAIL, BLOCKED, NOT RUN or NOT APPLICABLE with rationale. Mandatory applicable failures, blocked or unrun cases prevent gate acceptance. A group is not passed merely because one constituent case passes.

Run all earlier applicable mandatory regressions at each gate, with targeted tests during iteration. Changed contracts or fixtures invalidate affected evidence until rerun. Preserve failure artifacts and distinguish documentation checks from runtime tests. Review negative, fault and semantic obligations alongside original scenarios; one test may cover multiple IDs only with explicit assertions and evidence for each.

## Evidence and stop rules

Record IDs, requirement, pinned revisions and fixture hashes, environment, expected/actual results, semantic before/after state, outcome and history evidence, injection boundary where applicable, limitations and artifact paths. Independent expected results required; agreement between shared code paths alone is insufficient. Separate safety from availability/performance. Stop on invalid acceptance, history mutation, replay divergence, duplicate effects, stale context, unsafe recovery or unauthorized disclosure. No full-profile or maturity promotion without all applicable mandatory evidence and review.

This plan is a stage-level allocation, not a machine-readable executable manifest. Exact cases, schedules and technology-specific verification remain SPEC02/DESIGN01 and stage preparation work. No new feature or architecture decision adopted.
