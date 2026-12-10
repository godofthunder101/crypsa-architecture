# SPEC01J8B.6B — Supplemental negative coverage

Candidate test design; no execution. Supplements [traceability](SPEC01J7_Traceability.md) and [approved contracts](../CrypSA_Contract_Amendments_v0.1.md). N IDs are additional fixture obligations or refinements, not replacements for the 100 original IDs. Gate means earliest applicable feature stage; exact bytes, limits and precedence await SPEC02/DESIGN01.

| ID | Decision / group | Gate | Stimulus | Required observable result |
|---|---|---|---|---|
| N01 | D02 C01,C05 | DEV01 | Omit each required candidate field individually; wrong type or malformed nested field | No acceptance; classify according to safe binding and schema contract |
| N02 | D03 C05,C07 | DEV01 | Oversized or unbindable input | Bounded intake failure; no canonical change or invented terminal binding |
| N03 | D05 C04 | DEV01 | Retry same semantic intent with changed informational timestamp or transport metadata | Original outcome; no additional record |
| N04 | D03 C02,C05 | DEV01 | Unauthorized principal requests another principal's outcome or explanation | No protected outcome disclosure; original binding intact |
| N05 | D03 C05,C14 | DEV02 | Conflict without evidence required for conflict_lost | No unsupported conflict_lost classification |
| N06 | D03 C06,C35 | DEV01 | Missing required rule; monitoring enabled | Fail closed operationally; monitoring cannot authorize acceptance |
| N07 | D04 C07,C17 | DEV01; durable DEV03 | Observe history/outcome before commit; force rollback | No premature accepted outcome, publication or consumed sequence |
| N08 | D05 C19 | DEV03 | Restart after durable rejection and retry after many intervening submissions | Original rejection retained; no new canonical effect |
| N09 | D07 C09 | DEV01 | Attempt bootstrap operation after closure, including restart at DEV03 | No reopening or bypass; history unchanged |
| N10 | D06 C26,C27 | First object identity use; expanded DEV07 | Reuse destroyed ID or mutate destroyed target | No new effect; historical reference remains resolvable |
| N11 | D07 C28,C29 | First genome use | Mutate nested published definition through input or inspection alias | Historical definition and reconstructed state unchanged |
| N12 | D08 C11,C12 | DEV01 | Missing dependency, corrupt record, overflow or implicit nondeterministic dependency | Fail closed; no fabricated projection or external effect |
| N13 | D09 C24,C25 | DEV05 | Snapshot has valid self-digest and correct prefix metadata but wrong derived state, without trusted provenance | Reject checkpoint; reconstruct from verified history |
| N14 | D09 C24 | DEV05 | Sequence-zero checkpoint has incorrect genesis sentinel or digest | Reject checkpoint; no false history membership |
| N15 | D11 C21,C22 | DEV04 | Reverse delivery, conflicting duplicate and missing prefix; outcome arrives independently | No advancement over gap/conflict; correct correlation and recovery |
| N16 | D11 C16 | DEV02 | Reject prerequisite prediction with dependent speculative changes | Reassess dependent predictions; canonical history unchanged by prediction |
| N17 | D11 C02,C06 | First evidence-dependent action | Forge consequential time or proximity evidence | No acceptance based solely on untrusted claim |
| N18 | D11 C23; DEV06 | DEV06 | Human/AI inspection or action requests with equivalent and unauthorized principals | Equivalent authorized semantics; no privileged mutation or disclosure; lens not security control |
| N19 | D10 C32 | DEV08 reconstruction; continuation if implemented | Reconstructed package lacks ledger or exclusive authority transfer | Reconstruction does not enable acceptance authority |
| N20 | D10 C31,C32 | Clone extension if implemented | Attempt clone using source universe identity or missing provenance | Reject unsafe clone; source history unchanged |
| N21 | D12 all | Every gate | Evidence missing, failed or fixture revision mismatched | No passing gate or maturity promotion |

## Test oracle rules

For rejected or failed attempts, compare canonical record count, sequence, resolved projection and relevant prior outcome bindings before/after. A valid terminal rejection may add an operational outcome; do not require all storage bytes unchanged. For uncertain commits, resolve the durable outcome before asserting whether history changed. Use independent expected results and preserve failure evidence. Exercise mutation of guards where practical to show fixtures detect the prohibited behavior.

No new wire error codes, numeric limits, retention policies or features are selected. Conditional extension fixtures are not mandatory implementation scope. N01–N21 overlap existing scenarios intentionally; do not count them as 21 independent new requirements or executed tests.
