# SPEC01J7 — Conformance traceability

Candidate verification register; no tests executed. Source proposals B–H at f4bbb09f7658849284eea30bf8fc1f3a83c219cf. Groups consolidate overlapping requirements, not necessarily single executable tests. Stage is primary full coverage gate; foundational checks apply earlier whenever feature exists.

| Group | Gate | Required scenarios | Original IDs |
|---|---|---|---|
| C01 | DEV01 | Envelope and optional informational time; wrong universe | EVT-T01 EVT-T10 VAL-T14 |
| C02 | DEV01 | Authentication, actor authorization and provenance | EVT-T02 EVT-T12 VAL-T01 |
| C03 | DEV01 | Resolved cost and mandatory checks | EVT-T03 EVT-T04 VAL-T05 |
| C04 | DEV01 | Identical retry and changed content denial; principal isolation | EVT-T05 EVT-T06 VAL-T02 |
| C05 | DEV01 | Unsupported action and machine-readable rejection | EVT-T07 VAL-T12 |
| C06 | DEV01 | Deterministic validation and missing rules fail closed | VAL-T03 VAL-T06 |
| C07 | DEV01 | Contiguous sequence, no rejection sequence, no precommit mutation | TXN-T01 TXN-T02 VAL-T13 |
| C08 | DEV01 | Deep history immutability, no bypass, headless boundary | CORE-T01 CORE-T02 CORE-T03 |
| C09 | DEV01 | Genesis repeat, bootstrap authority and closure | REP-T01 REP-T02 CORE-T05 |
| C10 | DEV01 | Repeatable application and incremental/full equivalence | REP-T03 REP-T04 CORE-T04 |
| C11 | DEV01 | Missing event, conflicting sequence and unsupported historical semantics | REP-T10 REP-T11 REP-T13 EVT-T08 |
| C12 | DEV01 | Checked arithmetic, locale independence and no external effects | REP-T15 REP-T16 REP-T17 |
| C13 | DEV02 | Concurrent retry and changed-content race | TXN-T04 TXN-T05 |
| C14 | DEV02 | Exclusive tile, double spend, overlapping transfers and ordering variants | TXN-T06 TXN-T07 TXN-T08 VAL-T04 |
| C15 | DEV02 | Compatible same-scope operations and atomic multi-effect failure | VAL-T11 TXN-T09 TXN-T10 EVT-T11 |
| C16 | DEV02 | Dependent prediction rejection | OBS-T04 |
| C17 | DEV03 | Rollback and crash before/during commit; storage failure distinct | TXN-T03 TXN-T11 TXN-T12 VAL-T07 |
| C18 | DEV03 | Crash after commit before projection; stale projection blocked | TXN-T13 TXN-T17 |
| C19 | DEV03 | Lost acceptance/rejection ack and durable rejected retry | VAL-T08 VAL-T09 TXN-T14 TXN-T16 |
| C20 | DEV03 | Corruption fails closed | TXN-T18 |
| C21 | DEV04 | Delivery order, session isolation, outcome/event order variants | OBS-T01 OBS-T02 OBS-T05 |
| C22 | DEV04 | Lost broadcast and reconnect complete prefix | TXN-T15 OBS-T03 |
| C23 | DEV04 | Local/remote equivalent ordered inputs and read-only observer | TXN-T19 OBS-T06 |
| C24 | DEV05 | Snapshot equivalence at every boundary; wrong universe/prefix | REP-T05 REP-T06 REP-T07 |
| C25 | DEV05 | Corrupt/incompatible snapshot fallback | REP-T08 REP-T09 |
| C26 | DEV07 | Permanent identity, historical reference and tombstone rebuild | IDN-T01 IDN-T02 IDN-T03 IDN-T04 IDN-T05 IDN-T19 |
| C27 | DEV07 | Atomic creation and concurrent identity collision | IDN-T06 IDN-T07 |
| C28 | DEV07 | Immutable genome versions and nested validation | IDN-T08 IDN-T09 IDN-T15 IDN-T16 |
| C29 | DEV07 | Missing/altered genome and unsupported rule semantics | IDN-T12 IDN-T13 IDN-T14 REP-T12 |
| C30 | DEV07 | Historical price/rules and presentation independence | EVT-T09 REP-T14 IDN-T17 IDN-T20 |
| C31 | DEV08 | Independent replay, package and historical compatibility | REP-T18 REP-T19 REP-T21 |
| C32 | DEV08 | Reconstruction not authority; missing ledger blocks continuation | REP-T22 PORT-T01 |
| C33 | DEFERRED | Dynamic retirement and publication authorization | IDN-T10 IDN-T11 IDN-T18 |
| C34 | DEFERRED | Scoped projection and partition invariant preservation | REP-T20 TXN-T20 |
| C35 | DEV01 | Monitoring cannot waive mandatory rules | VAL-T10 |

