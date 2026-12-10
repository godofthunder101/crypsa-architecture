# CrypSA Terminology Primer

This primer defines shared vocabulary subordinate to [runtime specifications](spec/README.md) and [approved contract amendments](spec/CrypSA_Contract_Amendments_v0.1.md). Architecture explains logical responsibilities; implementation, research and teaching cannot override normative requirements.

## Mental model

Truth: immutable genesis, accepted history and historical semantics; validator acceptance authority. Translation: adapters. Interpretation: lenses. Experience: observer interaction and presentation. These are logical responsibilities, not mandatory physical modules.

## Core terms

| Term | Definition |
|---|---|
| Universe | Context for canonical identities and history |
| Genesis | Immutable reconstruction starting context |
| Validator | Logical acceptance authority; evaluates candidates and atomically establishes canonical records |
| Server | Deployment infrastructure; may host a validator or other services |
| Local validator | Validator deployed within observer environment; same authority boundary |
| Remote validator | Validator deployed separately; same canonical contract |
| Invariant boundary | Mandatory boundary between proposed changes and canonical acceptance |
| Invariant | Condition required within its declared scope, including acceptance, storage, authority and reconstruction |
| Validation rule | Executable constraint check |
| Validation | Evaluation of candidate eligibility and resolved consequences; not acceptance |
| Acceptance | Atomic establishment of canonical record and terminal outcome |
| Candidate event | Proposed intent, not canonical consequence |
| Canonical event | Immutable accepted record of resolved consequences |
| Canonical sequence | Unique ordered position within universe history |
| Canonical event history | Authoritative record of evolution within immutable genesis and historical semantics |
| Derived canonical state | Non-authoritative deterministic projection at a history boundary |
| Observer | Consumer of canonical reality; simulation and submission optional |
| Observer reconciliation | Ordered canonical application and correction or reassessment of predictions |
| Adapter | Transforms representation without establishing truth |
| Lens | Interprets meaning and relevance; not an access-control mechanism |
| UI / experience | Local interaction, rendering and feedback |
| Replay | Deterministic reconstruction from genesis, ordered history and required historical dependencies |
| Snapshot | Non-authoritative reconstruction checkpoint |
| Genome | Immutable published structural definition referenced by canonical objects |
| Operational state | Sessions, queues, outcome ledger and coordination; not necessarily replay-derived |

## Usage rules

Use validator for acceptance and sequencing, server for deployment. The validator is not the source of truth; canonical history records accepted evolution. The qualified term derived canonical state is permitted but never denotes independent authority. Only derived canonical state requires deterministic reconstruction; local, predicted, interpreted, presentation and operational state need not be replay-derived. Successful validation alone does not establish canonical truth.

MUST/MUST NOT express requirements/prohibitions; SHOULD expresses a recommendation with justified exceptions; MAY expresses permission. See [Truth vs State](spec/CrypSA_Truth_vs_State.md) and [State Model](architecture/CrypSA_State_Model.md).

## How to use this primer

Start with [CrypSA in five minutes](CrypSA_In_5_Minutes.md) or [CrypSA in one diagram](CrypSA_In_One_Diagram.md) for the conceptual introduction. Use the glossary above for consistent vocabulary and the normative specification for exact behavior. Explanations below illustrate the terms rather than introducing additional contracts.

## Validator versus server

A validator is a logical authority role. A server is infrastructure. A validator may be embedded in a single-player application, run in a separate local process or be reached remotely. Servers may also provide transport or other services without hosting acceptance authority.

| Avoid | Prefer |
| --- | --- |
| The server assigns the authoritative sequence | The validator assigns the canonical sequence |
| The validator is the source of truth | The validator establishes accepted records; history records canonical evolution |
| Local operation bypasses validation | Local deployment retains the same invariant boundary |
| Every server is a validator | A server may host a validator or another service |

Use local validator for development or an authorized local universe, not as permission to independently accept changes to a disconnected shared universe.

## Intent, validation and acceptance

A candidate event expresses an attempted action. For example, claiming an unowned tile is intent. An invariant might prohibit two owners of an exclusive tile; a validation rule checks the applicable constraint against consistent context. Successful checks alone are not acceptance. Atomic acceptance establishes the resolved canonical record, its sequence and terminal outcome.

A rejection does not consume a canonical sequence. A pending or uncertain outcome is not a definitive rejection. A retry of the same authenticated principal and semantically identical bound submission retrieves its original terminal outcome if committed rather than applying its consequences twice.

## History, replay and state

Canonical history is the ordered immutable record of accepted evolution. Genesis and preserved historical dependencies supply reconstruction context. Replay applies accepted consequences in canonical sequence order under compatible historical semantics. Derived canonical state is the resulting projection, not a separate authority.

A snapshot is a verified checkpoint used to accelerate reconstruction. A genome is a published immutable structural definition; an object retains its historical definition reference. Operational state, such as an outcome ledger, may require independent durability and is not automatically reconstructed by replay.

## Observer, adapter, lens and experience

An observer can be a graphical game, a headless AI interface or a read-only history viewer. Simulation and candidate submission are optional. A graphical observer might predict an ownership change while waiting for acceptance; reconciliation reassesses that prediction using canonical records and correlated outcomes.

An adapter shapes data into a stable representation. A lens interprets relevance or meaning. Experience includes rendering, input and local feedback. For example, a canonical building can appear as a 3D model in one observer and a text entry in another. Neither representation changes canonical ownership. A lens is not an access-control mechanism.

## Terminology maintenance

Use the same terms across architecture, specification and implementation. When introducing a term in another document, link to this primer or the relevant normative specification. Avoid treating illustrative examples as requirements. Historical documents may retain earlier vocabulary when clearly identified as historical.
