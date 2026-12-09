# CrypSA Specification Versioning (v0.x Policy)

Current specification set: v0.1 experimental. This candidate is not a released specification. See [approved amendments](CrypSA_Contract_Amendments_v0.1.md).

## Version authority
Implementations MUST declare targeted specification revision and conformance profile. The specification is coherent at system level; individual schema and semantic versions remain distinct. No silent mixing of incompatible behavior. Maturity is independent of authority and version number.

## Compatibility
Experimental breaking changes are permitted but MUST NOT silently reinterpret existing universe history. Preserve compatible historical semantics or the original compatible runtime. Declare compatibility and an explicit migration/export policy before upgrading. Historical consequences retain their recorded meaning; new rules govern future eligibility, not historical replay.

Distinguish architecture/specification version, candidate envelope schema, canonical envelope schema, consequence semantics, genome schema/version, rule semantics, genesis schema, snapshot schema, transport protocol and package format. Exact identifiers and compatibility matrix deferred SPEC02. Transport or presentation changes do not by themselves redefine canonical semantics.

## Progression
v0.x is experimental; v1.0 requires coherent verified contracts and explicit compatibility commitments. No version label alone establishes production readiness. Stable changes should preserve declared compatibility; incompatible evolution requires explicit policy. See [Spec Status](CrypSA_Spec_Status.md).

## Preservation
See [Portability Model](CrypSA_Portability_Model.md). Retain required historical dependencies; reconstruction and authorized continuation are distinct.

## Explanatory version management (non-normative)

A specification revision describes a coherent system contract covering event structure, validation, consistency, identity, reconstruction, snapshots and transport. A document normally inherits the specification-set version unless explicitly scoped otherwise. Individual document maturity and implementation evidence are separate from that version.

When a contract changes, review affected specifications, architectural explanations, implementation guidance, examples and conformance fixtures together. A revision identifier should distinguish experimental amendments even when the specification-set label remains v0.1. A candidate branch is not a release.

### Implementation alignment examples

| Change | Compatibility concern |
| --- | --- |
| Candidate envelope change | Intake compatibility and explicit schema support |
| Domain price rule change | Future eligibility; historical resolved debits remain unchanged |
| Consequence semantics change | Preserve compatible historical interpretation |
| Snapshot encoding change | Verify compatibility or rebuild from valid history |
| Transport change | Negotiate supported protocol without silently changing canonical meaning |
| Presentation change | No canonical semantic change merely from a different view |

An implementation may support multiple explicitly declared compatible versions. It must not silently combine incompatible contracts or claim complete conformance from a partial milestone. A compatibility layer is useful only when its behavior is verified against the declared contracts.

### Progression and future work

Experimental revisions may introduce breaking changes with explicit preservation and migration policies. Progress toward a stable release requires coherent contracts, executed conformance evidence and declared compatibility commitments. A stable version label alone does not establish production readiness.

Formal compatibility matrices, migration formats and protocol negotiation remain future design work where not yet specified. Preserve original historical dependencies or a compatible runtime so that experimental evolution does not silently change existing universe history. See [Replay Model](CrypSA_Replay_Model.md) and [Spec Status](CrypSA_Spec_Status.md).
