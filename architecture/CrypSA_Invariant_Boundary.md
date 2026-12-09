# CrypSA — Invariant Boundary

Architecture; normative behavior in [Validation](../spec/CrypSA_Validation_Model.md) and [Consistency](../spec/CrypSA_Consistency_Model.md).

The invariant boundary is the mandatory interface between proposed intent and canonical acceptance. No observer, adapter, lens, UI or administrative interface may bypass it. Validator alone extends immutable history through atomic acceptance; validation success alone does not establish a record.

Inputs include authenticated authority, candidate, consistent canonical context, versioned rules and explicit trusted evidence. Mandatory checks and resolved postconditions precede atomic commit. Equivalent inputs yield equivalent decisions and consequences. Rejection leaves history unchanged; operational failures and pending outcomes are distinct. Architectural invariants also require storage and replay enforcement.

Deployment may use function calls or remote messages without changing the contract. Replay consumes accepted records and reconstructs derived canonical state; other state need not be replay-derived. See [State Model](CrypSA_State_Model.md).
