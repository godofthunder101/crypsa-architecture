# CrypSA Genome Model v0.1

Normative candidate contract under [approved amendments](CrypSA_Contract_Amendments_v0.1.md).

A genome is a published immutable structural definition. The initial profile uses a static validated registry bound to genesis. Drafts may be edited outside canonical reality; publication into the initial registry requires validation before genesis is established.

## Definition contract
Definitions declare identity/version, schema version, rule semantics version, structural state schema, initial state, allowed actions, transitions and constraints. Recursive validation MUST reject malformed nested data, invalid numeric values and unsupported mandatory rules. Published definitions MUST be deeply immutable across runtime boundaries. Exact vocabulary and encoding deferred SPEC02.

Canonical structural constraints are separate from presentation. Visual meshes or cosmetic metadata cannot implicitly determine canonical occupancy or collision.

## Historical preservation
Objects freeze their original genome reference. Required historical definitions and rule interpreters MUST remain resolvable. Missing, altered or unsupported dependencies fail closed. No in-place edits, deletion of required historical definitions, default substitution or silent migration. Integrity digest alone is not authorization.

## Deferred lifecycle
Dynamic publication, retirement, migration, arbitrary scripting, inheritance and composition are deferred. Future publication and retirement require authorized historically recorded eligibility changes; retirement does not alter existing objects or historical semantics. Registry storage and integrity encoding remain unselected.

## Verification
Test nested mutation isolation, malformed definitions, unsupported rules, missing/altered dependencies, historical version preservation and presentation independence. Dynamic retirement tests belong to future profiles.
