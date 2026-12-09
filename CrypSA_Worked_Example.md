# CrypSA Worked Example

> Illustrative note: This document is illustrative.  
> For authoritative behavior, see `spec/`.

---

This example demonstrates the runtime model described in:

→ architecture/CrypSA_Runtime_Model.md

This example also uses concepts from:

→ CrypSA_In_5_Minutes.md  
→ CrypSA_Terminology_Primer.md  

For formal responsibility boundaries, see:

→ architecture/CrypSA_Boundary_Definitions.md

For a minimal executable version of this example, see:

→ implementation/CrypSA_Minimal_Runtime_Walkthrough.md

For how this example translates to infrastructure design, see:

→ architecture/CrypSA_Infrastructure_Implications.md

You should be familiar with:

* validator
* canonical event history
* observer

---

## 📜 Authority Level

The `/spec` directory is the **authoritative definition of runtime behavior**.

This document demonstrates how the system behaves using the runtime model.  
The spec defines how it must behave.

If there is any conflict, **the spec takes precedence**.

---

## What This Example Shows

This walkthrough demonstrates the runtime model in action:

* a local action  
* becomes a candidate event  
* crosses the invariant boundary  
* if accepted, becomes canonical and is appended to canonical event history  
* is applied through replay to derive state  
* and is reconciled by observers  

👉 For the full runtime flow, see:  
→ architecture/CrypSA_Runtime_Model.md

---

## 📊 Runtime Flow Overview

```mermaid
flowchart LR

A[Observer Action] --> B[Local Prediction]
B --> C[Observer Creates Candidate Event]
C --> D[Submit to Validator]

D --> E[Validation]

E -->|Eligible| T[Atomic Acceptance]
T -->|Committed| F[Canonical Event History]
E -->|Rejected| G[Rejection Result]

F --> H[Replay]
H --> I[Derived Canonical State]
F --> J[Canonical Event Distribution]

J --> K[Observer Reconciliation]
G --> K
```

> This diagram illustrates the runtime model.
> For the authoritative conceptual flow, see:
> → architecture/CrypSA_Runtime_Model.md

---

## Scenario

A player places a mining station on an empty tile.

---

## Initial Canonical State

Derived via replay:

* tile_42 → empty
* player_A → resources = 100

Observers have reconstructed this state locally.

---

# Phase 1 — Local Action (Observer)

The player performs:

> Place mining station on tile_42

The observer:

* applies a **local prediction**
* shows the structure immediately
* marks the action as **pending**

At this point:

* local state ≠ canonical state
* no shared change has occurred

---

# Phase 2 — Candidate Event Creation

The observer creates a **candidate event** (not yet canonical):

```text
schema_version = illustrative_v1
universe_id = universe_A
event_type = place_structure
actor_id = player_A
target_ids = [tile_42]

payload = {
  structure_type: mining_station,
  proposed_object_id: station_001
}

precondition_refs = []

event_id = evt_001
```

This event represents **intent**, not reality.

---

# Phase 3 — Submission

The observer submits the candidate event to the validator.

State at this moment:

| Layer     | State                             |
| --------- | --------------------------------- |
| Local     | mining_station placed (predicted) |
| Canonical | tile_42 still empty               |

---

# Phase 4 — Validation (Validator)

The event crosses the **invariant boundary**.

The validator evaluates the candidate event through validation.

👉 For how validation fits into the full runtime model, see:
→ architecture/CrypSA_Runtime_Model.md

---

# Phase 5 — Validation Outcome (Accepted)

The validator independently checks identity, authorization, occupancy and the rule-defined cost of 50, then resolves consequences and atomically commits the event, sequence and terminal outcome.

If accepted, an event becomes canonical and is appended to canonical event history.

Illustrative resolved record (not a finalized wire schema):

```text
schema_version = illustrative_v1
event_version = illustrative_v1
universe_id = universe_A
source_event_id = evt_001
event_type = structure.placed
actor_id = player_A
target_ids = [tile_42, station_001, player_A]
payload = { object_id: station_001, genome: mining_station_v1, owner: player_A, tile: tile_42, resource_debit: 50 }
canonical_event_id = canon_1203
canonical_sequence = 1203
accepted_at = timestamp
```

This event is now **canonical**.

---

# Phase 6 — Replay and Derived State

Replay applies canonical events from canonical event history in `canonical_sequence` order.

Derived canonical state updates:

* tile_42 → mining_station
* player_A resources → 50

> Derived canonical state is a projection of canonical event history. It is not the source of truth.

---

# Phase 7 — Distribution

The canonical event is distributed to observers.

---

# Phase 8 — Observer Reconciliation

Each observer compares:

* local predicted state
* canonical event

---

## Case A — Prediction Matches

* no visible change
* pending marker cleared

---

## Case B — Prediction Differs

* local state is corrected
* invalid objects removed
* canonical state applied

---

## Adapter and Lens Interpretation

After reconciliation:

* adapters reshape data
* lenses interpret meaning
* UI renders the result

```text
Canonical Event → Adapter → Lens → UI
```

---

# Alternative Scenario — Conflict

Two players attempt to place on tile_42.

---

## Validator Behavior

* evaluates both candidate events
* commits the first eligible event in canonical order
* the second event does not become canonical and does not enter canonical event history

---

## Rejection Result

```text
result = rejected
reason = invariant_violation
```

---

## Observer Reconciliation

Rejected observer:

* removes predicted structure
* updates to canonical state via replay

---

# What This Demonstrates

* actions are proposals, not guarantees
* the validator defines what becomes canonical
* canonical event history is the source of truth
* observers may temporarily diverge
* reconciliation restores consistency

---

# Relationship to Specs

This example corresponds to:

* Runtime Model → overall flow
* Event Model → candidate event structure
* Validation Model → validation stages
* Consistency Model → reconciliation
* Replay Model → reconstruction

---

# One Sentence Summary

A local action becomes a candidate event, the validator evaluates it, if accepted, an event becomes canonical and is appended to canonical event history, and observers reconcile their local prediction to that shared history
