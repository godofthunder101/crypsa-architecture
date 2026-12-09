# Proposed development programme
Pending approval. Preserve public specification and frozen teaching prototype. Separate private volatile runtime repository is a proposal, not created.
| Milestone | Acceptance |
|---|---|
| R11 | Research summaries archived, nonauthoritative |
| SPEC01 | Resolve critical contradictions and terminology |
| SPEC02 | Machine-readable contracts, genesis, identity, historical definitions, valid/invalid fixtures |
| DESIGN01 | Approve language, boundaries, storage, conformance |
| DEV01 | Pure validator, tile claim, deterministic replay, semantic inspection |
| DEV02 | Two observers, conflict, prediction and convergence |
| DEV03 | Durable atomic acceptance and crash recovery |
| DEV04 | Separate processes, transport faults, remote parity |
| DEV05 | Snapshot integrity and reconnect equivalence |
| DEV06 | Human/AI semantic workshop and evidence capture |
| DEV07 | Mint lifecycle and historical compatibility |
| DEV08 | Portable export and independent replay |
| EXP01 | Comparative performance/scalability benchmarks |
| EXP02 | Multi-engine observer autonomy and hybrid simulation |

Candidates: C# reference runtime, SQLite durable backend, Rust independent replay, optional TypeScript observer. Not adopted. Begin with exclusive tile claim, then mint/place/destroy/transfer/extract. No consensus, sharding, offline merge, advanced anti-cheat or custom storage engine in initial scope. Security and observability begin early. Correctness before optimization.
