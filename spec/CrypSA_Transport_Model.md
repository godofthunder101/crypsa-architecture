# CrypSA Transport Model Spec v0.1

Draft communication contract subordinate to canonical semantics and [approved amendments](CrypSA_Contract_Amendments_v0.1.md).

## Communication
Transport moves candidate requests, submission outcomes and committed canonical records. It does not determine canonical order, eligibility or authority. Local and remote deployment obey equivalent canonical contracts. Networks may lose, delay, duplicate or reorder messages.

## Submission and outcomes
Authenticate principal and protect message integrity; verify trusted validator identity. Specific protocols deferred. Receipt acknowledgment optional, never acceptance. Committed terminal outcomes must be retrievable by the authorized bound principal under the idempotency contract; pending or unbindable requests need not have a terminal outcome. Pending/unknown and operational failures are distinct from rejection. Retry same universe, submission ID and semantic content under same principal; changed content denied, other principal denied without disclosure. See [Consistency](CrypSA_Consistency_Model.md). Timeout is not rejection.

## Distribution
Publish only committed records. Outcome and canonical event delivery may occur independently in either order; correlate source_event_id. Apply contiguous canonical sequence, not arrival order. Identical duplicates do not reapply; conflicting records fail closed. Buffer gaps within implementation limits and request missing records; never apply past missing required prefix. Exactly-once canonical consequences do not require exactly-once delivery.

## Reconnect
Local simulation may continue disconnected but cannot establish new shared consequences without acceptance authority. On reconnect resolve pending submissions and obtain required history after last verified boundary, optionally using verified snapshot plus tail. Reassess dependent predictions. Convergence requires reachable trusted authority, eventual delivery, complete dependencies and compatible semantics.

## Limits
Bound intake, queues and payloads; exact flow control and wire schema deferred SPEC02. Initial full reconstruction profile assumes authorized access to required history; restricted reconstruction deferred. Lenses do not provide confidentiality. Transport performance remains unmeasured.

## Explanatory communication guide (non-normative)

The communication model prioritizes correct canonical reconstruction over identical real-time observer experience. Local calls, request/response messaging, polling and streamed delivery are possible implementations. Transport conveys intent and results; it does not decide eligibility or assign canonical sequence.

### Message roles

| Message | Illustrative purpose |
| --- | --- |
| Candidate submission | Request canonical interaction under an authenticated principal |
| Receipt acknowledgment | Optional indication of receipt, not acceptance |
| Submission outcome | Correlate pending or terminal decision with the bound request |
| Canonical record | Convey committed resolved consequences |
| Catch-up request | Recover records after a verified boundary |
| Snapshot and tail | Accelerate verified reconstruction when supported |

A read-only observer does not need a submission queue. An interactive observer can track pending requests and reconcile their outcomes separately from its canonical delivery cursor.

### Retry and delivery example

An observer submits a tile claim and receives no response. It retries the same bound submission, not a new attempt with a new identifier. If acceptance already committed, the original terminal outcome is returned without another canonical consequence. If the canonical record arrives first, its source submission identity supports correlation; missing outcome information can still be retrieved.

Receiving sequence 12 before 11 does not authorize applying 12. Buffer within configured limits or recover the required records. Equivalent duplicates do not cause repeated effects; conflicting records require failure handling rather than arbitrary selection.

### Reconnect and resynchronization

After temporary disconnection, recover the required contiguous history from the last verified boundary and resolve pending submissions. A verified snapshot and contiguous tail may accelerate reconstruction. Local simulation may continue under product policy while disconnected, but independent shared-world acceptance is not authorized by disconnection.

### Operational and security tradeoffs

Packet loss, duplication, variable latency and reordering require bounded queues, retry handling and recovery. Exact backpressure, rate limits, prioritization, authentication and wire encodings remain design work. Message integrity, trusted authority and authorization are separate from presentation filtering. Outcome disclosure must respect principal binding.

Batching and compression may reduce overhead; prioritization may improve responsiveness without changing canonical application order. Measure payload sizes, event rates, latency, catch-up cost and reconciliation overhead before claiming advantages. Convergence is conditional, not guaranteed across permanent disconnection or missing dependencies.

See [Runtime Specification](CrypSA_Runtime_Spec_v0.1.md), [Snapshot Model](CrypSA_Snapshot_Model.md) and [Observer Model](../architecture/CrypSA_Observer_Model.md).
