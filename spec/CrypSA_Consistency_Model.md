# CrypSA Consistency Model v0.1

Normative within its scope; see [approved amendments](CrypSA_Contract_Amendments_v0.1.md).

## Ordering
Each universe MUST have one total contiguous canonical sequence. Genesis boundary is zero; first accepted record is one; next committed record is previous plus one. Rejection, rollback and retry consume no sequence. Observer time and delivery order are not authority.

## Conflict and atomicity
Validator derives complete read/write dependencies, including implicit resource, identity and rule dependencies. Compatible same-scope operations may both succeed. Initial reference serializes acceptance; optimized implementations MUST preserve equivalent serializable canonical outcomes. Validation and commit use consistent context through acceptance; no stale projection may be used. Partitioning cannot bypass global invariants; distributed authority deferred.

## Transaction
Authenticate and bind submission identity, recheck binding in transaction, validate consistent context, resolve effects, check postconditions, allocate sequence and append event plus terminal outcome atomically. A safely bound terminal rejection records its outcome without event or sequence; unbindable intake and operational failures are distinct. Commit is acceptance linearization point. No partial canonical effects. Durable mode acknowledges only after durable commit under declared failure model; volatile mode guarantees in-process semantics only.

## Idempotency
Same universe, submission ID, authenticated principal and semantic content returns original terminal outcome. Changed content denied without overwriting; other principal denied without disclosure. Concurrent identical bound retries yield one original terminal outcome; changed content or other principals cannot replace it. Initial ledger retains terminal outcomes for universe lifetime with bounded intake; production retention unresolved. Ledger is operational, not canonical history, and requires independent protection. Exact equality deferred SPEC02.

## Recovery
| Failure | Required behavior |
|---|---|
| Before commit or uncommitted write | No accepted consequence; rollback |
| Uncertain commit | Stop and reconcile before retry |
| After commit before projection | Rebuild or restore projection before validation |
| After commit before acknowledgment | Identical retry returns original outcome |
| After commit before broadcast | Catch-up restores missing records |
| Corruption or missing dependencies | Fail closed; no silent truncation |

Media loss outside declared failure model requires separate backup policy. Distribution occurs after commit. Exactly-once consequences do not imply exactly-once network delivery.

## Observer convergence
Observers apply records in canonical order, deduplicate and recover gaps. Acceptance response and event delivery may arrive independently; correlate provenance. Reassess dependent predictions after rejection. Reconnect resolves pending submissions and restores required prefix. Convergence is conditional on reachable trusted authority, eventual delivery, complete dependencies and compatible semantics. Canonical equivalence does not require identical local experience.

## Snapshots
Snapshots are non-authoritative checkpoints bound to universe and history prefix. Snapshot plus tail MUST equal full replay. See [Snapshot Model](CrypSA_Snapshot_Model.md).

## Tradeoffs
Serialization, ledger retention, history storage and reconciliation impose costs. Throughput, bandwidth and scalability advantages require measurement, not assumption.

## Explanatory consistency examples (non-normative)

Canonical consistency concerns agreement on accepted records; replay consistency concerns equivalent projections at the same boundary. Neither implies synchronized presentation or immediate delivery.

Two actors claiming the same exclusive tile cannot both establish ownership. Two independent placements in one region may both succeed if all dependencies and invariants permit. Transfers between regions may share a resource balance even when their destination objects differ. Region membership alone therefore cannot determine the conflict scope.

Partitioning by object, region or zone may help organize computation, but cross-scope operations still require atomic enforcement of all relevant constraints. Coordination protocols are future implementation options, not permission for temporary canonical invariant violations. A compensating event is a new accepted consequence, not a rewrite or excuse for invalid acceptance.

An observer receiving sequence 12 before 11 must recover the missing prefix before applying 12. Local prediction may continue subject to product policy; dependent predictions are reassessed after rejection. A permanently disconnected observer is not guaranteed convergence.

| Action | Consistency concern |
| --- | --- |
| Camera or UI change | Local experience |
| Predicted purchase | Provisional feedback and reconciliation |
| Accepted resource transfer | Atomic canonical effects |
| Duplicate network delivery | No duplicate application |

Potential benefits include flexible observers and inspectable history; costs include coordination, validation, recovery and reconciliation. Reduced synchronization overhead and scalable partitioning require measurement. See [Runtime Model](../architecture/CrypSA_Runtime_Model.md) and [Replay Model](CrypSA_Replay_Model.md).
