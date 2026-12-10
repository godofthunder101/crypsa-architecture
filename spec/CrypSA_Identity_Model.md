# CrypSA Identity Model Spec v0.1

Normative within scope; see [approved amendments](CrypSA_Contract_Amendments_v0.1.md).

## Identity and definition
Universe, object, genome, submission, canonical record, actor and authenticated principal identifiers have distinct semantic roles. Actor identity is not proof of principal authority. Object identity MUST be unique within its universe for the entire lifetime of that universe, including destroyed objects.

## Minting and lifecycle
An object exists only after an accepted canonical record establishes its identity, immutable genome reference and resolved initial state. A domain event MAY combine minting, placement and resource debit atomically; no separate mint record is required. Observer-proposed object IDs are the initial profile; uniqueness MUST be checked through atomic acceptance. Future validator allocation must record the resolved ID, never regenerate it during replay.

Nonexistent → canonically created → active → canonically destroyed. Destruction preserves historical identity and a derived tombstone. Destroyed IDs MUST NOT be reused. Destroyed objects MUST NOT be targets of ordinary mutation; historical references remain resolvable without restoring active identity. Archival storage is not destruction.

## Reference roles
Existing mutable targets must exist and be eligible; new identities must never have been used; historical references may resolve destroyed identities; genome references must resolve immutable definitions. Authorization is independently required. The identity registry, including tombstones, is a reconstructable projection, not authority.

## Genomes
See [Genome Model](CrypSA_Genome_Model.md). Objects retain their original published definition version. Missing or altered historical dependencies fail closed; no default substitution or silent migration.

## Genesis
See [Genesis Model](CrypSA_Genesis_Model.md). Bootstrap creation follows canonical minting and bounded authority; no implicit object creation.

## Verification
Test duplicate and destroyed ID reuse, historical references, unauthorized mutation, atomic multi-effect creation, concurrent collision and registry reconstruction. Exact schemas and fixtures deferred SPEC02.

## Explanatory lifecycle example (non-normative)

A placement proposal may request a new object identifier such as obj_123 and a published mining_station_v1 definition. Acceptance resolves its identity, initial state, placement and any resource debit in one record. Before acceptance the proposed identifier does not establish an existing canonical object.

An active station may receive authorized canonical modifications. Destruction ends its active lifecycle but leaves its identity available for historical references. A later station cannot reuse obj_123. Archiving records for storage is distinct from destroying the object.

The derived identity registry can expose object identifier, frozen definition reference, lifecycle status and relevant derived state. Tombstones preserve lifetime uniqueness during reconstruction. A registry cache is not independent authority.

A later mining_station_v2 definition does not alter existing v1 objects. Published definitions remain immutable. Explicit migration, dynamic publication and alternative identifier allocation are future extensions, not initial-profile capabilities.

| Reference role | Illustrative check |
| --- | --- |
| New object | Never used in this universe |
| Existing mutable object | Exists and is eligible for the requested change |
| Historical object | May resolve a destroyed identity |
| Definition | Resolves the required immutable version |

Identifier uniqueness does not establish authorization. A principal may know another actor's object identifier without having permission to modify it. Concurrent proposals using the same new identifier require atomic collision handling. Stable references improve historical inspection but entail definition retention, registry and version-management costs. See [Event Model](CrypSA_Event_Model.md).
