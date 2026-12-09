# SPEC01G — Consolidated remediation audit
Status PROPOSED, non-authoritative, awaiting owner approval. Original baseline 2aef1effa5ec29747d61444014625dfa97649648; six proposals reread at 43261486494f822dbf9ce3fa689c118070c7f485. 70 registered findings, 88 proposed scenarios (overlap, not unique defects/tests).
## Audit corrections
G01 history authoritative evolution within immutable genesis and historical semantics. G02 narrow bootstrap authority, explicit closure, no invariant bypass. G03 distinguish actor from authenticated principal; ledger binds provenance, public history need not expose credentials; exact provenance contract SPEC02. G04 semantic equality excludes informational observer time and transport metadata; consequential time explicit verified input. G05 terminal ledger only for safely identifiable principal-bound requests with comparable content; malformed/unauthenticated intake separate. G06 lifetime retention initial reference profile, bounded intake and growth measurement; production retention unresolved. G07 static immutable genesis registry initially; dynamic publication/retirement deferred. G08 observer-proposed IDs initially; optional validator allocation atomic and recorded, never regenerated in replay. G09 integrity, history membership and derivation correctness distinct; trusted provenance or replay verification. G10 experimental versions may break compatibility but no silent reinterpretation; retain compatible semantics/runtime. G11 reconstruction not continuation; controlled exclusive authority handover required, live transfer deferred; experimental clone separate universe identity with explicit provenance/remapping contract. G12 staged profiles not full compliance. G13 outcome and event delivery independent, correlate and apply in order. G14 dependent predictions reassessed on rejection. G15 lenses not access control; restricted reconstruction deferred. G16 deduplicate tests and stage fixtures.
## Approval register
D01 authority hierarchy and normative terminology (A).
D02 distinct intent/consequence contracts and optional informational time (B).
D03 explicit validation context, authorization, terminal/operational outcomes (C).
D04 universe-scoped principal-bound idempotency, contiguous ordering and atomic acceptance (B-D).
D05 serialized reference acceptance, durable ledger and declared failure model (D).
D06 permanent identities, tombstones, atomic creation and immutable genomes (E).
D07 immutable genesis and bounded bootstrap authority (E-F).
D08 deterministic versioned replay, resolved consequences, bounded checked integers (F).
D09 full snapshots with integrity and provenance, equivalence to full replay (F).
D10 portable reconstruction distinct from exclusive authorized continuation (F-G).
D11 observer capability profiles, ordered application and prediction reconciliation (A,G).
D12 staged conformance, no maturity promotion without evidence (A-G).
All decisions proposed; G refinements take precedence within proposal set only. Exact schemas, numeric widths, canonical serialization, digest, bootstrap closure, provenance and rejection precedence deferred SPEC02. Language/storage deferred DESIGN01. No authoritative changes.
## Staging
DEV01 volatile core: bootstrap, tile claim, ordered history, pure validation/replay, in-process idempotency. DEV02 competing observers and prediction. DEV03 durable acceptance and crash recovery. DEV04 transport and reconnect basics. DEV05 full snapshots and equivalence. DEV06 semantic workshop. DEV07 expanded Mint/lifecycle. DEV08 independent replay/package. No full profile claim until mandatory contracts verified. Deferred dynamic genomes, scoped replay, distributed authority, arbitrary scripting, trustless verification and performance optimization.
## Next gate
Owner approval of consolidated decisions; prepare anchored normative documentation patch on separate branch, review diff and links, then SPEC02 machine-readable contracts and fixtures. Map all 88 proposed scenarios and original 20 runtime invariants to deduplicated staged requirements. No tests executed, no benchmarks, no full repository link audit in this round.
