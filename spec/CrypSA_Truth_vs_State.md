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

Candidate intent → validation → eligible resolved consequence → atomic acceptance → canonical record → replay. A definitively uncommitted transaction does not establish an accepted event. An uncertain commit MUST be resolved before reprocessing or reporting a terminal outcome. Rejection does not alter canonical history. Observers, adapters and lenses MUST NOT bypass acceptance.

## Common misinterpretations

* A database projection or snapshot is not authoritative merely because it is stored.
* Local or predicted state may diverge; equivalent canonical reconstruction at the same history boundary must agree.
* Replaying history does not repeat historical eligibility validation against current rules.

## Related documents

* [Event Model](CrypSA_Event_Model.md)
* [Validation Model](CrypSA_Validation_Model.md)
* [Replay Model](CrypSA_Replay_Model.md)
* [State Model](../architecture/CrypSA_State_Model.md)

## Explanatory rationale (non-normative)

The distinction concerns authority, not physical storage. A database may contain authoritative accepted records, immutable genesis, historical dependencies, materialized projections and operational records side by side. Their roles do not change because they share a storage engine.

For example, an inventory projection showing 50 ore is useful for a purchase check at the corresponding history boundary. Editing the projection to show 100 ore does not establish a canonical acquisition. A valid acquisition is represented by an accepted consequence and then reflected in the projection.

A derived projection is replaceable because it can be reconstructed from verified inputs. This does not imply that all data is disposable: local preferences and terminal rejection outcomes may have no representation in canonical history. Recovery is possible only when the necessary dependencies and operational records remain available.

A latest projection is not necessarily a consistent projection. A validator needs the appropriate consistent context for acceptance; observers may temporarily lag or predict ahead without gaining authority. Equivalent canonical projections at the same boundary are distinct from equivalent observer experiences.

This specification does not select storage engines, caching strategies, replay algorithms or presentation implementations. See [Snapshot Model](CrypSA_Snapshot_Model.md) for checkpoint requirements.
