# CrypSA Validator Runtime Flow

Non-authoritative implementation guidance; [specification](../../spec/README.md) governs. Logical stages do not prescribe physical modules or rejection precedence.

## Submission and acceptance

1. Bounded intake, authentication, envelope validation and principal/content binding. Safely identify universe and submission; never disclose an outcome before authorization.
2. Within the acceptance isolation boundary, check existing outcome. Identical authorized retry returns original terminal result. Changed content is denied without replacement; other principal denied without disclosure. Resolve uncertain commits before reprocessing.
3. Establish consistent context, derive complete read/write dependencies, check identity, authorization, mandatory invariants, rules and supplied preconditions. Missing required rules or corrupt context fails closed operationally.
4. Resolve consequences and check postconditions without mutating committed history. Equivalent inputs, context, rules, authority and trusted evidence yield equivalent decisions and consequences.
5. Atomically commit resolved event, next contiguous sequence and terminal outcome, or record safely bound definitive rejection without a canonical event. Sequence allocation must not leave gaps on rollback. No terminal acceptance before commit; durable acknowledgement requires declared durable commit.
6. Update derived projection or rebuild from valid genesis, history and historical dependencies. Block further acceptance against stale context.
7. Publish committed canonical records and return outcome independently. Delivery failure does not undo acceptance.

## Outcomes and recovery

| Condition | Behaviour |
|---|---|
| Definitively ineligible bound submission | Machine-readable rejection; no canonical sequence |
| Unidentifiable or unauthenticated intake | Intake error; no unsafe ledger binding |
| Storage or dependency failure | Operational error; fail closed |
| Commit uncertain | Resolve persisted outcome before retry |
| Commit succeeded, response lost | Authorized identical retry returns original outcome |
| Projection stale | Rebuild before further acceptance |
| Broadcast lost | Recover contiguous history prefix |

The ledger is operational, not canonical history. Initial retention is universe lifetime with bounded intake; production retention is unresolved. No claim of exactly-once delivery; consequences are applied at most once per accepted submission.

## Observer reconciliation

Read-only observers are valid. Interactive observers may predict and submit. Apply contiguous records in order, deduplicate identical records, detect conflicts and recover gaps. Correlate outcomes with source_event_id; reassess dependent predictions on rejection. Reconnect resolves pending submissions and restores prefix. Convergence requires reachable trusted authority, eventual delivery and complete compatible dependencies.

## Isolation and replay

Initial reference serializes acceptance. Compatible actions sharing a scope may both commit. Optimizations must preserve equivalent serializable outcomes and global invariants. Replay applies versioned resolved consequences, not current eligibility rules. No implicit clock, randomness or mutable external dependency. Historical semantics and immutable genesis are required. Authoritative simulation evidence may be used when required, but the validator need not own observer experience.
