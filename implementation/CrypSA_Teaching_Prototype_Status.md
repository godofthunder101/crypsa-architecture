# CrypSA Teaching Prototype — Status

> Scope note: This document summarizes the teaching prototype from the implementation-direction layer.
>
> For authoritative prototype status, refer to `../teaching/CrypSA_teaching_prototype/STATUS.md`.

---

## Purpose

This document clarifies the role and status of the CrypSA teaching prototype within the repository.

It exists to ensure the prototype is understood correctly and not misinterpreted as a production runtime.

---

## What This Prototype Is

The CrypSA teaching prototype is:

* a completed teaching artifact
* a structured, inspectable implementation of the CrypSA model
* designed to demonstrate how core concepts interact in a live system

It demonstrates:

* historical teaching model of ordered canonical event history and replay
* validation against invariants
* derived canonical state (via replay)
* observer-side simulation and observer reconciliation
* separation of truth, translation, interpretation, and experience
* adapter boundaries and invariant boundary handling in practice
* the invariant boundary as the transition between local simulation and canonical validation

Its goal is to make the architecture understandable and tangible.

---

## What This Prototype Is Not

This prototype is not:

* a production runtime
* a distributed or networked system
* a scalability or performance proof
* a reference runtime implementation of CrypSA

It simplifies or omits:

* networking and transport layers
* concurrency and multi-client synchronization
* large-scale performance concerns
* security and adversarial validation

Important:

> This prototype does not include an independent validator deployment or real networked authority.

---

## Current Status

Status: **Complete for its intended purpose**

The prototype:

* fulfills its teaching goals
* reflects the CrypSA model in a local teaching context
* was historically described as stable for teaching, not certified against amended contracts

It is now:

> frozen except for bug fixes and documentation updates, and will not evolve into a runtime system

---

## Why It Is Not Being Extended Further

Continuing to evolve this prototype would:

* blur its role as a teaching artifact
* introduce complexity unrelated to its purpose
* risk collapsing clear architectural boundaries

Instead:

> new ideas and experiments should be explored in separate programs or prototypes

---

## Relationship to the CrypSA Architecture

This prototype demonstrates the architecture locally.

It maps to the core model:

| Responsibility | Demonstrated In                                                 |
| -------------- | --------------------------------------------------------------- |
| Truth          | canonical event history, validation, derived state (via replay) |
| Translation    | adapters                                                        |
| Interpretation | lenses                                                          |
| Experience     | UI and local simulation                                         |

This makes it a useful reference for understanding how the system is structured.

---

## Relationship to Future Work

The next phase of CrypSA is not to extend this prototype.

Instead, future work should focus on:

* building a minimal validator/runtime
* testing distributed behavior
* validating synchronization and transport models
* exploring multi-observer and network scenarios

These should be implemented as **separate programs**, not as extensions of this teaching prototype.

---

## How to Use This Prototype

Use this prototype to:

* understand the CrypSA model
* explore canonical event flow
* inspect replay and derived canonical state
* experiment with local simulation and observer reconciliation
* study adapter and lens boundaries

Do not use it as:

* a production base
* a performance benchmark
* a complete runtime reference

---

## Summary

The CrypSA teaching prototype is a preserved teaching artifact illustrating the earlier architecture in a local, inspectable system.

It is not a production runtime and will not be extended further; future CrypSA development will occur in separate programs.

## Candidate evidence boundary

See [approved amendments](../spec/CrypSA_Contract_Amendments_v0.1.md) and [conformance traceability](../spec/conformance/SPEC01J7_Traceability.md). The teaching code is preserved, not the reference runtime. Earlier static research identified shallow nested immutability, permissive payload handling, simplified identity and persistence, and missing durable atomic acceptance evidence. These are static findings, not newly executed failures. Preserve useful fixture-driven scenarios, explicit intent boundaries, headless tests and read-only adapters; independently verify their successors. No runtime conformance, performance advantage or maturity promotion follows from documentation checks. DEV01 starts with a separate volatile headless grid runtime; durability and networking follow in DEV03 and DEV04.
