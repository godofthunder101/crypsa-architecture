# SPEC01J8B.6C — Fault injection and recovery

Candidate verification guidance, not executed tests. Follow [approved contracts](../CrypSA_Contract_Amendments_v0.1.md), [traceability](SPEC01J7_Traceability.md) and [negative coverage](SPEC01J8B6_Negative_Coverage.md). F identifiers refine existing obligations.

## Acceptance and durable recovery

Use a pinned baseline with known genesis, history, projection, ledger and independently specified candidate effects. A means complete committed acceptance; B means no committed acceptance. For an eligible candidate interrupted at an uncertain commit boundary, only A or B is permissible after recovery, never partial effects. Resolve persisted outcome before retry. A retry of B may establish one new acceptance if still eligible; A returns the original outcome. For rejection, the analogous atomic alternatives are complete bound rejection or no committed rejection; neither adds history.

| ID | Gate / groups | Injection boundary | Expected result |
|---|---|---|---|
| F01 | DEV01 C07; DEV03 C17 | After validation, before commit | No canonical effect or sequence consumption |
| F02 | DEV03 C17 | During transaction writes | Atomic A or B after recovery |
| F03 | DEV03 C17,C19 | Commit call reports error with unknown outcome | Resolve A/B before reprocessing; no premature rejection |
| F04 | DEV03 C18 | After durable commit, before projection update | A; rebuild projection before further acceptance |
| F05 | DEV03 C18 | During projection rebuild | No acceptance against stale or partial context |
| F06 | DEV03 C19 | After acceptance commit, before response | A; retry returns original outcome |
| F07 | DEV03 C19 | During rejection outcome commit or before rejection response | Complete rejection or absent outcome; retry safely resolves; no history change |
| F08 | DEV03 C17,C20 | Storage exhaustion or write failure | No false durable acknowledgment; resolve uncertainty if necessary |
| F09 | DEV03 C20 | Corrupt history, sequence or required dependency | Fail closed; no silent repair by inventing history |
| F10 | DEV03 C19,C20 | Missing or corrupt required operational ledger | Block unsafe continuation; do not reconstruct rejected outcomes from history |
| F11 | DEV03 C17,C18 | Repeated restart during recovery | Recover safely or remain blocked; no duplicate consequences |

## Delivery and reconstruction

| ID | Gate / groups | Injection | Expected result |
|---|---|---|---|
| F12 | DEV04 C21,C22 | Drop outcome, deliver canonical record | Correlate and recover outcome without reapplying consequence |
| F13 | DEV04 C21,C22 | Deliver outcome, drop canonical record | Acceptance known; projection advances only after required records recovered |
| F14 | DEV04 C21 | Duplicate, reorder and conflict canonical records | Deduplicate equivalent records; recover gaps; fail closed on conflict |
| F15 | DEV04 C22 | Disconnect during catch-up; reconnect repeatedly | Restore verified prefix and resolve pending outcomes when dependencies available |
| F16 | DEV04 C21,C23 | Interrupt session or change unauthorized principal | No session-derived authority or protected outcome disclosure |
| F17 | DEV05 C24,C25 | Interrupt snapshot creation or delivery | Incomplete checkpoint not used; valid history remains available |
| F18 | DEV05 C24,C25 | Wrong prefix, genesis, dependency or derived state | Reject invalid checkpoint; reconstruct from valid history |
| F19 | DEV05 C24,C25 | Snapshot invalid and required history unavailable | Fail closed; do not fabricate state |
| F20 | DEV08 C31,C32 | Interrupt package transfer or remove required dependency | No successful reconstruction claim; no acceptance authority conferred |

## Injection method and evidence

DESIGN01 selects storage and declares failure model (process termination, OS crash, power loss, media failure are distinct). Simulated exceptions are not evidence of power-loss durability. Use isolated disposable fixtures, deterministic barriers at logical boundaries, subprocess termination for process-crash claims, and storage-specific fault methods only where supported. Do not expose fault controls to production authority or ordinary semantic action interfaces. DEV01 tests only volatile in-process guarantees.

Record F ID and original groups/scenarios, exact injection point, observed trigger, seed/schedule, spec/build/fixture hashes, environment, failure model, pre/post history and ledger evidence, recovered projection, retry outcome and expected/actual classification. If injection was not reached, mark BLOCKED or NOT RUN, never PASS. Preserve failing artifacts. Test clean control runs and repeated recovery; use independent expected outcomes, not merely agreement between two calls to the same replay function.

Acceptance requires complete atomic effects, contiguous sequence, immutable prior history, correct outcome binding, no premature publication and equivalent reconstructed state. Safety failures stop the gate; recovery availability is assessed separately. Exact iteration counts, time bounds and platform-specific mechanisms remain DESIGN01/test design decisions. No new durability promise or implementation technology is selected here.
