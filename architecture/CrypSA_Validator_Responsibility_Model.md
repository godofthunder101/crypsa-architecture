# CrypSA Validator Responsibility Model

## Purpose

This document defines the role of the **validator** in a CrypSA system.

Validator behavior within the system is defined in the runtime model:

→ CrypSA_Runtime_Model.md

The validator is responsible for protecting the integrity of **canonical event history** by validating events, enforcing invariants, and maintaining that history.

---

## 📜 Authority Level

This document defines system structure and responsibilities.  
It does not define runtime behavior.

CrypSA documentation is structured across layers:

* `/spec` — authoritative definition of runtime behavior
* `/architecture` — system structure and conceptual models

If there is any conflict:

* spec takes precedence over architecture

---

## Core Principle

In CrypSA:

> The validator need not simulate the full world; trusted simulation evidence may be required.  
> The validator defines what becomes canonical.

Canonical event history is the source of truth.

The validator acts as:

* an event validator  
* an invariant enforcer  
* a canonical event recorder  
* an assigner of canonical ordering (`canonical_sequence`), where if accepted, an event becomes canonical and is appended to canonical event history  

Observers may simulate locally; authoritative simulation may supply required trusted evidence.  
The validator ensures all accepted events are valid.

For formal responsibility boundaries, see:

→ `CrypSA_Boundary_Definitions.md`

---

## Validator as a Role

In CrypSA, the validator is a **logical role**, not a specific machine.

It may run:

* **locally**, alongside an observer  
* **remotely**, as a separate system  

The responsibilities of the validator do not change based on where it runs.

> The validator defines what becomes canonical, regardless of deployment.

---

## Server (Deployment Term)

A **server** is deployment infrastructure. It may host a validator or other services.

---

## Architectural Position

CrypSA separates responsibilities into:

* **Truth** → immutable genesis, accepted history and historical semantics; validator acceptance authority  
* **Translation** → adapters  
* **Interpretation** → lenses  
* **Experience** → UI and local simulation  

The validator operates strictly in the **truth layer**.

It does not:

* own observer gameplay experience  
* interpret meaning  
* manage presentation  

For strict separation of these responsibilities, see:

→ `CrypSA_Boundary_Definitions.md`

---

## The Validator Model

This is a conceptual model, not a strict execution definition.

CrypSA separates canonical acceptance from observer experience; hybrid authoritative simulation is permitted.

Instead of computing the entire world, the validator:

1. receives candidate events  
2. validates them  
3. resolves consequences under consistent context
4. atomically commits event, sequence and terminal outcome, or records a safely bound terminal rejection without an event  

This defines the minimal validator loop.

New bound submissions cross the invariant boundary; identical bound retries return existing outcomes. Pending, unbindable and operational failures are distinct from terminal rejection.

The invariant boundary is defined in:

→ `CrypSA_Boundary_Definitions.md`

> The invariant boundary is the only point at which canonical event history may change.

---

## Core Responsibilities

### 1. Event Acceptance

The validator receives **candidate events** from observers.

Examples:

* crafting  
* upgrading  
* transferring  
* building  

Each event represents **intent**, not truth.

---

### 2. Validation and Invariant Enforcement

The validator validates events against:

* object existence  
* ownership rules  
* invariant constraints  
* rule compliance  
* resource requirements  

Invariants define what must always be true.

If an event violates invariants:

→ it is rejected  
→ it never becomes canonical  

---

### 3. Canonical Event Recording

If accepted, an event becomes canonical and is appended to canonical event history.

This includes:

* assignment of canonical ordering (`canonical_sequence`)  
* recording of the canonical event  

This history defines:

* object creation  
* state changes  
* ownership changes  
* world evolution  

Canonical event history is the source of truth.

---

## Canonical Data Model

The validator's logical data responsibilities include (persistence depends on the declared profile):

* object identities  
* genome definitions  
* canonical event history  
* invariant-relevant state  
* immutable genesis and historical semantics
* operational submission outcome ledger (durable where required)
* snapshots (required for complete initial profile)  

The system is **event-first**, not state-first.

Derived canonical state is reconstructed via replay.

> Derived canonical state is a projection of canonical event history. It is not the source of truth.

---

## Minimal Runtime Flow (v0.1)

This flow operates within the runtime model described in:

→ CrypSA_Runtime_Model.md

The minimal validator loop is:

1. receive candidate event  
2. authenticate and bind principal and semantic content
3. resolve bound retries; for new submissions validate consistent context and resolve consequences
4. atomically commit acceptance or record safely bound terminal rejection; operational failure is distinct
5. update or rebuild derived projection  
6. make canonical events available to observers  

Convergence additionally requires reachable trusted authority, eventual delivery and compatible complete reconstruction inputs.

---

## What the Validator Does NOT Do

The validator does not need to:

* simulate the full world  
* run physics or AI continuously  
* maintain large mutable world-state models  
* render or predict gameplay  

Observers handle simulation and experience.

For boundaries between simulation, validation, and interpretation, see:

→ `CrypSA_Boundary_Definitions.md`

---

## Optional Supporting Systems

Production systems may include:

### Auditing

* anomaly detection  
* suspicious behavior tracking  

### Security

* exploit detection  
* rate limiting  

### Performance

* snapshots  
* caching  
* indexing  

### Analytics

* telemetry  
* behavior analysis  

Supplemental analytics, monitoring, caching and indexing are product-dependent. Bounded intake and mandatory security checks are required; verified full snapshots are required for the complete initial profile.

---

## Minimal Responsibilities

At minimum, a CrypSA validator must:

1. receive candidate events  
2. validate them  
3. enforce invariants  
4. accept or reject  
5. record canonical event history  
6. make canonical events available to observers  

---

## Validator vs Observer Responsibilities

| Responsibility           | Observer | Validator    |
| ------------------------ | -------- | ------------ |
| Canonical reconstruction | For canonical projection | Consistent canonical context required |
| Local simulation         | Optional      | Not required |
| Translation (adapters)   | Optional      | Not required |
| Interpretation (lenses)  | Optional      | Not required |
| Event proposal           | Optional      | Authorized internal sources subject to contract |
| Event validation         | No       | Yes          |
| Invariant enforcement    | No       | Yes          |
| Canonical recording      | No       | Yes          |
| Rendering                | Optional      | No           |
| Truth authority          | No       | Yes          |

---

## Deployment Independence

The validator’s behavior is independent of deployment.

Whether the validator runs:

* locally (within an observer environment)  
* remotely (as a dedicated server)  

The following remain unchanged:

* validation rules  
* invariant enforcement  
* canonical event structure and meaning  
* definition of truth  

What changes is:

* where validation executes  
* how observers communicate with the validator  

---

## Summary

The CrypSA validator is the **guardian of canonical event history**.

It:

* validates events  
* enforces invariants  
* records canonical events  

Observers simulate and interpret the world locally.

---

## Key Idea

The CrypSA validator is an acceptance role, not necessarily a simulation engine; authoritative simulation may support it.

It is a **canonical event acceptance system** that determines what is allowed to become real.
