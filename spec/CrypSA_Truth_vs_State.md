# CrypSA Truth vs State

## Authority and purpose

This normative specification distinguishes the authoritative record from its projections. Read with [approved contract amendments](CrypSA_Contract_Amendments_v0.1.md).

## Core principle

Canonical event history is the authoritative record of universe evolution within immutable genesis and preserved historical semantics. Derived canonical state is a projection, not an independent source of truth.

## Truth

Accepted canonical records MUST be immutable, append-only and ordered by canonical_sequence within their universe. The validator is the acceptance authority; successful validation alone does not establish truth. Atomic acceptance establishes the record. Storage technology does not confer authority.

## State

Only derived canonical state MUST be deterministically reconstructable from genesis, ordered history and required historical dependencies. Observer-local simulation, speculative predictions, interpreted state, presentation state and operational state need not be replay-derived. None may independently establish canonical consequences.

Derived canonical state MAY be materialized, cached or discarded and reconstructed when required dependencies are available. Recovery is conditional on availability and integrity of those dependencies. Operational state, including the submission outcome ledger, may require independent persistence.

## Authority boundary

Candidate intent → validation → eligible resolved consequence → atomic acceptance → canonical record → replay. Failed commit does not establish an accepted event. Rejection does not alter canonical history. Observers, adapters and lenses MUST NOT bypass acceptance.

## Common misinterpretations

* A database projection or snapshot is not authoritative merely because it is stored.
* Local or predicted state may diverge; equivalent canonical reconstruction at the same history boundary must agree.
* Replaying history does not repeat historical eligibility validation against current rules.

## Related documents

* [Event Model](CrypSA_Event_Model.md)
* [Validation Model](CrypSA_Validation_Model.md)
* [Replay Model](CrypSA_Replay_Model.md)
* [State Model](../architecture/CrypSA_State_Model.md)
