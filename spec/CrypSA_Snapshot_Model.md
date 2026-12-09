# CrypSA Snapshot Model Spec v0.1

Normative within scope; see [approved amendments](CrypSA_Contract_Amendments_v0.1.md).

## Purpose and profile
Snapshots are non-authoritative derived checkpoints. Full snapshots are required for the complete initial runtime profile; earlier milestones may explicitly defer them. Partial and incremental snapshot formats are deferred. Snapshots never replace canonical history.

## Required bindings
A full snapshot MUST contain derived canonical state, universe identity, canonical sequence, last canonical event identity (explicit genesis sentinel at zero), history prefix digest, genesis digest, snapshot schema version, required historical dependency references and state digest. Exact fields, encoding and digest algorithms deferred SPEC02. No candidate, speculative, observer-local or operational ledger data belongs in canonical state snapshots.

## Verification
Integrity, membership in the intended history prefix and correctness of derivation are separate checks. A checksum alone does not establish correct derivation or authority. Require trusted provenance or verified reconstruction in addition to integrity and prefix checks. Snapshot state MUST equal full replay at its declared boundary.

## Recovery
Verify snapshot before use; apply contiguous tail from sequence N+1 to desired head. Snapshot plus tail MUST equal full replay at the same head. Invalid, incompatible or corrupt snapshot MUST be discarded and rebuilt from valid history. Missing required history/dependencies fails closed. Never silently substitute defaults or treat a snapshot as genesis.

Snapshots are immutable checkpoints; replacement creates a new checkpoint. Old snapshots may be removed without removing required history. Frequency, compression and storage technology remain implementation choices subject to correctness.

## Verification scenarios
Test every boundary of small histories, genesis sentinel, wrong universe, wrong prefix, corrupt state, incompatible schema, missing tail and fallback equivalence. Measure recovery cost separately from correctness. See [Replay Model](CrypSA_Replay_Model.md).
