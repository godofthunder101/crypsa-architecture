# CrypSA — State Model

## Authority

This architecture document explains logical state categories. The normative [Truth vs State](../spec/CrypSA_Truth_vs_State.md) and [contract amendments](../spec/CrypSA_Contract_Amendments_v0.1.md) govern runtime behavior.

## Canonical record

Immutable genesis establishes reconstruction context. Ordered accepted canonical history records evolution. Preserved historical definitions and semantics enable interpretation. Only the validator may establish new canonical records through atomic acceptance; it may not rewrite accepted records.

## State categories

| Category | Responsibility | Replay requirement |
|---|---|---|
| Derived canonical | Reconstructed canonical facts at a history boundary | Deterministic reconstruction required |
| Observer local | Local simulation and temporary interaction | Not required |
| Predicted | Speculative consequences pending reconciliation | Not required |
| Interpreted | Lens-derived meaning and relevance | Not required |
| Presentation | Rendering, audio, UI and feedback | Not required |
| Operational | Sessions, queues, outcome ledger and coordination | Not required; independent durability may be required |

None of these state representations independently establishes canonical truth.

## State flow

Genesis + canonical history + historical semantics → replay → derived canonical state.
Observers may use derived canonical state for simulation, prediction and interpretation. Adapters transform representations; lenses interpret; presentation provides experience. These are logical responsibilities, not mandatory physical modules.

## Reconciliation

Acceptance response and canonical delivery may arrive independently. Apply canonical records in order, correlate submissions and reassess rejected or dependent predictions. Local experience need not converge identically across observers.

## Authority boundaries

Canonical changes require the invariant boundary, validation and atomic acceptance. Derived state used for validation must reflect consistent canonical context. Operational session metadata cannot redefine domain validity; verified authority and explicit trusted evidence may be required inputs. Lenses are not confidentiality controls.

## Implementation notes

Caches, projections and snapshots are replaceable when valid reconstruction dependencies are available. Operational ledgers must not be discarded on the assumption that replay reconstructs them. The validator does not own observer presentation or experience.

## Purpose and practical distinctions

These categories prevent implementation shortcuts from becoming alternative sources of canonical truth. For example, a cached inventory balance is useful for validation only when it reflects the required consistent history boundary. Editing that balance directly cannot establish a canonical resource transfer.

### Canonical record and derived canonical state

Genesis fixes the starting context; accepted records establish the authoritative timeline of evolution. Historical definitions and semantics remain necessary for reconstruction. Derived canonical state can support validation, simulation, inspection and debugging. It may be cached or rebuilt when the required inputs are available. Deterministic replay applies recorded consequences, not current eligibility rules.

### Local and speculative state

Local physics, input buffers and temporary interaction data may be approximate or observer-specific. Prediction is a particular provisional representation of anticipated consequences, useful for immediate feedback and latency hiding. For example, a predicted purchase may reduce a displayed balance before acceptance. Rejection requires reassessing the purchase and dependent predictions. Acceptance may resolve different consequences from those predicted.

### Interpretation and experience

A lens may select relevant objects or interpret their meaning; an interface may display them as icons, text or rendered geometry. These representations need not be identical across observers. Presentation visibility is not a confidentiality boundary, and interpretation cannot mutate canonical data.

### Operational state

Submission outcomes, pending requests, delivery cursors and coordination records serve recovery and reliable operation. Some require independent persistence. Replaying canonical events alone cannot recover a terminal rejection that never entered history.

## Illustrative state flow

```text
Immutable genesis + historical dependencies + accepted history
                         |
                       replay
                         |
                Derived canonical state
                  /        |         \
       validation context  |     adapter / lens
                           |          |
                  local simulation   presentation
                           |
                  optional prediction

Operational records support submission and recovery independently.
```

This is a conceptual relationship, not a mandatory execution order or storage design.

## Authority and implementation boundaries

| Representation | Permitted operation |
| --- | --- |
| Genesis | Establish once under the genesis contract |
| Accepted history | Extend through atomic validator acceptance; never rewrite |
| Derived projection | Apply or rebuild from verified inputs |
| Local and predicted state | Update locally; reconcile canonical consequences |
| Interpretation and presentation | Transform or display without canonical mutation |
| Operational state | Maintain according to recovery and authority requirements |

A validator may maintain a materialized projection for efficient checks. Its consistency must be established before use. A snapshot is a reconstruction optimization, not a replacement for history. Neither an adapter nor a lens may expose mutable aliases that bypass the canonical boundary.

See [Invariant boundary](CrypSA_Invariant_Boundary.md), [Observer model](CrypSA_Observer_Model.md), [Replay model](../spec/CrypSA_Replay_Model.md) and [Snapshot model](../spec/CrypSA_Snapshot_Model.md).
