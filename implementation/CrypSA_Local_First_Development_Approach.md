# CrypSA Local-First Development Approach

---

## ⚠️ Implementation Guidance (Non-Authoritative)

This document provides example implementation approaches for CrypSA.

👉 These patterns are not required, but are recommended to maintain clear architectural boundaries.

👉 CrypSA defines invariants and behavior through the `/spec` directory.

👉 Implementation details may vary based on product requirements.

---

## Purpose

This document provides a recommended development approach for building CrypSA systems.

The core idea is:

> start with a local validator, prove the architecture, then move to a remote validator later

This approach reduces implementation complexity while preserving the full CrypSA model from the start.

It is an implementation strategy, not a runtime specification.

---

## Relationship to Minimal Validator

This document assumes you are building:

→ [Minimal validator](minimal_validator/CrypSA_Minimal_Validator_v0.1.md)

Follow this document alongside the minimal validator implementation.

---

## Core Principle

CrypSA defines the validator as a **role**, not a location.

Because of this, a system can begin with:

* an observer
* a validator
* canonical event history (ordered via `canonical_sequence`)

all running locally, while still following the real architecture.

This means:

> local-first development is not a shortcut — it is a valid CrypSA deployment.

---

## Why Local-First Matters

Building a CrypSA system directly as a networked deployment introduces multiple layers of complexity simultaneously:

* validation logic
* event flow
* replay correctness
* reconciliation
* transport and networking
* reconnection and resynchronization

A local-first approach allows these concerns to be introduced in stages.

It lets builders first prove:

* candidate events are correctly formed
* validation behaves correctly
* canonical event history is correct, append-only, and ordered via `canonical_sequence`
* replay produces deterministic results based on canonical ordering
* observers reconcile properly

---

## The Recommended Sequence

Local Phase:

Observer → Validator → Atomic Acceptance → Canonical History → Replay (genesis + dependencies) → Observer

Remote Phase:

Observer → Authenticated Transport → Validator → Atomic Acceptance → Canonical History → Transport → Observer

---

### Step 1 — Start with a Local Validator

Begin with a minimal local deployment:

* observer and validator in the same process or machine
* canonical event history stored locally
* replay and derived canonical state functioning normally
* validation fully active
* invariant boundary explicitly enforced

#### You should implement:

* an in-process validator
* an append-only canonical event history
* a validation pipeline:

  * bounded intake, authentication, principal/content binding, consistent context, mandatory checks, resolved consequences and atomic acceptance
* deterministic replay that produces derived canonical state
* a simple observer that can submit candidate events

#### Result

At the end of this step, you should have:

* a working validator running locally  
* a canonical event history that can append events  
* replay producing derived canonical state  
* an observer capable of submitting candidate events  

---

### Step 2 — Validate the Architecture

Before introducing networking, confirm that the CrypSA model works locally.

#### You should verify:

* submitting a candidate event triggers validation
* atomic acceptance commits resolved event, contiguous sequence and terminal outcome together
* `canonical_sequence` is assigned correctly
* replay produces the same derived canonical state every time
* rejected events do not affect canonical event history
* observer reconciliation corrects local prediction

---

### Step 3 — Introduce Remote Deployment

After DEV01 volatile core, DEV02 conflict/prediction and DEV03 durable recovery are verified, introduce DEV04 transport.

This may involve:

* host-based deployment
* or a dedicated remote validator

#### You should implement:

* a transport layer between observer and validator
* message-based submission of candidate events
* broadcast of canonical events
* replay-based synchronization on reconnect

---

## What Must Remain Stable

A correct CrypSA implementation preserves the following across deployment changes:

* observers submit candidate events
* validator exercises acceptance authority through atomic commit
* atomic acceptance commits resolved event, contiguous sequence and terminal outcome together
* canonical event history remains append-only
* canonical event history remains ordered via `canonical_sequence`
* replay remains deterministic and ordered via `canonical_sequence`
* derived canonical state remains reconstructable
* invariant boundary remains explicit

If these change when moving to a remote validator:

> the architecture is drifting

---

## Definition of Done (Local Phase)

You have successfully completed local-first development when:

* a candidate event can be submitted
* atomic acceptance commits resolved event, contiguous sequence and terminal outcome together
* `canonical_sequence` is assigned correctly
* replay produces deterministic derived canonical state
* observers reconcile correctly

---

## What Can Be Added Later

After the core system works locally, additional concerns can be layered in:

* network transport (e.g. WebSocket)
* session management
* reconnect handling
* remote authentication mechanisms (local principal binding is already mandatory)
* durable persistence strategies (DEV03 before DEV04 transport)
* snapshot distribution
* multi-observer synchronization

These are **deployment concerns**, not core architecture.

They should not be introduced before the runtime model is proven.

---

## Why This Helps Builders

Local-first development isolates complexity.

It allows builders to first solve:

* truth
* validation
* replay
* reconciliation

Then later solve:

* transport
* latency
* disconnection
* distributed synchronization

This prevents architectural confusion and reduces debugging complexity.

---

## Common Mistake to Avoid

Do not treat local mode as a “fake” or simplified mode.

Examples of incorrect approaches:

* bypassing validation because everything is local
* mutating canonical state directly
* skipping replay
* ignoring `canonical_sequence` or relying on local ordering
* letting observer/UI logic define truth

This does not align with CrypSA.

A local validator must behave exactly like a real validator, including:

* enforcing invariants
* assigning `canonical_sequence`
* maintaining canonical event history

---

## Relationship to Other Documents

This document complements:

* [Validator deployment](../architecture/CrypSA_Validator_Deployment_Model.md)
* [Minimal validator](minimal_validator/CrypSA_Minimal_Validator_v0.1.md)
* [Local-first design](CrypSA_Local_First_Design_Pattern.md)

This document defines the **recommended development path**.

---

## Key Insight

> First prove CrypSA locally. Then move the validator, not the architecture or canonical ordering model.

---

## Summary

The recommended CrypSA development approach is:

* start with a local validator
* validate the architecture locally
* introduce remote deployment later

This keeps the truth model stable while allowing complexity to be introduced in controlled stages.

---

## One Sentence Summary

CrypSA should be built local-first: start with a real local validator, prove validation and replay locally, then move to host-based or remote deployment without changing canonical truth or canonical ordering.

## Staged profile boundary

Follow [approved amendments](../spec/CrypSA_Contract_Amendments_v0.1.md). DEV01 is volatile, DEV02 adds conflicts and prediction, DEV03 demonstrates durability, DEV04 introduces transport, DEV05 snapshots. No local shortcut may bypass mandatory invariants or principal/content binding. Migration of an existing universe requires exclusive authority handover and operational ledger continuity.
