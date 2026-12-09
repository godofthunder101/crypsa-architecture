# Consolidated findings and proposed decisions
All proposals pending owner approval.
| ID | Finding / workstream | Priority |
|---|---|---|
| W01 | Specification contradictions: observer_time optionality, source_event_id, rejection reason/codes, snapshot required vs optional, sequence names, maturity, stale links. | Critical |
| W02 | Canonical authority: append-only immutable history; no observer or UI bypass; distinguish all state from canonical state. | Critical |
| W03 | Identity/Mint: mint existence exception, tombstones, immutable historical genomes, strict recursive validation, rule versioning. | Critical |
| W04 | Transactions: validator-derived scopes and consequences, deterministic context, compatible operations vs exclusive conflicts. | Critical |
| W05 | Persistence: atomic event/outcome commit, durable retry identity, stale projection prevention, crash recovery. | Critical |
| W06 | Reconstruction: explicit genesis, sequence continuity, numeric semantics, historical dependencies, fail closed, snapshot equivalence. | Critical |
| W07 | Observer: prediction dependencies, canonical vs experiential correction, trusted simulation evidence. | High |
| W08 | Transport: universe identity, reorder/dedupe/gap repair, local/remote equivalence. | High |
| W09 | Security: authentication, authorization, confidentiality, compromised validator assumptions, limits. | High |
| W10 | Inspection: semantic discovery/actions, provenance, human/AI parity, isolated test controls. | High |
| W11 | Portability: versioned export, independent replay, multiple lenses. | Research |
| W12 | Scale: measure before optimizing, retention, indexes, distribution. | Research |

Proposed ADR topics: 001 event schema; 002 retry identity/content binding; 003 sequence continuity; 004 genesis; 005 genome preservation; 006 validation context; 007 atomic durability; 008 numeric semantics; 009 event versioning; 010 ownership boundaries; 011 snapshot integrity; 012 semantic inspection. No decisions adopted.
