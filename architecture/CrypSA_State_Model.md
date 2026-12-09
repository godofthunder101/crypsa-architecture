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
