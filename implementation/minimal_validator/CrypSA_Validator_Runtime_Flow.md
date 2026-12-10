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
| Storage or dependency failure | Operational error; fail closed; resolve uncertain commits before reprocessing |
| Commit uncertain | Resolve persisted outcome before retry |
| Commit succeeded, response lost | Authorized identical retry returns original outcome |
| Projection stale | Rebuild before further acceptance |
| Broadcast lost | Recover contiguous history prefix |

The ledger is operational, not canonical history. Initial retention is universe lifetime with bounded intake; production retention is unresolved. No claim of exactly-once delivery; consequences are applied at most once per accepted submission.

## Observer reconciliation

Read-only observers are valid. Interactive observers may predict and submit. Apply contiguous records in order, deduplicate verified identical records, detect conflicts and recover gaps. Correlate outcomes with source_event_id; reassess dependent predictions on rejection. Reconnect resolves pending submissions and restores prefix. Convergence requires reachable trusted authority, eventual delivery and complete compatible dependencies.

## Isolation and replay

Initial reference serializes acceptance. Compatible actions sharing a scope may both commit. Optimizations must preserve equivalent serializable outcomes and global invariants. Replay applies versioned resolved consequences, not current eligibility rules. No implicit clock, randomness or mutable external dependency. Historical semantics and immutable genesis are required. Authoritative simulation evidence may be used when required, but the validator need not own observer experience.

## Illustrative execution walkthrough

Consider a fresh authenticated claim_tile submission for an unclaimed tile after bootstrap closure.

- Intake parses bounded input and establishes principal and envelope validity. Normalization follows the eventual SPEC02 semantic equality contract.
- Within acceptance isolation, check the bound submission outcome and obtain consistent context. An identical authorized retry returns the original outcome; changed content or a different principal cannot replace it.
- Evaluate the actor's permission, target identity, occupancy, explicit assumptions and mandatory rules. Resolve the new ownership and verify postconditions.
- Construct the canonical consequence with historical semantics, source submission identity and validator-assigned metadata. Allocate the next sequence as part of the atomic commit, not as a separately durable reservation.
- After commit, apply the resolved consequence to the projection or reconstruct it if necessary. No further acceptance may use stale context.
- Return the outcome and expose the committed record for delivery. In later transport stages these may arrive independently. The observer applies only a contiguous verified prefix and reconciles any dependent prediction.

A competing claim for an already owned exclusive tile is evaluated against the consistent context and applicable rules. A definitive rejection commits its bound outcome without extending history. A storage error or uncertain commit is not a domain rejection. Resolve uncertainty before retrying.

## Conceptual control flow

```text
Bounded intake and authentication
  -> envelope and principal/content binding
  -> acceptance isolation and outcome lookup
     -> existing authorized outcome: return it
     -> new bound submission: consistent context and checks
        -> eligible resolved effects: atomic event + sequence + outcome
        -> definitive rejection: atomic outcome only
  -> committed record: projection update / recovery
  -> outcome and committed-record delivery (independent)

Intake errors, binding denials and operational failures are separate.
Uncertain commit: resolve before reprocessing.
```

This flow is illustrative; exact error precedence and physical transaction mechanisms remain design work. Compatible same-scope operations are not automatically rejected. The validator may use trusted simulation evidence where required, but local UI and presentation do not confer authority.

See [Minimal Validator](CrypSA_Minimal_Validator_v0.1.md), [Runtime invariants](CrypSA_Validator_Runtime_Invariants.md) and [Consistency Model](../../spec/CrypSA_Consistency_Model.md).
