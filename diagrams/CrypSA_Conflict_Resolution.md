# CrypSA Conflict Resolution

## Purpose

This diagram shows how CrypSA resolves conflicting candidate events that target the same **conflict scope**.

Examples of conflict scope include:

* the same tile
* the same object
* the same inventory slot
* the same ownership target

In CrypSA v0.1:

> acceptance is serialized against consistent context; compatible actions may both succeed

For the authoritative conceptual flow of the system, see:

→ ../architecture/CrypSA_Runtime_Model.md

---

## Diagram

> This diagram illustrates conflict resolution within the CrypSA runtime model.
> It does not define runtime behavior or event flow.
> For the authoritative conceptual flow, see:
> → ../architecture/CrypSA_Runtime_Model.md

```mermaid
flowchart TD

A[Observer A submits candidate event] --> C[Validator derives complete read and write dependencies]
B[Observer B submits candidate event] --> C

C --> D[Evaluate against consistent canonical context]

D --> E[Validate candidate event]

E -->|Eligible| G[Resolve consequences]
E -->|Invalid| R1[Reject event]

G --> H[Atomic commit of event, sequence and outcome]
H --> I[Canonical event history]
I --> J[Observers receive canonical update]

J --> K[Observers reconcile]

R1 --> L[Return rejection result]
L --> K
````

---

## How to Read This

### 1. Conflicting Actions Arrive

Multiple observers submit actions affecting the same conflict scope.

Examples:

* placing on the same tile
* claiming the same object
* consuming a unique resource

---

### 2. Evaluation Uses Canonical Event History

The validator evaluates events against canonical event history at the moment of validation.

This ensures:

* incompatible consequences cannot both commit; compatible actions in the same scope may succeed
* validation is based on a stable and ordered history defined by `canonical_sequence`

---

### 3. Eligible Events Are Accepted

In v0.1:

* each action is evaluated against the context established by earlier commits
* acceptance order is recorded via contiguous `canonical_sequence`
* later conflicting events are rejected

---

### 4. Rejection Has a Defined Cause

Rejected events may fail because:

* the conflict was already resolved
* preconditions are no longer valid
* canonical event history changed before validation

Typical results include:

* `conflict_lost` (only when defined conflict evidence exists)
* `precondition_failed`

---

### 5. Observers Reconcile

After the canonical event is accepted:

* observers receive the update
* local predictions are confirmed or corrected
* observers converge under reachable trusted authority, eventual delivery and complete compatible dependencies

---

## Key Insight

> Conflict resolution is determined by validation against canonical event history, not by local simulation.

And:

> the validator defines which event becomes canonical within a conflict scope

---

## Relationship to Specs

This diagram maps to:

* `spec/CrypSA_Runtime_Spec_v0.1.md`
* `spec/CrypSA_Validation_Model.md`
* `spec/CrypSA_Consistency_Model.md`

---

## One Sentence Summary

When multiple observers submit conflicting actions, the validator evaluates them against canonical event history, assigns ordering via `canonical_sequence`, commits eligible actions and rejects incompatible actions whose constraints fail, and observers reconcile to the resulting derived canonical state.
