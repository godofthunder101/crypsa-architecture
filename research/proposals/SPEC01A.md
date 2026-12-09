# SPEC01A — Authority and terminology
Status: PROPOSED, awaiting approval. Non-authoritative. Baseline 2aef1effa5ec29747d61444014625dfa97649648.
Sources: spec/README.md; spec/CrypSA_Spec_Status.md; spec/CrypSA_Truth_vs_State.md; CrypSA_Terminology_Primer.md (all read at baseline).

| ID | Issue | Proposed resolution |
|---|---|---|
| TERM-01 | All state described as replay-derived | Restrict deterministic reconstruction to derived canonical state; distinguish predicted, local, interpreted, presentation and operational state. |
| TERM-02 | Validator called source of truth | Validator is acceptance authority; history is authoritative record. |
| TERM-03 | Validation conflated with acceptance | Successful checks do not establish canonical truth until atomic acceptance; durability details deferred SPEC01D. |
| TERM-04 | README stable claim conflicts with status | Reference maturity register; no promotion without evidence. |
| TERM-05 | Canonical scope excludes derived canonical state | Permit qualified term derived canonical state; it is not authoritative. |
| TERM-06 | All servers host validator | Server is infrastructure, validator logical role; servers may host other services. |
| TERM-07 | Observer must simulate and submit | Observer consumes canonical reality; simulation and submission are optional capabilities, subject to later profile definition. |
| TERM-08 | Wrong runtime spec filename | CrypSA_Runtime_Spec_v0.1.md |
| TERM-09 | Wrong primer location | Root CrypSA_Terminology_Primer.md |
| TERM-10 | Wrong state model reference | ../architecture/CrypSA_State_Model.md from spec |

## Proposed contracts
Specification governs runtime; architecture explains logical responsibilities; terminology primer governs vocabulary subordinate to spec; implementation/conformance cannot override spec; research/teaching/exploratory are nonnormative. Maturity independent of authority. Draft requirements provisional within declared scope; transport does not override canonical semantics. Resolve contradictions explicitly, retain existing runtime precedence pending review.
MUST/MUST NOT mandatory/prohibited; SHOULD recommended with justified exceptions; MAY optional. Do not silently convert guidance to requirements.
Validator determines acceptance; canonical history records accepted immutable consequences; derived canonical state is reconstructable projection. Candidate -> validation -> eligible consequence -> atomic acceptance -> canonical event -> distribution/replay. No acceptance on failed commit.
Invariant: condition required of canonical reality. Validation rule: executable constraint check. Universe: system context for identities/history. Genesis: defined reconstruction starting context. Replay: deterministic reconstruction from history and required historical dependencies. Snapshot: nonauthoritative checkpoint. Adapter transforms representation; lens interprets context; neither establishes truth.
State categories: derived canonical (replay), predicted (speculative), observer-local (simulation), interpreted (lens), presentation (UI), operational (sessions/queues). Only derived canonical state must reconstruct from history and required dependencies.
Maturity: Draft provisional; Defined consistent; Testable explicit verification criteria; Stable sufficient implementation and verification evidence for declared scope. Existing statuses unchanged.

## Acceptance and scope
Review ten findings and proposed resolutions; preserve logical boundaries and original vision; no implementation choices or maturity promotions. After owner approval prepare anchored changes to affected normative documents and audit links/terminology. SPEC01B event contracts next. No runtime tests executed. This proposal does not modify authoritative specification.
