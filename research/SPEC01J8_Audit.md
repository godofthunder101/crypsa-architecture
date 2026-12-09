# SPEC01J8 — Candidate audit receipt

Status: PARTIAL PASS / REVIEW REQUIRED. Audited candidate 7ae683e6058baa2d66d5e6c36ffbcfd1717d680b; corrective documentation tip 95e8c670f0d9e774713cac4c7486e45199e8a78a. Original baseline 2aef1effa5ec29747d61444014625dfa97649648.

## Evidence
Complete recursive trees compared: 40 changed/added blobs before corrections, zero deletions; teaching unchanged. 17 spec Markdown files scanned for simple relative inline link targets: 56 targets, zero missing. Not a full repository link/anchor or external URL audit. Existing docs gate workflow and shell script inspected, not executed. Conformance register retrieved: 100 unique scenario IDs, 35 groups, 20 invariant mappings; no executable tests.

## Decision coverage (document presence, not semantic proof)
D01 Truth vs State, Terminology, State Model; D02 Event; D03 Validation; D04–05 Consistency; D06 Identity/Genome; D07 Genesis; D08 Replay; D09 Snapshot; D10 Version/Portability; D11 Runtime/Transport/Observer; D12 Status/Conformance. Governing amendment remains precedence contract.

## Corrections
Added Draft entries for Genome, Genesis, Portability; clarified authority of indexes and evidence; corrected spec index reconstruction and contradiction policy; root README all-state claim and acceptance diagram corrected, candidate warning added. No maturity promotion.

## Open release blockers
J8-01 docs gate still recommends legacy phrases; bash arithmetic increment under set -e and diff-only fence tracking require executable review; workflow only triggers PR/main. J8-02 wider root introductions, diagrams, architecture and implementation guidance need targeted alignment; preserve teaching and historical research. J8-03 repository-wide relative links, anchors and informal references not audited. J8-04 semantic coverage review: C01 mapping of invariant 2 needs explicit sequence vs delivery checks; DEV06 dedicated tests; earlier cost/identity/transfer scenarios require fixture staging. J8-05 compare consolidated documents against original sections to detect unintended loss; explicit review before merge. J8-06 exact schemas, numeric semantics, provenance, bootstrap closure and encoding remain SPEC02, not release claims. No runtime verification.

Recommendation: SPEC01J8B close documentation and gate blockers, then owner review. Do not merge or claim final consistency pass yet.
