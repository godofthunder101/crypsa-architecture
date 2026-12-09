# CrypSA Quick Start for Engineers

> Intended audience: engineers who understand the core CrypSA idea and want to build a minimal working system.

---

## ⚠️ Implementation Guidance (Non-Authoritative)

This document provides example implementation approaches for CrypSA.

👉 These patterns are not required, but are recommended to maintain clear architectural boundaries.

👉 CrypSA defines invariants and behavior through the `/spec` directory.

👉 Implementation details may vary based on product requirements.

This document illustrates one possible way to structure a system that conforms to CrypSA.

---

## Purpose

This document provides a concise guide for building a minimal CrypSA-based system.

It is not a full introduction to CrypSA.

It focuses on:

* the smallest viable runtime loop
* the core components of a minimal CrypSA system
* how to go from concept → working system

---

## Minimal CrypSA System

A minimal CrypSA implementation can be built with:

* identity and object definitions
* canonical event history
* derived canonical state
* validation pipeline
* observer clients

Each part exists to protect canonical event history while allowing local simulation.

---

## Step 1 — Define Identity and Object Structure (Example Approach)

Every canonical object must have:

* a unique identity
* a structural definition (genome)
* a canonical event history (which may initially be empty)

Example:

```text
Object Identity: sword_1001  
Genome: sword_type_A  
```

The Mint (or equivalent system) defines:

* valid identities
* valid structural definitions

The key requirement:

> objects must be reconstructable from canonical inputs

---

## Step 2 — Define Minimal Event Types

Start with a very small set of events.

Recommended initial set: `claim_tile` intent and `tile.claimed` consequence after explicit bootstrap of a 4x4 grid and actors A/B. Expanded Mint and structure placement follow later.

## Step 3 — Store Canonical Event History

Canonical history records evolution within immutable genesis and historical semantics.

Example structure:

```text
CanonicalEvent
--------------
schema_version
event_version
universe_id
source_event_id
canonical_event_id
canonical_sequence
event_type
actor_id
target_ids
payload
accepted_at
```

The system should:

* append events in order
* maintain strict ordering via canonical_sequence
* avoid mutating history
* keep events inspectable

Avoid:

* treating world state as primary storage

---

## Step 4 — Maintain Derived Canonical State (via Replay)

The validator maintains a derived canonical state (typically cached) for:

* validation
* querying
* efficient lookup

Examples:

* tile occupancy
* ownership
* object lifecycle state
* resource counts

Important:

> derived canonical state is a computed view, not the source of truth

It is reconstructed via replay of canonical event history, typically applied incrementally in canonical_sequence order.

---

## Step 5 — Build the Observer

Observers reconstruct the world locally using:

* identity
* genome
* canonical event history
* snapshot + canonical event history replay (ordered via canonical_sequence)

Observers:

* simulate locally
* present the world
* gather user input
* track pending candidate events

👉 Observers do not define canonical truth

---

## Step 6 — Implement the Invariant Boundary

Every interaction must answer:

> Does this affect canonical event history?

All changes that affect canonical event history must pass through the invariant boundary.

Example:

```python
if affects_canonical_event_history(interaction):
    create_candidate_event(interaction)
else:
    process_locally(interaction)
```

Most interactions remain local.

Only meaningful changes become candidate events.

---

## Step 7 — Submit Candidate Events

When canonical event history is affected, the observer submits a candidate event.

Example structure:

```text
CandidateEvent
--------------
schema_version
universe_id
event_id
event_type
actor_id
target_ids
payload
precondition_refs
observer_time
```

Notes:

* `event_id` must be unique (used for idempotency)
* duplicate event_ids must not produce multiple canonical events
* `observer_time` is optional and informational only
* ordering is determined by canonical_sequence assigned by the validator

---

## Step 8 — Validate at the Acceptance Authority

The validator evaluates candidate events through a validation pipeline.

Validation must be deterministic for the same input and canonical context.

Typical stages:

