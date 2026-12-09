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
