# Validator Runtime Test Plan

---

## ⚠️ Implementation Guidance (Non-Authoritative)

This document outlines a testing strategy for a CrypSA validator implementation.

👉 These tests are not authoritative definitions of system behavior, and must not be treated as such.

👉 They are derived from runtime invariants and are intended to help validate correctness.

👉 For authoritative definitions of behavior, refer to the `/spec` directory.

---

## Purpose

This document outlines the test strategy for **CrypSA Minimal Validator v0.1**.

It ensures the validator implementation:

* preserves canonical truth
* enforces runtime invariants
* remains deterministic
* behaves correctly under real runtime conditions

This is not a generic test plan.

It is a **runtime correctness test plan**, directly derived from:

* [Runtime invariants](CrypSA_Validator_Runtime_Invariants.md)
* CrypSA runtime model

---

## Core Principle

> Tests protect the architecture, not just the behavior.

A validator that "works" but violates invariants is incorrect.

---

## Test Categories

The validator should be tested across the following categories:

1. Validation correctness
2. Canonical event history correctness
3. Canonical ordering correctness
4. Idempotency
5. Derived state correctness
6. Replay correctness
7. Snapshot correctness
8. Conflict resolution
9. Transport independence
10. Reconnect behavior

---

## 1. Validation Tests

### Goal

Ensure only valid events become canonical.

---

### Test: Valid Event Is Accepted

```text
Given valid candidate event
When submitted
Then result = accepted
And canonical event is created
```

---

### Test: Invalid Event Is Rejected

```text
Given a safely bound, definitively ineligible candidate event
When submitted
Then result = terminal rejection with expected machine-readable code
And no canonical event is created
```

---

### Test: Rejection Does Not Change History

```text
Given canonical history length = N
When invalid event is submitted
Then canonical history length remains N
```

---

## 2. Canonical Event History Tests

### Goal

Ensure canonical history is append-only and stable.

---

### Test: Append-Only Behavior

```text
Submit event A → accepted
Submit event B → accepted

Expect:
history = original bootstrap prefix + resolved records for A and B
```

---

### Test: No Mutation of Past Events

```text
Submit event A
Capture event A

Submit event B

Assert event A remains unchanged
```

---

## 3. Canonical Ordering Tests

### Goal

Ensure canonical_sequence defines ordering.

---

### Test: Sequential Ordering

```text
Submit event A
Submit event B

Expect:
B.sequence = A.sequence + 1
```

---

### Test: No Duplicate Sequences

```text
Submit multiple events

Ensure:
all canonical_sequence values are unique
```

---

### Test: Strict Monotonic Increase

```text
Submit N events

Ensure:
sequence[i+1] = sequence[i] + 1 for all i
```

---

## 4. Idempotency Tests

### Goal

Ensure duplicate event_ids do not create duplicate canonical events.

---

### Test: Duplicate Event Submission

```text
Submit authorized event X
Retry X with same universe, principal and semantic content

Expect:
exactly one additional canonical record exists
result is identical both times
```

---

### Test: Duplicate Does Not Advance Sequence

```text
Submit event X → accepted (sequence N)
Submit event X again

Expect:
no new sequence assigned
```

---

## 5. Derived State Tests

### Goal

Ensure derived state is correct and non-authoritative.

---

### Test: Event Updates Derived State

```text
Submit authorized claim_tile(tile_1) by actor A after bootstrap

Expect:
derived tile_1 owner = A
```

---

### Test: Derived State Matches History

```text
Apply events A, B, C

Rebuild state from history

Expect:
rebuilt state == runtime state
```

---

## 6. Replay Tests

### Goal

Ensure deterministic reconstruction.

---

### Test: Full Replay Matches Runtime

```text
Run events A, B, C

Capture runtime state

Replay from immutable genesis and complete ordered history using historical dependencies

Expect:
replay state == runtime state
```

---

### Test: Replay Determinism

```text
Replay same history twice

Expect:
identical state outputs
```

---

## 7. Snapshot Tests

### Goal

Ensure snapshot correctness.

---

### Test: Snapshot + Tail Equals Full Replay

```text
Create snapshot at sequence N

Apply events N+1, N+2

Reconstruct:
snapshot + tail

Expect:
equals full replay
```

---

### Test: Snapshot Does Not Replace History

```text
Create snapshot

Ensure:
canonical history still exists and is used
```

---

## 8. Conflict Resolution Tests

### Goal

Ensure incompatible consequences cannot both commit; compatible same-scope actions may both succeed.

---

### Test: Competing Events

