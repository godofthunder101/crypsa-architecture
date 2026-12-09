# CrypSA Transport Model Spec v0.1

Draft communication contract subordinate to canonical semantics and [approved amendments](CrypSA_Contract_Amendments_v0.1.md).

## Communication
Transport moves candidate requests, submission outcomes and committed canonical records. It does not determine canonical order, eligibility or authority. Local and remote deployment obey equivalent canonical contracts. Networks may lose, delay, duplicate or reorder messages.

## Submission and outcomes
Authenticate principal and protect message integrity; verify trusted validator identity. Specific protocols deferred. Receipt acknowledgment optional, never acceptance. Final outcome must be retrievable for safely identifiable authenticated submissions under the idempotency contract. Pending/unknown and operational failures are distinct from rejection. Retry same universe, submission ID and semantic content under same principal; changed content denied, other principal denied without disclosure. See [Consistency](CrypSA_Consistency_Model.md). Timeout is not rejection.

## Distribution
Publish only committed records. Outcome and canonical event delivery may occur independently in either order; correlate source_event_id. Apply contiguous canonical sequence, not arrival order. Identical duplicates do not reapply; conflicting records fail closed. Buffer gaps within implementation limits and request missing records; never apply past missing required prefix. Exactly-once canonical consequences do not require exactly-once delivery.

## Reconnect
Local simulation may continue disconnected but cannot establish new shared consequences without acceptance authority. On reconnect resolve pending submissions and obtain required history after last verified boundary, optionally using verified snapshot plus tail. Reassess dependent predictions. Convergence requires reachable trusted authority, eventual delivery, complete dependencies and compatible semantics.

## Limits
Bound intake, queues and payloads; exact flow control and wire schema deferred SPEC02. Initial full reconstruction profile assumes authorized access to required history; restricted reconstruction deferred. Lenses do not provide confidentiality. Transport performance remains unmeasured.