## Original runtime invariants

| Invariant | Groups |
|---|---|
| 1 | C08 |
| 2 | C01,C07,C21 |
| 3 | C07,C08 |
| 4 | C07 |
| 5 | C07 |
| 6 | C08 |
| 7 | C06 |
| 8 | C07 |
| 9 | C04,C13,C19 |
| 10 | C09,C10,C11,C29 |
| 11 | C10 |
| 12 | C10 |
| 13 | C24,C25 |
| 14 | C24 |
| 15 | C14,C15,C18,C34 (partition extension) |
| 16 | C21 |
| 17 | C21 |
| 18 | C19,C21,C22 |
| 19 | C23 |
| 20 | C08 |

## Additional gate requirements
DEV01: 4x4 grid, explicit bootstrap, two actors, sequential claim and occupied rejection; semantic inspection, no public bypass. DEV02: concurrent claims and dependent prediction; richer resource fixtures required for double spend and transfers. DEV03: declared failure model, durable ledger and restart fault injection. DEV04: separate process transport, reconnect and session parity. DEV05: verified snapshots including derivation correctness. DEV06: semantic discovery, inspection, submission and evidence capture with human/AI authorization parity and no privileged mutation; additional fixtures required (not among original 100). DEV07: expanded Mint lifecycle; static genome checks apply from first use, not deferred until DEV07. DEV08: independent interpreter and portable reconstruction; authorized continuation is not claimed by reconstruction. Deferred scenarios are not waived if feature is implemented.

## Evidence contract
Record group and original scenario IDs, exact requirement and pinned spec/implementation revisions, fixture identity/hash, environment, expected and actual results, pass/fail/blocked/not run, limitations and evidence paths. Independent expected results; preserve failures. No full profile claim until mandatory coverage passes. No maturity promotion based on documentation alone. Exact fixtures and machine-readable contracts SPEC02. All 100 source IDs mapped once to 35 groups; 20 original invariants mapped. Grouping does not prove semantic completeness or execution.

## J8B.6A — Mapping refinements

Invariant 2 requires timestamp independence and contiguous validator sequence in DEV01, plus reverse delivery and duplicate/gap handling in DEV04. Invariant 9 requires sequential, concurrent and durable retry evidence. Invariant 10 includes missing/conflicting records and historical dependencies. Invariant 15 includes stale projection prevention and cross-partition constraints if that extension is implemented. Invariant 18 includes pending outcome resolution and independent outcome/event delivery. These are additional group references, not new source scenario IDs or executed tests.

### Approved decision coverage index (initial review)

| Decision | Relevant groups | Additional acceptance detail to specify |
|---|---|---|
| D01 authority and terminology | C08,C09,C10 | Static precedence and maturity review; operational state distinction |
| D02 event contracts | C01–C05,C15 | Complete field/type fixtures and resolved multi-effect record |
| D03 validation | C02–C07,C15,C17,C35 | Error taxonomy, trusted evidence and rejection disclosure |
| D04 sequence and atomicity | C07,C13–C15,C17–C20 | First sequence, rollback and complete dependency checks |
| D05 outcome binding and recovery | C04,C13,C17–C20,C22 | Retention, principal isolation, uncertain commit resolution |
| D06 identity | C26,C27 | Lifetime uniqueness from first identity use |
| D07 genesis and genomes | C09,C28,C29,C33 | Bootstrap closure and static definition checks from first use |
| D08 replay | C10–C12,C29–C31 | Historical semantics and checked arithmetic |
| D09 snapshots | C24,C25,C34 | Derivation correctness separate from digest and membership |
| D10 portability | C31,C32 | Exclusive authority handover and clone identity boundaries |
| D11 observers and transport | C16,C21–C23 | Trusted evidence, lens confidentiality and optional simulation |
| D12 staged evidence | All applicable groups | DEV06 semantic parity fixtures and independent evidence review |

This index is provisional coverage navigation, not a proof of complete requirements coverage. Additional acceptance details require explicit fixtures or static review criteria in subsequent J8B.6 passes. No new normative contract or stage promotion is introduced.
