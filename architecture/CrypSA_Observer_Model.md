# CrypSA Observer Model

Architecture explains logical responsibilities; [runtime spec](../spec/CrypSA_Runtime_Spec_v0.1.md) governs behavior.

## Capabilities
Observers consume canonical reality. Read-only historical viewers are valid observers. Simulation, candidate submission, prediction, adapters, lenses and presentation are optional according to product needs. A headless AI and graphical human interface must obey equivalent canonical submission constraints when submitting under equivalent authorized principals without identical experiences.

## Responsibilities
Truth: immutable genesis, canonical history and acceptance authority. Translation: adapters reshape data. Interpretation: lenses assign meaning. Experience: local simulation and interaction. These are logical boundaries, not required physical modules.

Observers reconstruct derived canonical state from required historical inputs, apply records in order and recover gaps. Interactive observers submit intent through the same invariant boundary regardless of interface. No privileged mutation path is implied by semantic inspection or AI access.

## Local autonomy
Local simulation and prediction may differ across observers. Trusted evidence is required if canonical rules depend on simulation facts. Local-only state is not canonical; transient communication may exist without authority. See [State Model](CrypSA_State_Model.md). Prediction is provisional; acceptance outcome and canonical delivery may arrive independently. Correlate submissions, reassess dependent predictions on rejection and reconcile against ordered history.

## Recovery
Disconnected observers may continue local experience, not unauthorized canonical evolution. Reconnect restores required prefix and pending outcomes. Canonical convergence is conditional; experiential equality is not required. Lenses are not access control. Restricted reconstruction is deferred.

## Purpose and conceptual flow

An observer may be much more than a renderer, but a passive historical viewer is equally valid. A product can reconstruct canonical objects, ownership, placement, inventories and progression, then optionally simulate, translate, interpret and present them. These activities need not form a fixed execution pipeline.

For an interactive product, an illustrative cycle is reconstruction, local experience, intent proposal, optional prediction, outcome correlation and reconciliation. Translation through adapters isolates consumers from internal representations; lenses interpret translated information without changing canonical facts. Neither is a mandatory physical module.

## Observer-side state categories

| Category | Examples | Authority |
| --- | --- | --- |
| Derived canonical | Object existence, ownership, inventory | Reconstructable from genesis, history and historical dependencies; not independent truth |
| Predicted | Provisional tile ownership or resource expenditure | Correctable, never canonical |
| Local runtime | Input buffers, temporary physics, AI working state | Local or transiently communicated; not canonical authority |
| Presentation | Animation, camera, audio, UI | Experience only |
| Operational | Pending submission identifiers, delivery cursor | Supports recovery; not canonical history |

These categories describe logical roles, not mandatory storage layouts. A product may combine representations while maintaining authority and mutation boundaries.

## Simulation, interpretation and prediction

Movement, physics, combat, AI and environmental interaction may be simulated locally where product rules permit. If a canonical decision depends on simulation facts, local claims alone are insufficient: the validator needs trusted evidence or authoritative simulation.

Two observers can interpret the same accepted object differently, for example as a graphical building or a text-based inventory entry. An adapter may expose a stable object view and a lens may select its presentation. Neither can change ownership or provide confidentiality by hiding a field.

An interactive observer may predict a tile claim and dependent construction. If the claim is rejected, the dependent prediction must be reassessed. The accepted history is never edited to match a prediction.

## Synchronization and recovery

Polling, broadcast or event streams can deliver accepted records. A verified snapshot may accelerate reconstruction. The observer applies a contiguous sequence, ignores verified identical duplicate delivery, detects gaps or conflicts and recovers the required prefix before advancing. Outcome responses and canonical delivery are independent; correlate them by submission identity rather than arrival order.

During disconnection, local experience may continue and intent may remain pending. Shared canonical evolution requires the authorized validator. On reconnect, recover history and resolve pending outcomes before treating speculative consequences as accepted. A read-only viewer can recover without maintaining a submission queue.

## Responsibility comparison

| Responsibility | Observer | Validator |
| --- | --- | --- |
| Canonical reconstruction | Required for canonical projection | Consistent context required |
| Local simulation and rendering | Optional | Not required for experience |
| Trusted simulation evidence | May provide evidence | Verify or produce where rules require |
| Candidate proposal | Optional | Authorized internal sources subject to contract |
| Canonical acceptance | No | Exclusive authority |
| Prediction and interpretation | Optional | Not authority over observer experience |

## Related documents

- [Runtime model](CrypSA_Runtime_Model.md)
- [Boundary definitions](CrypSA_Boundary_Definitions.md)
- [Adapter model](CrypSA_Adapter_Model.md)
- [Lens model](CrypSA_Lens_Model.md)
- [Observer simulation and security](CrypSA_Observer_Simulation_And_Security.md)
- [Transport model](../spec/CrypSA_Transport_Model.md)
