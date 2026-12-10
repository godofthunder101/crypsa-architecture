# CrypSA Genesis Model v0.1

Normative candidate contract under [approved amendments](CrypSA_Contract_Amendments_v0.1.md).

Genesis is immutable reconstruction context at canonical sequence zero. It binds universe identity, specification profile, genesis schema version, initial validated genome registry, rule semantics references, initial canonical context and integrity metadata. Exact schema, encoding and digest algorithm deferred SPEC02.

## Bootstrap
Initial object registry is empty. Initial actors, objects and resources are established through explicit accepted canonical bootstrap records starting at sequence one. Genesis MUST NOT implicitly create objects. Bootstrap authority is narrowly scoped, established by immutable configuration independently of preexisting canonical actors. It permits only defined initialization actions, cannot bypass mandatory invariants, authorization or atomic acceptance, and closes permanently when initialization completes. Exact authorization, actor provenance and closure mechanism deferred SPEC02; closure must be enforceable after reconstruction and restart.

## Reconstruction
Genesis plus ordered canonical history and preserved historical dependencies defines derived canonical state. Genesis cannot be silently replaced or mutated. Missing, altered or incompatible required context fails closed. A snapshot is not genesis. A reconstruction package does not confer acceptance authority.

## Verification
Test repeatable genesis, wrong universe/context, unauthorized bootstrap, post-closure bootstrap denial, atomic creation and reconstruction after restart. Exact fixtures deferred SPEC02.
