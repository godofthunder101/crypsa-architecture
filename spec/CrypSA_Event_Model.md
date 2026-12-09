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
