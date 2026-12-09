# CrypSA Event Model Spec v0.1

Normative within its scope; see [approved amendments](CrypSA_Contract_Amendments_v0.1.md).

## Core principle
Candidate intent and canonical resolved consequences are separate records. Derived canonical state may be stored as a non-authoritative projection. History records accepted evolution within immutable genesis and historical semantics.

## Event structure
Candidate required fields:

| Field | Meaning |
|---|---|
| schema_version | Candidate envelope version |
| universe_id | Intended universe |
| event_id | Submission identity within universe |
| event_type | Requested action |
| actor_id | Claimed acting identity |
| target_ids | Intended targets, possibly empty |
| payload | Requested parameters |
| precondition_refs | Explicit assumptions, possibly empty |

observer_time MAY be present as informational metadata, never ordering authority. Authentication and authorization MUST independently verify actor claims. Mandatory checks apply even when preconditions are omitted from the list.

Canonical required fields:

| Field | Meaning |
|---|---|
| schema_version | Canonical envelope version |
| event_version | Historical consequence semantics version |
| universe_id | Canonical namespace |
| canonical_event_id | Immutable record identity |
| source_event_id | Originating submission identity |
| canonical_sequence | Contiguous universe order |
| event_type | Resolved consequence type |
| actor_id | Validated acting identity |
| target_ids | Affected identities |
| payload | Resolved consequences |
| accepted_at | Validator-assigned acceptance timestamp |

Exact types, encodings and bootstrap provenance are deferred to SPEC02. Candidate, canonical, consequence, genome and transport versions are distinct.

## Lifecycle
Creation → submission → authenticated validation → resolved eligible consequence → atomic acceptance → distribution → ordered replay. Successful validation alone is not acceptance. One accepted submission MUST produce one immutable canonical record, potentially containing multiple atomic effects. Rejection MUST NOT append a canonical record.

## Example
A request to place a mining station identifies the desired tile and definition. The validator resolves identity, occupancy, ownership and resource debit (for example 50 ore) into one accepted consequence. Later price changes do not change replay of that debit. Candidate-supplied costs are not authoritative.

## Idempotency
Submission identity is universe-scoped and bound to authenticated principal and semantic content. Identical retry returns original terminal outcome, including rejection. Changed content is denied without replacing the outcome; another principal is denied without disclosure. New ID is a new attempt. Informational observer time and transport metadata are excluded from semantic equality; consequential time must be explicit verified input. Exact equality deferred SPEC02.

## Guarantees
Canonical records MUST be immutable and append-only, ordered by canonical_sequence. Replay MUST apply resolved consequences using preserved historical dependencies and compatible semantics. No implicit mutable external dependencies. Unsupported historical semantics fail closed. See [Consistency](CrypSA_Consistency_Model.md), [Validation](CrypSA_Validation_Model.md) and [Replay](CrypSA_Replay_Model.md).

## Explanatory lifecycle and field examples (non-normative)

A candidate is a proposal, not an unfinished canonical record. Its lifecycle can include pending delivery, validation, an uncertain commit and resolution of a terminal outcome. A definitive rejection is an outcome associated with the submission, not a canonical event. A successful retry may retrieve an existing outcome without producing a new record.

Illustrative action names include place_object, destroy_object and transfer_item. These are examples, not a registered event vocabulary. A placement request might contain a desired position and a definition reference; its preconditions might express an expectation that a tile remains empty. The exact precondition representation is deferred to SPEC02. The validator independently checks occupancy and resolves the accepted identity and effects.

The canonical_event_id identifies the accepted record; source_event_id correlates it with the submission. canonical_sequence establishes order within the universe. accepted_at describes acceptance time, not an alternative ordering key. observer_time is informational and cannot establish eligibility for a time-dependent action without separately verified consequential evidence.

For example, a placement involving object creation, occupancy and resource debit has one accepted record containing the resolved effects. Replay uses those effects rather than recomputing a price from current rules. A rejected placement does not reserve a canonical sequence. A lost response is resolved through the bound submission outcome.

Actions such as camera movement or local animation need not produce candidates. The invariant boundary applies to proposed canonical changes, including those from authorized internal sources. See [Runtime Model](../architecture/CrypSA_Runtime_Model.md) and [Invariant Boundary](../architecture/CrypSA_Invariant_Boundary.md).
