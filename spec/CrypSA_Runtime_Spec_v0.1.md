# CrypSA Runtime Spec v0.1

Experimental candidate; normative within scope under [approved amendments](CrypSA_Contract_Amendments_v0.1.md). Not a production protocol.

## Roles and boundaries
Validator is logical acceptance authority, local or remote with identical canonical contracts. Server denotes deployment infrastructure. Observer consumes canonical reality; simulation, translation, interpretation, presentation and submission are optional capabilities. Adapters translate, lenses interpret, experience remains local. No role bypasses canonical acceptance. Validator may require trusted simulation evidence where domain rules require it, but does not own observer experience.

## Runtime lifecycle
Immutable [genesis](CrypSA_Genesis_Model.md) establishes sequence zero and bounded bootstrap authority. Candidate intent crosses invariant boundary; bounded intake, authentication, principal/content binding, consistent context, mandatory validation and resolved postconditions precede atomic acceptance. Successful validation alone is not acceptance. See [Event Model](CrypSA_Event_Model.md) for both record schemas and [Validation Model](CrypSA_Validation_Model.md) for outcomes and codes.

## Acceptance and persistence
One contiguous sequence per universe. Validator derives complete dependencies; initial reference serializes acceptance. Atomically commit event, sequence and terminal outcome; rejection records outcome without canonical event or sequence. Same principal, universe, submission ID and semantic content returns original terminal outcome; changed content denied, other principal denied without disclosure. Operational failure and uncertain commit are not rejection. Durable acknowledgment follows durable commit; volatile profile claims in-process guarantees only. Rebuild stale projections before validation. See [Consistency Model](CrypSA_Consistency_Model.md).

## Identity and reconstruction
Canonical creation establishes permanent identities and immutable genome references; destruction retains tombstones. See [Identity](CrypSA_Identity_Model.md) and [Genome](CrypSA_Genome_Model.md). Replay applies resolved consequences using genesis, ordered history and historical dependencies; no historical eligibility revalidation. Full snapshots required for complete initial profile, explicitly deferred in early milestones. See [Replay](CrypSA_Replay_Model.md), [Snapshots](CrypSA_Snapshot_Model.md), [Versioning](CrypSA_Spec_Version.md) and [Portability](CrypSA_Portability_Model.md). Operational ledger is not replay-derived canonical state.

## Observer reconciliation and transport
Apply records in sequence, deduplicate, recover gaps and correlate submission outcomes independently of event delivery. Predictions are provisional; rejection requires reassessment of dependent predictions. Reconnect restores required prefix and resolves pending submissions. Convergence conditional on reachable trusted authority, eventual delivery, compatible semantics and complete dependencies. See [Transport](CrypSA_Transport_Model.md). Lenses are not access controls.

## Profiles and non-goals
DEV01 volatile core; DEV02 conflicts/prediction; DEV03 durability; DEV04 transport; DEV05 snapshots; DEV06 semantic workshop; DEV07 expanded Mint; DEV08 independent replay. No full conformance claim until required contracts verified. Distributed authority, offline merge, dynamic genomes, scoped replay, arbitrary scripting and trustless verification deferred. Performance and domain suitability are experimental questions; hybrid authoritative simulation permitted. Exact schemas and wire contracts deferred SPEC02.
