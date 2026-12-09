# CrypSA Snapshot and Replay

## Purpose

This diagram shows how CrypSA reconstructs current derived canonical state using:

* a snapshot
* the canonical event tail after that snapshot

It illustrates how CrypSA avoids replaying from genesis while keeping canonical event history as the source of truth.

For the authoritative conceptual flow of the system, see:

→ ../architecture/CrypSA_Runtime_Model.md

---

## Diagram

> This diagram illustrates snapshot and replay within the CrypSA runtime model.
> It does not define runtime behavior or event flow.
> For the authoritative conceptual flow, see:
> → ../architecture/CrypSA_Runtime_Model.md

```mermaid
flowchart LR

A[Genesis + History + Historical Semantics] --> B[Create Snapshot at canonical_sequence N]

B --> C[Observer Connects or Reconnects]
C --> D[Verify Snapshot Integrity, Prefix and Derivation]
D -->|Invalid| X[Rebuild from Valid History]
X --> H

A --> E[Fetch Events After canonical_sequence N]

D -->|Verified| F[Apply Snapshot State]
E --> G[Replay Event Tail]

F --> G
G -->|Apply Ordered Tail| H[Reconstructed Derived Canonical State]

H --> I[Observer Reads State or Optionally Simulates]
````

---

## How to Read This

### 1. Canonical Event History Is the Source of Truth

Canonical event history defines what is real.

Canonical evolution is recorded through atomic acceptance within immutable genesis and historical semantics.

Snapshots do not replace history.

They are:

> cached reconstruction points

---

### 2. Snapshot Captures a Known State

A snapshot:

* is derived from canonical event history
* captures derived canonical state at a specific canonical_sequence
* binds universe, sequence, last event, prefix digest, genesis, schema, dependencies and state digest

This allows:

> Snapshot + event tail (events after the snapshot) = current derived canonical state

---

### 3. Observer Loads Snapshot

When an observer connects or reconnects, it can:

* load a verified snapshot; discard invalid snapshots and rebuild from valid history
* avoid replaying from genesis

---

### 4. Replay Applies the Event Tail

The observer fetches and applies events after the snapshot position.

These events were previously accepted through validation and appended to canonical event history.

Replay applies them deterministically in canonical_sequence order to reconstruct current derived canonical state.

---

### 5. Simulation Continues

Once reconstructed:

* the observer has up-to-date derived canonical state
* local simulation may resume

---

## Key Insight

> Snapshots improve practicality.
> Canonical event history remains the source of truth.

And:

> derived canonical state depends on genesis, committed events and preserved historical semantics

---

## Relationship to Architecture

This diagram reflects:

* **Truth** → canonical event history (extended through atomic acceptance)
* **Reconstruction** → replay + snapshot
* **Experience** → observer simulation

Snapshots are an optimization, not a source of truth.

---

## Relationship to Specs

This diagram maps to:

* `spec/CrypSA_Replay_Model.md`
* `spec/CrypSA_Snapshot_Model.md`
* `spec/CrypSA_Runtime_Spec_v0.1.md`

---

## One Sentence Summary

CrypSA uses snapshots as cached reconstruction points, allowing observers to load a known state and replay only the remaining events in canonical_sequence order, while canonical event history—extended through atomic acceptance—remains the authoritative source of truth.
