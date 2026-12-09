# CrypSA Identity Model Spec v0.1

Normative within scope; see [approved amendments](CrypSA_Contract_Amendments_v0.1.md).

## Identity and definition
Universe, object, genome, submission, canonical record, actor and authenticated principal identifiers have distinct semantic roles. Actor identity is not proof of principal authority. Object identity MUST be unique within its universe for the entire lifetime of that universe, including destroyed objects.

## Minting and lifecycle
An object exists only after an accepted canonical record establishes its identity, immutable genome reference and resolved initial state. A domain event MAY combine minting, placement and resource debit atomically; no separate mint record is required. Observer-proposed object IDs are the initial profile; uniqueness MUST be checked through atomic acceptance. Future validator allocation must record the resolved ID, never regenerate it during replay.

Nonexistent → canonically created → active → canonically destroyed. Destruction preserves historical identity and a derived tombstone. Destroyed IDs MUST NOT be reused or ordinarily modified. Archival storage is not destruction.

## Reference roles
Existing mutable targets must exist and be eligible; new identities must never have been used; historical references may resolve destroyed identities; genome references must resolve immutable definitions. Authorization is independently required. The identity registry, including tombstones, is a reconstructable projection, not authority.

## Genomes
See [Genome Model](CrypSA_Genome_Model.md). Objects retain their original published definition version. Missing or altered historical dependencies fail closed; no default substitution or silent migration.

## Genesis
See [Genesis Model](CrypSA_Genesis_Model.md). Bootstrap creation follows canonical minting and bounded authority; no implicit object creation.

## Verification
Test duplicate and destroyed ID reuse, historical references, unauthorized mutation, atomic multi-effect creation, concurrent collision and registry reconstruction. Exact schemas and fixtures deferred SPEC02.
