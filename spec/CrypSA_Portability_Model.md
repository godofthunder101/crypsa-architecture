# CrypSA Portability Model v0.1

Normative candidate contract under [approved amendments](CrypSA_Contract_Amendments_v0.1.md).

## Reconstruction package
A portable reconstruction package MUST preserve manifest, immutable genesis, canonical history, historical definitions and compatible consequence semantics. Include a compatible interpreter or sufficient semantics to implement one. Snapshots and conformance fixtures may accompany the package. Exact format, integrity encoding and compatibility declarations deferred SPEC02. Package integrity does not alone establish trusted authority or correct replay.

## Reconstruction versus continuation
Reconstruction MUST NOT confer acceptance authority. Authorized continuation additionally requires the complete required durable submission outcome ledger, authorized operational configuration and controlled exclusive authority handover. Resolve uncertain commits and verify the transferred consistent boundary and required dependencies before enabling destination acceptance; the source MUST be fenced from acceptance before the destination becomes authoritative. Missing required operational context blocks safe continuation claims. Live transfer and distributed authority are deferred. Experimental clones require a separate universe identity and explicit provenance/remapping contract; exact mechanism deferred.

## Evidence levels
P0 readable records; P1 reconstruction with original runtime; P2 compatible replacement runtime; P3 independent replay equivalence; P4 authorized continuation. These are proposed evidence levels, not demonstrated capabilities. Independent replay must not merely share the reference application logic.

## Verification
Compare normalized canonical state at identical history boundaries, preserve failing fixtures, test missing dependencies and verify reconstruction does not grant write authority. See [Replay Model](CrypSA_Replay_Model.md) and [Versioning](CrypSA_Spec_Version.md).
