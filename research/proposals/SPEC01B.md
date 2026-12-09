# SPEC01B — Candidate and canonical event contracts
Status: PROPOSED, pending approval. Non-authoritative. Baseline 2aef1effa5ec29747d61444014625dfa97649648.
Sources read at baseline: spec/CrypSA_Event_Model.md, spec/CrypSA_Runtime_Spec_v0.1.md, spec/CrypSA_Transport_Model.md (draft).
## Findings
EVT-01 observer_time required/optional contradiction; EVT-02 missing source_event_id in event model; EVT-03 candidate payload replay requirement; EVT-04 candidate-plus-metadata conflates intent and consequence; EVT-05 identity namespace undefined; EVT-06 changed-content retry undefined; EVT-07 action/consequence type distinction missing; EVT-08 intended targets may omit affected resources; EVT-09 schema versions absent; EVT-10 stored projection contradiction; EVT-11 validation versus acceptance; EVT-12 mandatory checks versus observer preconditions.
## Proposed contracts
Candidate required: schema_version, universe_id, event_id, event_type (action), actor_id (claimed), target_ids (possibly empty), payload (request parameters), precondition_refs (possibly empty). observer_time optional, informational, never ordering authority. Authenticate principal and authorize actor independently.
Canonical required: schema_version, event_version, universe_id, canonical_event_id, source_event_id, canonical_sequence, event_type (consequence), actor_id (validated), target_ids (affected identities), payload (resolved consequences), accepted_at (validator timestamp). Separate schemas, not candidate plus metadata. Preserve historical dependencies; replay applies accepted consequences, not current validation rules. Version numbers and examples provisional; exact types and canonical serialization deferred SPEC02.
Example: place_structure requests mining_station on tile-42. Validator resolves structure.placed, object identity, immutable genome reference, ownership, occupancy and 50 ore debit. Later price changes must not change historical replay. One candidate yields at most one canonical event with atomic related consequences; multi-event transaction groups deferred.
## Retry proposal
Submission identity unique within universe; bind to authenticated principal and semantic request content. Same principal/ID/content returns original terminal outcome (including rejection); changed content rejects reuse; different principal denied without disclosure; new ID permits new attempt. Wrong universe rejected. Exact content equality, informational metadata treatment, outcome retention and infrastructure failures deferred SPEC01C/D. Mandatory checks derived from trusted context regardless of supplied preconditions.
## Versioning
Architecture, candidate schema, canonical schema, event semantics, genome and transport versions distinct. No automatic coupling or historical rewrite.
## Proposed tests
EVT-T01 optional observer_time; T02 forged actor; T03 forged cost; T04 omitted mandatory check; T05 identical retry; T06 changed request reuse; T07 unknown candidate type; T08 unsupported historical semantics fail closed; T09 changed price replay; T10 wrong universe; T11 atomic consequence failure; T12 missing provenance. No tests executed.
## Scope
SPEC01A remains pending. No authoritative specification changes. Next SPEC01C validation and rejection semantics. All choices proposed, not approved.
