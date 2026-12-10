# CrypSA Runtime Model

Conceptual architecture; [runtime specification](../spec/CrypSA_Runtime_Spec_v0.1.md) governs behavior.

Genesis and historical dependencies establish reconstruction context. Canonical history records accepted evolution. Validator is acceptance authority.

1. Interactive observer proposes intent; local-only actions need no canonical submission.
2. Authenticate and bind submission; resolve retries.
3. Validate consistent context and resolve consequences.
4. Atomically commit event, sequence and outcome, or record a safely bound terminal rejection without event. Operational failure is distinct.
5. Update or rebuild projection; deliver outcome and committed records independently.
6. Observers apply contiguous ordered history, recover gaps and reconcile predictions where applicable.

Read-only observers need not submit or simulate. Derived canonical state is reconstructable, operational ledger independently persisted where required. Snapshots accelerate replay without replacing history. Local and remote deployment share the same canonical contract. See [Observer Model](CrypSA_Observer_Model.md), [Invariant Boundary](CrypSA_Invariant_Boundary.md) and [State Model](CrypSA_State_Model.md).

## Conceptual runtime flow

The following diagram is illustrative, not a wire protocol or an implementation schedule.

```mermaid
flowchart TD
    A["Observer action"] --> B{"Canonical interaction?"}
    B -->|No| L["Local experience"]
    B -->|Yes| C["Candidate intent"]
    C --> D["Authenticate and resolve retries"]
    D -->|New bound submission| E["Validate consistent context"]
    D -->|Existing bound outcome| O
    E -->|Eligible| F["Atomic acceptance"]
    E -->|Safely bound terminal rejection| R["Record rejection outcome"]
    E -->|Operational failure| U["Operational failure handling"]
    F --> G["Committed canonical history"]
    F --> O["Submission outcome"]
    R --> O
    G --> H["Ordered replay and gap recovery"]
    H --> I["Derived canonical projection"]
    O --> J["Reconcile pending intent"]
    I --> J
```

Retry lookup can return an existing terminal outcome without a new validation or commit. Operational failures are distinct from definitive rejection. Uncertain commits require resolution before reprocessing. The outcome and event streams may arrive independently; the diagram does not impose their delivery order.

## Validator responsibilities

The validator authenticates and binds submissions, obtains consistent context, enforces applicable rules, resolves consequences and establishes terminal outcomes. Acceptance atomically extends history and assigns the next sequence. Rejections do not extend history. Publication follows commit; stale projections cannot be used to validate new submissions.

## Observer responsibilities

Interactive observers may simulate, predict and submit intent. Read-only observers may simply reconstruct and inspect. An observer can animate a proposed tile claim immediately, but only an accepted canonical record establishes ownership. Rejection requires reassessing dependent predictions, not rewriting history.

## Replay and consistency

Replay is a normal reconstruction mechanism, not merely a recovery feature. Genesis, ordered accepted consequences and preserved historical dependencies establish derived canonical state. Snapshots can accelerate reconstruction when verified; they do not replace history. Local presentation, speculative state and operational ledgers are not all derived canonical state.

Compatible observers converge on equivalent canonical projections given the same complete history, dependencies and semantics. This requires reachable trusted authority and eventual delivery or recovery of missing records. It does not guarantee identical animation, latency or experience. Direct synchronization of arbitrary mutable observer state is not the canonical authority mechanism.

## Deployment and infrastructure

A validator may be embedded locally or reached through a remote transport. Hybrid deployment does not permit multiple independent authorities for one universe. Moving authority requires controlled handover; durability and transport guarantees must be declared and tested separately.

See [Infrastructure implications](CrypSA_Infrastructure_Implications.md), [Transport model](../spec/CrypSA_Transport_Model.md) and [Replay model](../spec/CrypSA_Replay_Model.md).
