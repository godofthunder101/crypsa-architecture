# CrypSA Snapshot Model Spec v0.1

Normative within scope; see [approved amendments](CrypSA_Contract_Amendments_v0.1.md).

## Purpose and profile
Snapshots are non-authoritative derived checkpoints. Full snapshots are required for the complete initial runtime profile; earlier milestones may explicitly defer them. Partial and incremental snapshot formats are deferred. Snapshots never replace canonical history.

## Required bindings
A full snapshot MUST contain derived canonical state, universe identity, canonical sequence, last canonical event identity (explicit genesis sentinel at zero), history prefix digest, genesis digest, snapshot schema version, required historical dependency references and state digest. Exact fields, encoding and digest algorithms deferred SPEC02. No candidate, speculative, observer-local or operational ledger data belongs in canonical state snapshots.

## Verification
Integrity, membership in the intended history prefix and correctness of derivation are separate checks. A checksum alone does not establish correct derivation or authority. Require trusted provenance or verified reconstruction in addition to integrity and prefix checks. Snapshot state MUST equal full replay at its declared boundary.

## Recovery
Verify snapshot before use; apply contiguous tail from sequence N+1 to desired head. Snapshot plus tail MUST equal full replay at the same head. Invalid, incompatible or corrupt snapshot MUST NOT be used. Reconstruct from valid history and required historical dependencies; rebuild a checkpoint if needed. If reconstruction inputs are unavailable, fail closed. Missing required history/dependencies fails closed. Never silently substitute defaults or treat a snapshot as genesis.

Snapshots are immutable checkpoints; replacement creates a new checkpoint. Old snapshots may be removed without removing required history. Frequency, compression and storage technology remain implementation choices subject to correctness.

## Verification scenarios
Test every boundary of small histories, genesis sentinel, wrong universe, wrong prefix, corrupt state, incompatible schema, missing tail and fallback equivalence. Measure recovery cost separately from correctness. See [Replay Model](CrypSA_Replay_Model.md).

## Explanatory checkpoint lifecycle (non-normative)

A checkpoint can be generated periodically, after a configured number of accepted records, during low-load periods or on demand. Its contents must represent one consistent history boundary, not a mixture of projections from different sequences. Creation and publication mechanisms are implementation choices.

For example, a verified full snapshot at sequence 100 can be used to reconstruct sequence 120 by applying records 101 through 120 in order. The result must equal reconstruction from genesis through 120. A valid state digest alone cannot prove that the checkpoint belongs to the intended history or was correctly derived.

### Uses and recovery

| Use | Illustrative behavior |
| --- | --- |
| Startup or late join | Verify a compatible checkpoint and apply its contiguous tail |
| Restart | Restore a verified projection; recover operational outcomes independently |
| Reconnect | Recover the required history boundary and resolve pending submissions |
| Invalid checkpoint | Discard it and reconstruct from valid history and dependencies |
| Missing tail | Recover missing records before advancing |

A checkpoint does not restore authority, replace the outcome ledger or justify deleting accepted records. Snapshot replacement creates a new immutable checkpoint. Older checkpoints can be retired independently of required history.

### Strategies and tradeoffs

The complete initial profile requires full snapshots. Partial snapshots (such as a region or object group) and incremental snapshots (changes relative to an earlier checkpoint) remain future formats. Their eventual designs must preserve full-projection equivalence and account for dependency closure.

More frequent checkpoints can shorten replay tails but increase creation, verification and storage work. Less frequent checkpoints may reduce checkpoint overhead while increasing recovery work. Compression and serialization choices affect size and processing cost. Local files, databases and remote storage are possible implementation choices; none is selected by this specification.

Measure checkpoint creation latency, size, verification cost and reconstruction time at declared history sizes. Performance benefits are hypotheses until measured. See [Consistency Model](CrypSA_Consistency_Model.md) and [Portability Model](CrypSA_Portability_Model.md).
