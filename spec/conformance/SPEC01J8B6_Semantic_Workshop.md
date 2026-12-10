# SPEC01J8B.6D — Semantic workshop conformance

Proposed DEV06 acceptance guidance, not executed tests or finalized API. Subordinate to [approved contracts](../CrypSA_Contract_Amendments_v0.1.md); supplements [traceability](SPEC01J7_Traceability.md), N18 in [negative coverage](SPEC01J8B6_Negative_Coverage.md) and [engineering quick start](../../implementation/CrypSA_Quick_Start_For_Engineers.md).

## Capability inventory

Logical operations: discover actions, describe action requirements, inspect universe/object/history/outcome/observer, submit candidate, inspect reconciliation and capture evidence. Names and encoding are illustrative. Authorized read-only operators need no submission capability. Human and AI clients may have different presentation but equivalent authority for equivalent principals, context and inputs. Discovery is not permission to commit; availability hints can become stale and mandatory checks still apply.

## Acceptance fixtures

| ID | Capability | Observable acceptance criterion |
|---|---|---|
| S01 | Autonomous discovery | Fresh operator discovers supported actions and input descriptions without source or storage access |
| S02 | Action description | Required fields, target types and constraints are inspectable; unsupported action clearly identified |
| S03 | Universe inspection | Authorized identity, profile and verified sequence boundary visible |
| S04 | Object inspection | Authorized identity, lifecycle, structural reference and canonical facts inspectable |
| S05 | History inspection | Authorized ordered records and correlation identifiers available; bounded queries |
| S06 | Outcome inspection | Pending, accepted, rejected and operational failure distinguishable; unauthorized lookup denied |
| S07 | Observer inspection | Canonical cursor and speculative/local state distinguishable; no prediction presented as accepted truth |
| S08 | Ordinary submission | Discovered action can be submitted through the normal authenticated acceptance path |
| S09 | Human/AI parity | Equivalent principals and independently reset equivalent fixtures produce equivalent decisions and resolved effects; metadata may differ |
| S10 | Rejection exploration | Operator discovers and attempts occupied tile claim, receives machine-readable reason and readable summary, then chooses another valid action |
| S11 | Stale discovery | Another actor changes target after discovery; validator rechecks current context, no stale hint bypass |
| S12 | Read-only operation | Viewer reconstructs and inspects authorized state; cannot acquire submission privilege via interface |
| S13 | Mutation isolation | Mutating returned nested inspection data cannot alter history, genomes, ledger or projection |
| S14 | Authorization isolation | Equivalent unauthorized human/AI requests denied; lens filtering not relied on for confidentiality |
| S15 | Retry and reconciliation | Operator tracks bound submission across lost response and independent record delivery; no duplicate effects |
| S16 | Evidence capture | Capture ordered semantic requests, outcomes, canonical boundaries and relevant observations with pinned fixture/build/spec |
| S17 | Evidence reproduction | Re-run controlled fixture from declared starting context and compare independent expected semantic results; replay of evidence does not resubmit into live authority |
| S18 | Headless independence | Semantic operations and validator tests run without UI, rendering or manual file edits; fault controls unavailable to ordinary operators |

## Proposed end-to-end workshop trial

Start a disposable bootstrapped grid with actors A/B and an authorized read-only viewer. A fresh operator discovers actions, inspects tiles, claims an unowned tile, verifies accepted outcome and canonical history, attempts an occupied tile, interprets rejection, chooses another tile and inspects final projection. Exercise read-only and unauthorized requests, retry and stale discovery in separate controlled fixtures. Repeat with human and AI interfaces on equivalent reset baselines. Capture evidence and independently verify expected ownership and sequence. No source-code hints or raw storage inspection required for routine operations. Diagnostic evidence may still include structured machine-readable data.

## Boundaries and evidence

Record S IDs, related groups, principal permissions, pinned revisions, fixture hash, discovered descriptions, requests, outcomes, before/after canonical boundaries, expected and actual semantic results, and limitations. Use controlled schedules for parity; do not demand identical results for different contention orders. Do not expose credentials or unauthorized data in evidence. No production fault injection or privileged mutation. DEV01 onward preserves headless dependency boundaries; full workshop gate DEV06. UI style, transport protocol, live operator implementation, pagination limits and exact schemas remain design decisions. S01–S18 overlap earlier requirements and are not independent new architectural decisions.
