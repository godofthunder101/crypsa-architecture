# CrypSA Runtime Spec v0.1

Experimental candidate; normative within scope under [approved amendments](CrypSA_Contract_Amendments_v0.1.md). Not a production protocol.

## Roles and boundaries
Validator is logical acceptance authority, local or remote with identical canonical contracts. Server denotes deployment infrastructure. Observer consumes canonical reality; simulation, translation, interpretation, presentation and submission are optional capabilities. Adapters translate, lenses interpret, experience remains local. No role bypasses canonical acceptance. Validator may require trusted simulation evidence where domain rules require it, but does not own observer experience.

## Runtime lifecycle
Immutable [genesis](CrypSA_Genesis_Model.md) establishes sequence zero and bounded bootstrap authority. Candidate intent crosses invariant boundary; bounded intake, authentication, principal/content binding, consistent context, mandatory validation and resolved postconditions precede atomic acceptance. Successful validation alone is not acceptance. See [Event Model](CrypSA_Event_Model.md) for both record schemas and [Validation Model](CrypSA_Validation_Model.md) for outcomes and codes.

## Acceptance and persistence
One contiguous sequence per universe. Validator derives complete dependencies; initial reference serializes acceptance. Atomically commit event, sequence and terminal outcome; safely bound terminal rejection records outcome without canonical event or sequence. Same principal, universe, submission ID and semantic content returns original terminal outcome; changed content denied, other principal denied without disclosure. Operational failure and uncertain commit are not rejection. Durable acknowledgment follows durable commit under the declared failure model; volatile profile claims in-process guarantees only. Rebuild stale projections before validation. See [Consistency Model](CrypSA_Consistency_Model.md).

## Identity and reconstruction
Canonical creation establishes permanent identities and immutable genome references; destruction retains tombstones. See [Identity](CrypSA_Identity_Model.md) and [Genome](CrypSA_Genome_Model.md). Replay applies resolved consequences using genesis, ordered history and historical dependencies; no historical eligibility revalidation. Full snapshots required for complete initial profile, explicitly deferred in early milestones. See [Replay](CrypSA_Replay_Model.md), [Snapshots](CrypSA_Snapshot_Model.md), [Versioning](CrypSA_Spec_Version.md) and [Portability](CrypSA_Portability_Model.md). Operational ledger is not replay-derived canonical state.

## Observer reconciliation and transport
Apply records in sequence, deduplicate, recover gaps and correlate submission outcomes independently of event delivery. Predictions are provisional; rejection requires reassessment of dependent predictions. Reconnect restores required prefix and resolves pending submissions. Convergence conditional on reachable trusted authority, eventual delivery, compatible semantics and complete dependencies. See [Transport](CrypSA_Transport_Model.md). Lenses are not access controls.

## Profiles and non-goals
DEV01 volatile core; DEV02 conflicts/prediction; DEV03 durability; DEV04 transport; DEV05 snapshots; DEV06 semantic workshop; DEV07 expanded Mint; DEV08 independent replay. No full conformance claim until required contracts verified. Distributed authority, offline merge, dynamic genomes, scoped replay, arbitrary scripting and trustless verification deferred. Performance and domain suitability are experimental questions; hybrid authoritative simulation permitted. Exact schemas and wire contracts deferred SPEC02.

## Explanatory runtime guide (non-normative)

The runtime contract covers intent submission, validation, atomic acceptance, canonical recording, distribution, reconstruction and reconciliation. It is intended to support technical review and staged implementation, not to specify a production network protocol.

### Action classes and responsibilities

Camera movement, cosmetic previews, animation and interface changes may remain local. Object creation, placement, destruction, ownership transfer, upgrades and resource consumption require acceptance when they establish canonical consequences. These examples are not a registered action vocabulary. Authorized internal sources also follow the acceptance contract.

A read-only observer can reconstruct history without simulating or submitting actions. An interactive observer can additionally predict and reconcile. A validator can run in-process or remotely; servers can host transport or other infrastructure without being validators. Authoritative simulation may supply required domain evidence without controlling every observer's experience.

### Illustrative runtime flow

```mermaid
flowchart TD
    A["Candidate intent"] --> B["Bounded intake and authentication"]
    B --> C["Envelope and submission binding"]
    C --> D{"Existing bound outcome?"}
    D -->|Yes| O["Return existing outcome"]
    D -->|No| E["Consistent context and mandatory checks"]
    E --> F{"Domain decision"}
    F -->|Eligible| G["Resolve effects and check postconditions"]
    G --> H["Atomic acceptance"]
    F -->|Definitive rejection| I["Commit rejection outcome"]
    G -->|Definitive rejection| I
    H --> J["Committed canonical record"]
    H --> K["Terminal acceptance outcome"]
    I --> L["Terminal rejection outcome"]
    J --> M["Ordered reconstruction"]
    K --> N["Observer reconciliation"]
    L --> N
    M --> N
```

This diagram illustrates the normal domain paths, not exact rejection precedence or physical scheduling. Intake failures, binding denials and operational errors are separate paths. Uncertain commits require resolution before reprocessing. Terminal outcomes and accepted records can arrive independently. The governing validation and consistency specifications define the transaction boundary.

### Persistence and reconstruction

Canonical records, genesis and historical dependencies provide reconstruction inputs. Indexes, identity registries, materialized projections and verified snapshots can accelerate access. Operational outcome records require independent protection. Live incremental application must agree with full replay at the same boundary.

For example, a proposed structure placement can resolve creation, occupancy and a resource debit in one accepted record. The observer may predict the placement immediately but must reconcile against the actual resolved effects. Rejection does not consume a sequence; timeout alone does not establish rejection.

### Scope and applicability

Persistent construction, crafting and auditable resource systems are useful experimental workloads. High-frequency combat and physics-heavy products may need authoritative simulation and tighter latency controls. No categorical suitability or performance advantage has been demonstrated. Advanced anti-cheat, distributed sharding, offline branch merging and cryptographic trust proofs remain outside the initial profile.

See [Event flow](../diagrams/CrypSA_Event_Flow.md), [Runtime Model](../architecture/CrypSA_Runtime_Model.md) and [Invariant Boundary](../architecture/CrypSA_Invariant_Boundary.md).
