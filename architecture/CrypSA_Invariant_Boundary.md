# CrypSA — Invariant Boundary

Architecture; normative behavior in [Validation](../spec/CrypSA_Validation_Model.md) and [Consistency](../spec/CrypSA_Consistency_Model.md).

The invariant boundary is the mandatory interface between proposed intent and canonical acceptance. No observer, adapter, lens, UI or administrative interface may bypass it. Validator alone extends immutable history through atomic acceptance; validation success alone does not establish a record.

Inputs include authenticated authority, candidate, consistent canonical context, versioned rules and explicit trusted evidence. Mandatory checks and resolved postconditions precede atomic commit. Equivalent inputs yield equivalent decisions and consequences. Rejection leaves history unchanged; operational failures and pending outcomes are distinct. Architectural invariants also require storage and replay enforcement.

Deployment may use function calls or remote messages without changing the contract. Replay consumes accepted records and reconstructs derived canonical state; other state need not be replay-derived. See [State Model](CrypSA_State_Model.md).

## Purpose and responsibilities

The boundary separates local experience from authoritative acceptance. An observer may animate an attempted action or predict its result without changing the shared universe. A read-only observer need not propose anything. The validator evaluates submitted intent, not the observer's claim that a consequence already occurred.

## Inputs and checks

- Candidate envelope and authenticated principal: identify the attempted action and bind the submission to its authorized actor.
- Consistent canonical context: derive relevant ownership, identities, resources and dependencies from genesis and accepted history.
- Applicable versioned rules and trusted evidence: establish the validation semantics and any required verified facts.

Schema, identity, authorization, domain rules and mandatory preconditions are checked before resolved consequences and postconditions. Omitting a precondition from a candidate cannot waive a mandatory check. Equivalent inputs include equivalent rules, authority and trusted evidence, not merely equal payloads.

## Outcomes and ordering

Illustrative example: an observer proposes claiming an unowned tile. If authorized and valid, the validator resolves ownership and commits the canonical event, sequence and terminal outcome together. If another accepted claim already owns the tile, the applicable rule determines rejection. The losing submission does not consume a sequence.

A committed acceptance differs from a successful preliminary validation. A definitive rejection has a machine-readable code; pending outcomes and operational failures are not domain rejections. Retry resolution must respect principal and semantic content binding.

The canonical sequence establishes a contiguous authoritative order within one universe, beginning after genesis at zero. Delivery order and observer clocks cannot replace it. Observers, adapters and lenses cannot insert, modify or reorder accepted history.

## Relationship to replay and deployment

Replay applies recorded consequences under preserved historical semantics, checking integrity and supported versions rather than re-evaluating historical eligibility under current rules. Storage and replay must also enforce their respective invariants; the intake boundary alone is insufficient.

A local function call, host message interface or remote service endpoint can implement the same logical boundary. Deployment changes location, not authority. A local volatile implementation does not imply durable acceptance.

## Related documents

- [Observer model](CrypSA_Observer_Model.md)
- [Invariant types](CrypSA_Invariant_Types.md)
- [Invariants and design space](CrypSA_Invariants_and_Design_Space.md)
- [Event model](../spec/CrypSA_Event_Model.md)
- [Replay model](../spec/CrypSA_Replay_Model.md)