* schema validation
* identity validation
* precondition validation
* invariant validation
* event-specific rule validation

Example:

```text
Authenticate and bind principal, universe, submission ID and semantic content.
Under consistent acceptance context, check existing outcome.
Validate mandatory identity, authorization, rules and preconditions.
Resolve consequences and check postconditions.
Return eligibility or a safely bound rejection; operational failure is distinct.
```

---

## Step 9 — Atomically Commit Acceptance

If validation succeeds:

* atomically commit resolved event, contiguous sequence and terminal outcome
* update derived canonical state via replay
* notify observers

Example:

```text
Within the same consistent acceptance transaction:
  commit resolved event + next contiguous sequence + terminal outcome
After commit:
  update projection or rebuild before further acceptance
  publish committed record and return outcome independently
If commit uncertain: resolve persisted outcome before retry
```

---

## Step 10 — Reconcile Observers

Observers receive canonical updates and reconcile their local simulation.

This may involve:

* confirming predictions
* correcting divergence
* rebuilding objects
* updating UI

Because reconstruction is deterministic:

> observers converge given reachable trusted authority, eventual delivery and complete compatible reconstruction inputs

---

## Determinism Guarantee

Given the same:

* canonical event history
* immutable genesis and compatible historical semantics and dependencies

replay must produce equivalent derived canonical state

---

## Minimal CrypSA Loop

```text
Reconstruct world via replay
→ Simulate locally
→ Interaction occurs
→ Invariant boundary check
→ Candidate event submission
→ Validator validation
→ Atomic commit of event, sequence and outcome
→ Derived canonical state reconstructed via replay
→ Observer reconciliation
```

---

## Validator Responsibility (Important)

The validator:

* validates candidate events
* enforces invariants
* maintains canonical event history

The validator does **not**:

* own observer simulation or prediction (trusted authoritative simulation is permitted where required)
* control user experience

> The validator controls truth, not simulation

---

## What This Minimal System Omits

This quick start intentionally excludes:

* large-scale performance concerns
* anti-cheat systems
* distributed shards
* branch merging
* advanced validation strategies
* complex lens systems
* full persistence strategies

These are added later.

---

## Recommended First Demo

### Grid Tile Claim

Why:

* simple
* visible
* conflict-prone
* easy to validate

---

### Object Transfer (Optional Next Step)

Why:

* demonstrates ownership rules
* demonstrates rejection cases
* tests invariant enforcement

---

## Summary

A minimal CrypSA system typically includes:

* identity and structural definitions
* canonical event history
* derived canonical state
* observer reconstruction
* invariant boundary checks
* validator-side validation

With these, a persistent event-driven system can be built.

---

## One Sentence Summary

A minimal CrypSA system allows observers to simulate locally while a validator validates candidate events; if accepted, an event becomes canonical and is appended to canonical event history, which is then used to reconstruct derived canonical state via deterministic replay across all observers.

## Engineering entry conditions and semantic access

Complete SPEC02 and DESIGN01 before implementation. All examples are illustrative. DEV01 volatile core, DEV02 conflicts/prediction, DEV03 durable recovery, DEV04 transport, DEV05 snapshots, DEV06 semantic workshop, DEV07 expanded Mint, DEV08 independent replay. See [approved amendments](../spec/CrypSA_Contract_Amendments_v0.1.md) and [traceability](../spec/conformance/SPEC01J7_Traceability.md).

Expose stable semantic action discovery, action descriptions, authorized universe/object/history/outcome/observer inspection and ordinary candidate submission. Human and AI operators share the same authority boundary. Inspection must not expose mutable aliases or unauthorized data; lenses are not access control. Provide machine-readable outcomes and human-readable summaries, explicit pending/unknown status, correlation IDs and reproducible evidence. No JSON digging should be necessary for routine workshop operations. These are proposed DEV06 interface responsibilities, not finalized API names. Earlier stages should preserve headless testability. No privileged debug mutation in production; isolate fault injection.
