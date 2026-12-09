# CrypSA Terminology Primer

This primer defines shared vocabulary subordinate to [runtime specifications](spec/README.md) and [approved contract amendments](spec/CrypSA_Contract_Amendments_v0.1.md). Architecture explains logical responsibilities; implementation, research and teaching cannot override normative requirements.

## Mental model

Truth: canonical history and acceptance. Translation: adapters. Interpretation: lenses. Experience: observer interaction and presentation. These are logical responsibilities, not mandatory physical modules.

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
| Invariant | Condition required of canonical reality |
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
