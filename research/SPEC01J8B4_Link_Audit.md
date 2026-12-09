# SPEC01J8B.4 — Link audit evidence

Audited commit: `5b49cce79c32a714237e1dd09485742baa9a87a3`.

Link Audit run 48431388596 (#7) and Docs Gate run 48431388568 (#142) completed successfully. The audit job log reports one regression test passing, 126 Markdown documents, 119 checked internal targets, zero missing hyperlink targets, zero recognized external targets, zero recognized fragments and zero reference definitions. Seven informal filename advisories remain, all in teaching material.

## Historical exceptions

- Codebase_Walkthrough.md line 21, README.md lines 11–12, Start_Here.md lines 9–10 under teaching/CrypSA_teaching_prototype: six occurrences of obsolete architecture filenames CrypSA_Adaptor_Model.md and CrypSA_Client_Observer_Model.md. Current navigation equivalents are architecture/CrypSA_Adapter_Model.md and architecture/CrypSA_Observer_Model.md. These are navigation equivalents, not assertions of identical historical semantics.
- implementation/CrypSA_Teaching_Prototype_Layers.md line 31 under that prototype: implementation/CrypSA_Refactor_Guardrails.md is a prototype-root-relative informal reference; the file exists in the prototype implementation directory.

Preserve the teaching files unchanged. Recursive tree comparison against main found all 66 teaching blobs identical, no additions or removals. The six obsolete references already lack their named targets on main.

## Scope and limitations

This is a scoped static PASS, not full Markdown or external URL validation. Approximate anchor and reference-definition handling is exercised by fixtures but no such targets were recognized in this repository scan. Inline code, complex Markdown, HTML links and external availability are not comprehensively verified. Informal filename resolution is heuristic. Node 20 action deprecation warning remains for infrastructure review. No runtime conformance follows.

Evidence: GitHub Actions runs 48431388596 and 48431388568, pinned revision above. No documentation repairs were required for recognized active targets. Carry the limitations into final candidate review.
