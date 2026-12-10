# Conformance planning index

Non-normative verification guidance subordinate to the [approved contracts](../CrypSA_Contract_Amendments_v0.1.md). No runtime conformance claimed.

- [Original traceability](SPEC01J7_Traceability.md): 100 scenarios, 35 groups, 20 invariants.
- [Negative coverage](SPEC01J8B6_Negative_Coverage.md): N01–N21.
- [Fault recovery](SPEC01J8B6_Fault_Recovery.md): F01–F20.
- [Semantic workshop](SPEC01J8B6_Semantic_Workshop.md): S01–S18.
- [Development gates](SPEC01J8B6_Development_Gates.md): allocation, regression and evidence rules.

## Decision acceptance review

| Decision | Observable acceptance criterion | Evidence references |
|---|---|---|
| D01 | Static review finds no subordinate override or unsupported maturity claim; inspection distinguishes operational/local state from canonical projection; no alternate mutation path | C08–C10,S07,S13,N21 |
| D02 | Required fields validated; accepted record contains resolved consequences rather than forged claims | C01–C05,C15,N01 |
| D03 | Mandatory checks enforced; unsafe binding and operational failure distinct from rejection; protected outcomes not disclosed | C02–C06,C35,N02,N04–N06 |
| D04 | Contiguous sequence and complete atomic effects across contention and recovery | C07,C13–C15,F01–F05 |
| D05 | Identical retry returns original bound outcome; changed content and other principal cannot replace it; durable recovery preserves ledger | C04,C13,C19,N03,N08,F06–F11 |
| D06 | Lifetime ID uniqueness and historical tombstone resolution | C26,C27,N10 |
| D07 | Bootstrap permanently closes; published nested definitions immutable | C09,C28,C29,N09,N11 |
| D08 | Independent expected historical projection remains equivalent after current rules change; missing or unsupported historical semantics fail closed | C10–C12,C29–C31,N12 |
| D09 | Correctly derived checkpoint plus tail equals full replay; self-consistent but false checkpoint rejected | C24,C25,N13,N14,F17–F19 |
| D10 | Package reconstructs without conferring authority; if continuation implemented, controlled handover verifies complete ledger/configuration, resolves uncertain outcomes, fences source before destination acceptance, and interruption never enables two authorities; clone identity distinct if implemented | C31,C32,N19,N20,F20; conditional handover review and fixture |
| D11 | Ordered observer recovery, optional read-only operation, trusted evidence and equivalent authorized human/AI effects | C16,C21–C23,N15–N18,S01–S18 |
| D12 | Every applicable mandatory obligation has pinned evidence and independent expected result; missing evidence blocks promotion | N21, development gates |

D10 handover fixture is conditional, not a new implementation milestone: attempt submissions at both source and destination before, during and after transfer; verify at most one authorized acceptance authority, no lost committed history or bound outcomes, and safe blocking on incomplete transfer. Exact fencing mechanism deferred DESIGN01 or extension design. D01 static review belongs to specification closure and each applicable stage; D08 historical fixtures apply from first use of versioned semantics.

Allocation review at 13c4d50815b58a3b8471359accca10bbc233384a: C01–C35 assigned or deferred; N01–N21 assigned or conditional; F01–F20 assigned; S01–S18 assigned DEV06. 159 registered entries overlap; no executable test count implied. Docs Gate 168 and Link Audit 33 passed. This is a planning-level coverage review, not proof of exhaustive executable coverage.