```text
Authorized actor A claims initially unowned exclusive tile_1
Authorized actor B claims the same tile_1

Submit both

Expect:
one accepted
one rejected
```

---

### Test: Conflict Does Not Produce Duplicate State

```text
Submit conflicting events

Ensure:
only one canonical state change occurs
```

---

## 9. Transport Independence Tests

### Goal

Ensure ordering is not dependent on delivery.

---

### Test: Out-of-Order Canonical Delivery

```text
Deliver committed records N+1 then N to an observer

Expect:
N+1 is not applied across a gap; recover N and apply in sequence order
```

---

### Test: Duplicate Delivery

```text
Deliver same event multiple times

Expect:
idempotent behavior
```

---

## 10. Reconnect Tests

### Goal

Ensure observer can recover canonical state.

---

### Test: Reconnect With Full Replay

```text
Disconnect observer

Reconnect

Replay history

Expect:
correct state
```

---

### Test: Reconnect With Snapshot

```text
Load snapshot
Apply tail events

Expect:
correct state
```

---

## Failure Injection Tests (Important)

These simulate real-world conditions.

---

### Test: Duplicate Messages

* send same event multiple times
* expect idempotency

---

### Test: Delayed Events

* simulate late arrival
* ensure ordering still correct

---

### Test: Partial Delivery

* drop some messages
* reconnect and recover

---

## Minimal Test Suite Order

Implement tests in this order:

```text
1. validation tests
2. canonical history tests
3. ordering tests
4. idempotency tests
5. derived state tests
6. replay tests
7. conflict tests
8. snapshot tests
9. reconnect tests
```

---

## Testing Strategy

Start with:

* in-process tests
* no network
* deterministic inputs

Then expand to:

* simulated transport
* delayed events
* reconnect scenarios

---

## What This Protects

This test plan ensures:

* canonical truth is preserved
* replay is correct
* ordering is stable
* duplicates are safe
* conflicts are resolved
* reconnect works

---

## Key Insight

> A CrypSA validator is correct only if replay, ordering, and validation remain stable under all conditions.

---

## Summary

This test plan translates CrypSA runtime invariants into concrete test cases that ensure correctness of validation, canonical history, ordering, replay, snapshots, and observer recovery.

---

## One Sentence Summary

The Validator Runtime Test Plan ensures that canonical event history, validation, ordering, replay, and reconciliation all behave deterministically and correctly under real runtime conditions.

## Staged conformance and additional mandatory scenarios

The [traceability register](../../spec/conformance/SPEC01J7_Traceability.md) governs scenario coverage alongside the [approved amendments](../../spec/CrypSA_Contract_Amendments_v0.1.md). This plan is not evidence of execution. The earlier category order is illustrative; the approved DEV01–DEV08 stage order takes precedence.

| Stage | Required additional checks |
|---|---|
| DEV01 | Wrong universe, forged actor, unauthorized outcome lookup, changed-content retry, omitted mandatory precondition, deep nested mutation, bootstrap closure, contiguous sequence across rejection, independent expected tile ownership, replay equivalence, no privileged bypass |
| DEV02 | Concurrent identical and changed-content retries, compatible same-scope actions, double spend, overlapping dependencies, atomic multi-effect failure, dependent prediction rejection |
| DEV03 | Crash before/during/after commit, lost acknowledgement, durable rejection retry, stale projection blocking, corruption fail closed, rollback sequence continuity |
| DEV04 | Reverse canonical delivery, duplicate/conflicting record detection, gaps, outcome/event arrival permutations, reconnect pending outcomes, read-only observer, local/remote equivalence |
| DEV05 | Every small-fixture snapshot boundary, wrong universe/prefix, corrupt or incorrectly derived snapshot, fallback, full replay equality |
| DEV06 | Semantic action discovery, human/AI parity, inspection without mutation bypass, evidence replay |
| DEV07 | Lifetime identity uniqueness, tombstones, immutable nested genome definitions, unsupported historical semantics |
| DEV08 | Independent implementation equivalence, package dependency integrity, reconstruction versus authorized continuation |

Each executable case must record requirement/scenario IDs, pinned spec and implementation, environment, fixture digest, independently specified expected result, actual result and PASS/FAIL/BLOCKED/NOT RUN/NOT APPLICABLE, with justified applicability. Preserve failure evidence. Compare normalized semantic state, not memory layout. Rejection tests must assert the intended reason and unchanged history, not merely a nonzero exit. Fault injection must be isolated from production authority. A documentation gate pass is not runtime conformance.
