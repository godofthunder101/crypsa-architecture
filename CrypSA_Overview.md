# CrypSA — Overview

This document provides a **conceptual explanation** of CrypSA.

It is intended as the primary reference for understanding:

* what CrypSA is
* how it works at a high level
* the core ideas behind the architecture

---

## 📜 Authority Level

This document is **non-authoritative**.

It explains the system conceptually.

👉 For authoritative runtime behavior, see:

* `/spec`

---

## Purpose

This document exists to:

* explain CrypSA clearly without implementation detail  
* establish the mental model required to understand the system  
* provide a single, cohesive explanation of the architecture  

---

## What CrypSA Is

CrypSA is an **architecture model** for systems where:

👉 **truth is established through validated events**

Instead of synchronizing state across systems:

👉 CrypSA synchronizes **validated events that become canonical**

---

## Core Idea

In traditional systems:

* state is updated directly  
* systems attempt to keep state in sync  

In CrypSA:

* systems propose **candidate events**  
* a validator determines whether those events are accepted  
* accepted events become **canonical and are appended to canonical event history**  
* observers reconstruct derived canonical state using genesis, history and historical dependencies  

---

## Core Principles

These principles define how CrypSA establishes and maintains canonical truth.

---

### 1. The Validator Defines Canonical Truth

The validator is responsible for:

* accepting or rejecting events  
* enforcing validation rules derived from applicable invariants  
* determining what becomes canonical  

👉 Eligibility is validated; resolved consequences become canonical through atomic acceptance

---

### 2. Canonical Event History Is the Source of Truth

Truth is not stored as state.

Canonical evolution is recorded within immutable genesis and historical semantics as:

👉 **an ordered sequence of canonical events**

This sequence is:

* append-only  
* immutable  
* authoritative within the system context  

---

### 3. State Is Derived, Not Stored as Truth

Derived canonical state in CrypSA is:

* derived from canonical event history  
* reconstructable through replay  
* non-authoritative  

State does not define truth under any circumstance.

Derived canonical state is a projection of canonical event history. It is not the source of truth.

---

### 4. Replay Is Fundamental

Systems reconstruct state by:

👉 replaying canonical event history  

This enables:

* deterministic reconstruction  
* debugging and inspection  
* consistency across observers  

---

### 5. Observers May Simulate Locally

Observers:

* may simulate the system locally  
* may perform prediction  
* provide responsiveness  

But:

👉 Observers do not define truth  

---

### 6. The Invariant Boundary Protects Truth

All events must pass through:

👉 the **invariant boundary**

Where:

* validation rules derived from applicable invariants are enforced  
* invalid events are rejected  
* canonical history is protected  

---

## High-Level Flow

At a high level, CrypSA operates like this:

1. An observer performs a local action  
2. The observer creates a candidate event  
3. The event is submitted to the validator  
4. The validator evaluates the event using validation rules derived from applicable invariants  
5. If accepted:
   * the event becomes canonical  
   * it is appended to canonical event history  
6. Observers:
   * replay the updated history  
   * reconcile their local state  

---

## Key Concepts

### Validator  
Enforces invariants and atomically commits resolved consequences.

---

### Observer  
Consumes canonical history; may simulate and propose candidate events.

---

### Canonical Event History  
The append-only log that defines truth.

---

### Derived Canonical State  
The reconstructed system state produced by replay.

---

### Invariants  
Rules that define constraints on canonical truth.

---

### Replay  
The process of reconstructing state from canonical event history.

---

## What CrypSA Does NOT Define

CrypSA intentionally does not define:

* networking model  
* client/server structure  
* storage strategy  
* prediction systems  
* reconciliation strategy  
* UI or rendering  

👉 These are **implementation decisions**

---

## What CrypSA Defines

CrypSA defines:

* how events become canonical  
* how truth is established  
* how state is derived  
* how systems remain consistent through replay and validation  

---

## Why CrypSA Exists

CrypSA is designed to solve problems related to:

* consistency across distributed systems  
* replayability and debugging  
* authority and validation  
* synchronization complexity  

By shifting from:

👉 state synchronization  
to  
👉 **event validation + replay**

---

## Summary

CrypSA is an architecture where:

* canonical evolution is recorded through atomic acceptance  
* canonical event history is the source of truth  
* derived canonical state is reconstructed through replay  
* observers may simulate locally  
* validation rules derived from applicable invariants protect canonical truth  

And most importantly:

> Reality is not synchronized — it is agreed upon through validated events.
