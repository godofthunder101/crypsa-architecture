# Observer Simulation and Security in CrypSA

Architecture; [validation specification](../spec/CrypSA_Validation_Model.md) governs acceptance.

## Tradeoff
Conventional systems may already use prediction, selective simulation and event sourcing. CrypSA emphasizes explicit canonical consequence boundaries, not a claim of novelty or universally lower load. Maximize appropriate observer autonomy subject to sufficient validation.

Local simulation and hypothetical outcomes do not establish shared canonical facts. Transient communication may exist outside history without canonical authority. When a rule depends on position, timing, combat or other simulation facts, require explicit trusted evidence or authoritative simulation. Monitoring and trust weighting cannot waive mandatory invariants. Hybrid authoritative simulation is permitted.

## Security
Authenticate and authorize submissions; validate consistent context and resolved postconditions; atomically commit consequences. Protect history, historical dependencies, outcome ledger and authority. Lenses are not confidentiality controls. Restricted reconstruction is deferred. Human and AI interfaces share canonical constraints; experiential fairness remains product-specific.

## Suitability
Discrete construction, crafting and economy interactions are promising candidates. Physics-heavy competitive domains may need substantial authoritative simulation. Responsiveness, reduced load, bandwidth and scalability remain hypotheses requiring competent comparative experiments. Preserve failed experiments and do not weaken invariants for performance.

## Local freedom and canonical evidence

The useful distinction is between what an observer can experience and what the shared universe accepts. A mining animation, hypothetical resource estimate or queued construction request may be local. A canonical resource debit or ownership transfer requires validation and atomic acceptance. A claimed proximity, duration or combat result is not proof merely because an observer simulated it.

For example, a mining product may animate approach and extraction locally, then submit intent. If eligibility depends on proximity and elapsed time, the validator must establish those facts through explicitly trusted evidence or authoritative simulation. It resolves the actual yield and inventory consequences under applicable rules. Rejection leaves canonical history unchanged; pending or operational failures are separate outcomes.

## Security responsibilities

The invariant boundary is a mandatory acceptance control, not the entire security perimeter. Authentication, authorization, storage integrity, replay dependencies, transport protection, outcome confidentiality and authority handover also matter. Noncanonical presence or communication may be visible to other observers without becoming shared canonical facts.

Accepted history can support debugging, moderation and anomaly analysis when the necessary context is retained. It does not automatically record rejected attempts, local simulation or all security evidence. Operational audit records and retention policies are separate design concerns.

## Validation strategies

| Strategy | Permitted role | Boundary |
| --- | --- | --- |
| Detailed validation | Enforce complex domain constraints | Mandatory checks and postconditions remain required |
| Lightweight validation with monitoring | Minimize unnecessary work; detect additional anomalies | Monitoring cannot substitute for mandatory acceptance checks |
| Trust-weighted evidence | Explicitly defined evidence policy | No privileged invariant bypass |
| Hybrid authoritative simulation | Verify selected movement, timing or combat facts | Accepted consequences still follow the canonical contract |

A product can choose among these approaches or combine them. The choice must preserve equivalent decisions for equivalent verified inputs, and any evidence policy must be explicit rather than an undocumented trust exception.

## Tradeoffs and suitability

Potential benefits include responsive local experience, flexible observer implementations, persistent history and inspectable accepted consequences. Potential costs include complex rule design, evidence verification, reconciliation, storage growth and attack surfaces. None establishes a measured advantage over competent alternatives.

Construction, crafting, economies and shared sandbox interactions offer useful initial experiments because their canonical consequences can often be expressed discretely. High-frequency combat, physics-heavy PvP and competitive timing may require substantial authoritative simulation and stricter latency guarantees. Suitability is a hypothesis to test, not a categorical exclusion.

See [Invariant boundary](CrypSA_Invariant_Boundary.md), [Runtime model](CrypSA_Runtime_Model.md), [Observer model](CrypSA_Observer_Model.md) and [Consistency model](../spec/CrypSA_Consistency_Model.md).
