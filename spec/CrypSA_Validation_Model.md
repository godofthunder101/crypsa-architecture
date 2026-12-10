# CrypSA Validation Model v0.1

Normative within its scope; see [approved amendments](CrypSA_Contract_Amendments_v0.1.md).

## Core principle
Validation evaluates eligibility and resolves consequences; atomic acceptance establishes canonical history. Observer simulation is not trusted merely because it is local.

## Inputs and determinism
Equivalent candidate, consistent canonical context, versioned rules, verified authority and explicit trusted evidence MUST yield equivalent decision and resolved consequences. Acceptance metadata is separate. No implicit wall clock, mutable external dependency or unverified observer-local fact may determine validity. Different canonical ordering may legitimately change outcomes.

## Pipeline
1. Bounded safe intake and authentication.
2. Envelope validation and principal/content binding; resolve existing submission outcome before domain reprocessing.
3. Obtain consistent canonical context.
4. Validate identity roles (existing, new, historical, definition), authorization, explicit preconditions and mandatory invariants/rules.
5. Resolve consequences and check postconditions.
6. Atomically commit acceptance or safely bound terminal rejection under the consistency contract; operational and intake failures are not terminal rejections.
7. Deliver outcome; distribute accepted records after commit.

These are logical stages, not required physical modules. Recheck submission binding and canonical dependencies inside the acceptance boundary. Validation MUST NOT mutate canonical history before commit. Mandatory checks cannot be disabled by omitted observer assumptions. Architectural invariants also require storage, replay and ownership enforcement.

## Outcomes
Accepted is terminal only after commit. Rejected is terminal for safely identifiable, authenticated and semantically bindable submissions that fail requirements. Pending/unknown is nonterminal. Malformed unidentifiable intake, authentication failures and operational failures are separate; timeout is not rejection. Missing required rules or corrupt context fail closed operationally. Uncertain commits MUST be resolved before reprocessing.

Definitive rejection MUST carry a machine-readable code; a human explanation MAY be provided and MUST respect disclosure restrictions.

| Code | Meaning |
|---|---|
| invalid_schema | Invalid semantic request structure |
| invalid_identity | Invalid identity reference |
| unauthorized | Authority insufficient |
| unsupported_event_type | Unsupported candidate action |
| precondition_failed | Explicit assumption failed |
| invariant_violation | Required invariant would fail |
| rule_violation | Applicable domain rule failed |
| conflict_lost | Defined evidence establishes lost conflict |
| event_id_reuse | Changed-content submission identity reuse |

conflict_lost MUST NOT assume prior validity without evidence. Reuse denial MUST NOT replace original outcome. Exact precedence and encoding deferred SPEC02.

## Simulation and monitoring
Trusted simulation evidence is required when a domain rule depends on it. Optional monitoring cannot waive mandatory invariants or silently change acceptance. Local-only experience does not require canonical validation. Reduced validator workload is a hypothesis, not a measured guarantee.

See [Event Model](CrypSA_Event_Model.md) and [Consistency Model](CrypSA_Consistency_Model.md).

## Explanatory checks and examples (non-normative)

Schema checks establish required fields, types and supported structure. Identity checks distinguish an existing mutable target, a proposed new identity, a historical reference and a definition reference. Authentication establishes the principal; authorization determines whether that principal may perform the requested action. A valid actor identifier alone does not establish permission.

Explicit preconditions express submission assumptions. Mandatory rules independently check constraints such as exclusive occupancy, resource sufficiency, permitted transitions and applicable costs. For example, a transfer can require a sufficient source balance and a valid destination even when the candidate lists no preconditions. Resolved postconditions protect the complete resulting change, not just each effect in isolation.

Simulation checks may verify relevant facts when required by the domain. Monitoring may detect patterns or support moderation, but cannot substitute for mandatory acceptance checks. Local UI and simulation are outside canonical validation unless their facts become relevant to a canonical decision.

## Illustrative failure handling (non-normative)

| Situation | Expected handling under the contract |
| --- | --- |
| Same bound submission retried after lost response | Resolve original terminal outcome |
| Delayed proposal against changed ownership | Evaluate consistent current context and applicable assumptions |
| Competing exclusive claims | Accept only eligible consequences in canonical order |
| Compatible changes in the same scope | May both succeed |
| Required historical rule missing | Fail closed as operational failure |
| Commit outcome uncertain | Resolve uncertainty before reprocessing |
| Unverified actor claim | Authenticate and authorize independently |

Different arrival orders can produce different valid outcomes. Determinism concerns equivalent verified inputs and context, not identical outcomes across different histories. A rejection code describes the applicable failure; exact precedence is deferred to SPEC02.

The potential workload benefit of validating discrete consequences rather than simulating every local interaction remains experimental. Correctness and security also depend on storage, replay, transport and authority controls. See [Runtime Model](../architecture/CrypSA_Runtime_Model.md) and [Observer Simulation and Security](../architecture/CrypSA_Observer_Simulation_And_Security.md).
