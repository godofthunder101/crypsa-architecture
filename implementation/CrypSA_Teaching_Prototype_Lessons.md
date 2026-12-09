# What the Teaching Prototype Confirmed

> Scope note: This document records lessons learned from the prototype.
>
> It does not define current CrypSA behavior.
> For system behavior, refer to `../spec/`.

---

## Purpose

This document captures what the CrypSA teaching prototype demonstrated in practice.

It exists to:

* record architectural lessons learned
* reinforce design decisions
* clarify which ideas proved necessary beyond theory

This is not a design document.

It is a reflection on what worked.

---

## Summary

The historical teaching experience suggests that several design patterns are useful for a clean, understandable system; it does not establish necessity or current conformance.

---

## 1. Explicit Runtime Boundaries Matter

Separating the runtime into clear modules was essential.

Key implementation boundaries included:

* validation
* canonical event application
* observer reconciliation
* replay
* candidate event submission
* runtime coordination

Without these separations:

* logic became harder to trace
* responsibilities blurred
* central control logic became overloaded

With them:

* behavior became easier to reason about
* changes stayed localized
* the system remained explainable

---

## 2. Replay Must Be a Separate Layer

Treating replay as its own layer (separate from canonical event history handling) improved clarity significantly.

This separation allowed:

* canonical event history to remain explicit
* state reconstruction to be predictable
* debugging to focus on event history rather than hidden state

It also made it clear that:

> canonical history records evolution within genesis and historical semantics; derived canonical state is reconstructed using those dependencies

The prototype also reinforced that ordered event application is essential for reliable replay.

---

## 3. Adapter + Intent Boundary Architecture Is Critical

The combination of:

* adapters (translation boundary)
* explicit intent handling at the invariant boundary

proved to be one of the most important structural decisions.

Together, they prevented:

* UI from mutating runtime state directly
* lenses from depending on raw runtime structures
* interpretation logic from spreading across layers
* control logic from leaking into presentation

This demonstrated that:

> data shaping and intent handling must be explicit and separated

---

## 4. Fixture-Backed Teaching Scenarios Are Highly Effective

Moving the teaching example into:

* `fixtures/teaching_example.json`

provided several benefits:

* clean separation between content and behavior
* reproducible scenarios
* easier iteration and testing
* clearer mental model for users

This made the system easier to:

* demonstrate
* debug
* extend

---

## 5. Implementation-Layer Documentation Is Valuable

Adding implementation-focused documentation (module maps, data flow diagrams, guardrails) was highly beneficial.

These documents:

* reduced cognitive load
* made the architecture easier to navigate
* preserved intent across refactors
* helped maintain consistency

This confirmed that:

> architecture documentation should exist alongside implementation, not only above it

---

## 6. Architectural Tests Provide Real Protection

A focused test suite (non-UI, architecture-oriented) proved to be highly valuable.

Tests covering:

* validation
* canonical event application
* replay
* observer reconciliation
* candidate event submission
* adapter outputs

helped:

* prevent regressions
* protect boundaries
* verify assumptions

This showed that:

> tests should protect architecture, not just behavior

---

## What This Means

The teaching prototype is not just an example.

It demonstrates that:

* the CrypSA model can be implemented cleanly
* the separation of responsibilities is practical
* the architecture remains understandable when boundaries are respected

---

## What It Does Not Prove

The prototype does not prove:

* networking correctness
* distributed synchronization
* performance at scale
* security or adversarial resilience

Those require a real runtime system.

---

## Relationship to Next Steps

The next phase of CrypSA is:

* building a minimal validator/runtime

This will test whether the same architectural principles hold under:

* real networking
* multiple observers
* concurrent event submission
* runtime constraints

---

## One Sentence Summary

The teaching prototype illustrates architectural boundaries locally; their effectiveness under amended runtime contracts remains to be tested.

## Candidate evidence boundary

See [approved amendments](../spec/CrypSA_Contract_Amendments_v0.1.md) and [conformance traceability](../spec/conformance/SPEC01J7_Traceability.md). The teaching code is preserved, not the reference runtime. Earlier static research identified shallow nested immutability, permissive payload handling, simplified identity and persistence, and missing durable atomic acceptance evidence. These are static findings, not newly executed failures. Preserve useful fixture-driven scenarios, explicit intent boundaries, headless tests and read-only adapters; independently verify their successors. No runtime conformance, performance advantage or maturity promotion follows from documentation checks. DEV01 starts with a separate volatile headless grid runtime; durability and networking follow in DEV03 and DEV04.
