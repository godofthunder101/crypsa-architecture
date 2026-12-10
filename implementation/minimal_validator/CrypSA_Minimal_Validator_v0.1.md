# CrypSA Minimal Validator v0.1 — staged implementation guidance

Non-authoritative candidate guidance. Follow [specification](../../spec/README.md), [approved amendments](../../spec/CrypSA_Contract_Amendments_v0.1.md) and [traceability](../../spec/conformance/SPEC01J7_Traceability.md). No implementation or conformance is claimed.

## Scope and development order

Complete SPEC02 formal contracts and DESIGN01 technology selection first. Start locally, headless, with one universe, a 4x4 grid, two actors A/B, initially unclaimed tiles, explicit canonical bootstrap and one claim_tile intent resolving to tile.claimed. Genesis binds immutable definitions and rules; bootstrap authority closes permanently. The initial registry is static.

| Stage | Evidence required |
|---|---|
| DEV01 | Volatile sequential acceptance, principal/content binding, immutable history, contiguous sequence, deterministic replay, no bypass |
| DEV02 | Contention, compatible operations, atomic multi-effect fixtures and dependent prediction correction |
| DEV03 | Durable transaction, outcome retention, fault injection and recovery |
| DEV04 | Authenticated transport, independent outcome/event delivery, gap recovery and reconnect |
| DEV05 | Verified snapshots and full replay equivalence |
| DEV06 | Human/AI semantic inspection and submission workshop without privileged mutation |
| DEV07 | Expanded identity and genome fixtures |
| DEV08 | Independent replay and portable reconstruction |

Early stages are explicitly partial profiles. A volatile commit does not imply crash durability. Full initial profile requires all mandatory capabilities and evidence.

## Illustrative candidate and consequence

Candidate fields: schema_version, universe_id, event_id, event_type, actor_id, target_ids, payload, precondition_refs; optional informational observer_time. For claim_tile, target tile_1, actor A and empty precondition_refs are sufficient illustrative intent; mandatory occupancy and authorization checks still apply. Exact wire types and payload schema await SPEC02.

Canonical record fields: schema_version, event_version, universe_id, canonical_event_id, source_event_id, canonical_sequence, event_type, actor_id, target_ids, payload, accepted_at. Resolve tile ownership from verified context; do not replay untrusted candidate intent or revalidate historical eligibility.

## Runtime responsibilities

Authenticate principal, bind submission ID and semantic content, validate consistent context, resolve consequences and check postconditions. Commit event, sequence and terminal outcome atomically. Safely bound definitive rejection records a terminal outcome without allocating a sequence. Operational errors and uncertain commits are distinct. Identical authorized retries return the original terminal outcome if committed; resolve uncertainty before reprocessing; changed content or unauthorized principal must not replace or disclose it.

Derived canonical state is reconstructable from genesis, ordered history and historical dependencies. Block acceptance against stale projections; rebuild before resuming. Publish only after commit. Outcome response and event delivery are independent.

## Deployment and non-goals

Local and remote deployments preserve logical authority; transition requires controlled exclusive handover and operational ledger continuity. Transport is deferred until DEV04. No distributed authority, production scalability, arbitrary genome scripting, restricted reconstruction or offline shared-world merge in the initial profile. Authoritative simulation evidence is permitted where required; this small fixture does not need it.

## Acceptance evidence

Pin specification, implementation, fixture and environment. Test accepted claim, occupied tile rejection, identical retry, changed-content reuse, unauthorized actor, wrong universe, immutable records, bootstrap closure, no bypass and full replay equivalence. Extend fixtures for later stages; do not infer correctness from one successful demonstration. Preserve failures and distinguish structural documentation checks from runtime conformance.

## Practical local quick start (illustrative, not implemented)

1. Establish the immutable genesis for the grid fixture, with an empty object registry at sequence zero. Apply the authorized canonical bootstrap records and close bootstrap authority.
2. Connect a headless observer and reconstruct the resulting projection. Establish the authenticated principal for actor A.
3. Submit claim_tile targeting an eligible unclaimed tile, using a fresh submission identity and the complete candidate envelope. Empty explicit preconditions do not waive occupancy or authorization checks.
4. Resolve the claim under consistent context. Atomically commit tile.claimed, its next sequence and terminal outcome, or record a safely bound definitive rejection without a sequence.
5. Apply the committed record to the observer projection and correlate the outcome. Compare incremental application with full reconstruction. Repeat the submission and verify no additional consequence.

This is a proposed DEV01 walkthrough, not an executable command sequence or evidence of success. DEV02 adds contention and prediction fixtures; remote delivery and reconnect are DEV04, and verified snapshot-assisted recovery is DEV05.

## Logical components and deployment

| Component | Responsibility |
| --- | --- |
| Intake | Bounded parsing, authentication and envelope checks |
| Acceptance core | Binding, consistent context, domain checks and resolved effects |
| Transaction store | Atomic history, sequence and terminal outcome commitment |
| Replay | Version-aware deterministic reconstruction |
| Inspection | Read-only semantic views and evidence |
| Observer | Optional intent submission and prediction, canonical reconstruction |
| Transport | Later authenticated messaging and catch-up |

These are logical responsibilities, not selected libraries or physical modules. The local observer can call the same acceptance interface in-process; a later remote observer uses a transport boundary. Neither deployment permits bypassing the acceptance core. Moving an existing universe requires controlled authority handover and ledger continuity.

A passing local demonstration establishes only the tested local behavior. Remote delivery, crash durability, snapshots and independent replay require separate evidence. See [Local-first development](../CrypSA_Local_First_Development_Approach.md), [Runtime flow](CrypSA_Validator_Runtime_Flow.md) and [Runtime test plan](CrypSA_Validator_Runtime_Test_Plan.md).
