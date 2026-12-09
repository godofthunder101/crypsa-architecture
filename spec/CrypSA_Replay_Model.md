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
Invalid snapshots are discarded; reconstruct from valid history. Missing required history or dependencies blocks reconstruction. Test repeated replay, incremental equivalence, malformed sequences, missing definitions, unsupported semantics, historical rule changes, numeric bounds, locale independence, no external effects and independent implementations. See [Snapshot Model](CrypSA_Snapshot_Model.md) and [Versioning](CrypSA_Spec_Version.md).
