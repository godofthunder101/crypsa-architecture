# CrypSA Runtime Model

Conceptual architecture; [runtime specification](../spec/CrypSA_Runtime_Spec_v0.1.md) governs behavior.

Genesis and historical dependencies establish reconstruction context. Canonical history records accepted evolution. Validator is acceptance authority.

1. Interactive observer proposes intent; local-only actions need no canonical submission.
2. Authenticate and bind submission; resolve retries.
3. Validate consistent context and resolve consequences.
4. Atomically commit event, sequence and outcome, or record rejection without event. Operational failure is distinct.
5. Update or rebuild projection; deliver outcome and committed records independently.
6. Observers apply contiguous ordered history, recover gaps and reconcile predictions where applicable.

Read-only observers need not submit or simulate. Derived canonical state is reconstructable, operational ledger independently persisted where required. Snapshots accelerate replay without replacing history. Local and remote deployment share the same canonical contract. See [Observer Model](CrypSA_Observer_Model.md), [Invariant Boundary](CrypSA_Invariant_Boundary.md) and [State Model](CrypSA_State_Model.md).
