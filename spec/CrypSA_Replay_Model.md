# CrypSA Replay Model Spec v0.1

Normative within scope; see [approved amendments](CrypSA_Contract_Amendments_v0.1.md).

## Reconstruction
Derived canonical state MUST be reconstructable from immutable [genesis](CrypSA_Genesis_Model.md), contiguous ordered canonical history, preserved historical definitions and compatible versioned consequence semantics. Genesis establishes sequence zero. A verified snapshot may accelerate reconstruction but does not replace these dependencies.

For sequence n, S(n) = Apply_version(S(n-1), E(n), D(n)), where D(n) denotes required historical dependencies. Equivalent inputs MUST yield semantically equivalent canonical state, not necessarily identical memory layout.

## Application and ordering
Apply resolved consequences in canonical_sequence order. Do not repeat historical eligibility validation against current rules. Verify record structure, universe, sequence, identity, integrity and supported semantics. Missing, conflicting, corrupted or unsupported records/dependencies MUST fail closed; no silent skipping, truncation or default substitution. Identical duplicate delivery must not cause duplicate application; conflicting duplicates are errors. Replay is not arbitrary repeated application of a consequence to an already advanced state.

Application MUST be deterministic and free of external side effects. No implicit clock, randomness or mutable external dependencies. Canonical quantities initially use bounded checked integers; widths, overflow behavior, rounding, identity comparison, null/missing and canonical encoding are specified in SPEC02. Invalid arithmetic must not silently wrap. Local experience need not be deterministic.

## Equivalence
Incremental application MUST equal full replay at the same history boundary. Normalized canonical state exports enable independent semantic comparison; digests are comparison aids, not proof of correct interpretation. Scoped replay is deferred; any future scoped reconstruction MUST equal the corresponding projection of full replay, including dependency closure.

## Recovery and verification
Invalid snapshots are discarded; reconstruct from valid history and required historical dependencies when available. Otherwise fail closed. Missing required history or dependencies blocks reconstruction. Test repeated replay, incremental equivalence, malformed sequences, missing definitions, unsupported semantics, historical rule changes, numeric bounds, locale independence, no external effects and independent implementations. See [Snapshot Model](CrypSA_Snapshot_Model.md) and [Versioning](CrypSA_Spec_Version.md).

## Explanatory reconstruction walkthrough (non-normative)

Full reconstruction starts at immutable genesis, resolves required historical definitions and semantics, and applies each verified canonical record in sequence. Bootstrap creation occurs through accepted records, not implicit initial objects. Incremental reconstruction starts at a verified boundary and applies the contiguous tail.

For example, a station placement records a resolved debit of 50 ore. Replay applies that debit using the historical consequence semantics even if the current placement price is 75. It does not resubmit the original purchase for eligibility evaluation.

Repeated full replay from the same inputs should produce equivalent canonical projections. This is distinct from applying a debit twice to an already advanced projection. Duplicate delivery is handled by sequence and record identity; conflicting duplicates block reconstruction.

| Failure | Illustrative recovery |
| --- | --- |
| Missing sequence | Obtain the required record before advancing |
| Conflicting or corrupt record | Block reconstruction and recover verified inputs |
| Invalid snapshot | Discard it and reconstruct from valid history |
| Missing historical definition | Recover the exact dependency, not a substitute |
| Unsupported consequence semantics | Use a compatible interpreter or fail closed |

Replay verifies structure and integrity even though it does not repeat historical eligibility checks. Applying records must not trigger external payments, notifications or other external effects.

Snapshot frequency, event count and application complexity influence reconstruction cost. Incremental application and verified checkpoints can reduce work. Future object or region reconstruction must account for dependencies outside the requested scope and match the corresponding full projection; filtering events by target alone is insufficient. Performance remains a measurement question.

Observer reconciliation uses reconstructed canonical consequences and correlated outcomes to reassess predictions. Local simulation and presentation need not reproduce identical experiences. See [Consistency Model](CrypSA_Consistency_Model.md).
