# CrypSA Spec Status

This document describes the maturity of each specification in the `spec/` folder.

---

> Canonical history is the authoritative record of evolution within immutable genesis and historical semantics.  
> Derived canonical state is reconstructed from genesis, history and required historical dependencies. It is not the source of truth.

---

## Status Levels

### Draft

Conceptual and may change significantly.

* not fully aligned with the overall system
* terminology or behavior may still evolve
* not yet suitable for reliable implementation

---

### Defined

Structurally complete and internally consistent.

* aligned with other spec documents
* terminology is stable
* behavior is clearly described
* minimal ambiguity

---

### Testable

Can be implemented and verified against expected runtime behavior.

* suitable for prototype implementation
* behavior can be validated in a running system
* used to guide real system development
* edge cases are reasonably defined

---

### Stable

Sufficient implementation and verification evidence for the declared scope; not an automatic production-readiness claim.

* unlikely to change significantly
* suitable as a long-term system contract
* validated through implementation and testing
* edge cases and failure modes are well understood

---

## Current Spec Status (v0.1)

| Spec              | Status   |
| ----------------- | -------- |
| Runtime Spec      | Defined  |
| Event Model       | Defined  |
| Validation Model  | Defined (pending final review) |
| Consistency Model | Defined  |
| Replay Model      | Defined  |
| Snapshot Model    | Defined  |
| Identity Model    | Defined  |
| Transport Model   | Draft    |
| Genome Model | Draft |
| Genesis Model | Draft |
| Portability Model | Draft |

---
Transport Model is provisional within its communication scope and cannot override canonical semantics.
---

---

## Interpretation

* **Defined** → structurally complete and aligned with other spec documents
* **Testable** → ready to implement and validate
* **Draft** → still evolving and not yet implementation-ready

---

## Relationship to Authority

Normative contracts in `spec/` govern runtime behavior within scope. Indexes, maturity registers and conformance evidence do not independently redefine behavior.

Status reflects **maturity**, not authority.

> A normative Draft contract governs its declared scope subject to approved amendments and precedence; its maturity does not establish implementation readiness.

---

## Candidate amendment status

[Approved contract amendments](CrypSA_Contract_Amendments_v0.1.md) govern the candidate branch. Existing maturity labels are retained pending alignment and evidence review; no promotion is implied. Testable requires explicit verification criteria. Stable requires sufficient implementation and verification evidence for its declared scope.

## Current Focus

CrypSA is currently transitioning from:

> **Defined → Testable**

This phase first requires candidate review, SPEC02 formal contracts and DESIGN01 implementation design. Subsequent development involves:

* building the Minimal Validator v0.1
* validating runtime behavior
* testing observer ↔ validator interaction
* confirming replay and consistency guarantees

---

## Progression Model

Specifications are expected to move through:

```text
Draft → Defined → Testable → Stable
```

Progression is achieved through:

* refining definitions
* removing ambiguity
* validating behavior through implementation
* testing under real runtime conditions

---

## Goal

Move all specs toward:

> Stable

by:

* validating behavior through implementation
* refining unclear areas
* eliminating ambiguity
* confirming correctness under real conditions

---

## One Sentence Summary

CrypSA v0.1 candidate contracts await formal schemas, consistency review and executable verification.
