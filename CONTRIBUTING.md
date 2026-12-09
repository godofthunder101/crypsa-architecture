# Contributing to CrypSA

Thank you for your interest in contributing to CrypSA.

This repository defines a **software architecture**, not just a codebase.  
Clarity, consistency, and correctness are critical.

Before contributing, please read this document carefully.

---

## 🧭 Core Principle

CrypSA is **architecture-first**.

This means:

* the **spec defines runtime behavior**
* the **architecture defines system structure and conceptual models**
* implementation follows these definitions

> Contributions must preserve clarity and consistency of the model.

---

## 🔒 Authority Rules (Critical)

The repository is structured by document authority:

| Layer             | Purpose                                   | Authority         |
| ----------------- | ----------------------------------------- | ----------------- |
| `spec/`           | Authoritative runtime behavior            | **Highest**       |
| `architecture/`   | System structure and responsibilities     | High              |
| `implementation/` | How to build                              | Support           |
| `diagrams/`       | Visualization                             | Non-authoritative |
| `exploratory/`    | Ideas                                     | Non-authoritative |

### Rules

* **Do not redefine runtime behavior outside `spec/`**
* **Do not contradict spec from any other document**
* Architecture documents must **explain**, not redefine behavior
* Diagrams must **align with spec and architecture**

If there is any conflict:

> The `spec/` directory is the source of truth.

---

## 🧠 Terminology Rules (Strict)

CrypSA depends on precise language.

All contributors must follow the terminology defined in:

👉 `CrypSA_Terminology_Primer.md`

---

### Key requirements

* Do not redefine existing terms
* Do not introduce synonyms for core concepts
* Use terms exactly as defined

---

### Critical distinctions

#### Validator vs Server

* **Validator** → authority role (used in architecture and spec)
* **Server** → deployment term only

✔ Correct:

```
validator validates events
```

❌ Incorrect:

```
server validates events
```

---

#### Observer vs Client

* **Observer** → correct architectural term
* **Client** → only for networking discussions

---

#### Canonical Terms

Always use:

* canonical event history
* canonical event
* canonical_sequence
* derived canonical state

Avoid vague terms like:

* “state”
* “events”
* “history”

unless clearly scoped

---

### Core Authority Concept

> The validator exercises acceptance authority through atomic commit.

---

## Contract and terminology rules

Follow the [candidate amendments](spec/CrypSA_Contract_Amendments_v0.1.md) and detailed specification. Preserve meaning rather than requiring verbatim legacy phrases. Validation determines eligibility; atomic acceptance commits resolved consequences, sequence and terminal outcome. Canonical history records evolution within immutable genesis and historical semantics. Derived canonical state is reconstructable and not independently authoritative. Other state categories need not be replay-derived. Lenses are not access control.

The structural documentation gate detects selected terminology regressions and simple broken links; semantic review remains mandatory. Research and teaching examples do not override the specification.

---

## 🧱 Architectural Boundaries

CrypSA enforces strict separation:

| Responsibility | Layer                                |
| -------------- | ------------------------------------ |
| Truth          | Validation + canonical event history |
| Translation    | Adapters                             |
| Interpretation | Lenses                               |
| Experience     | UI and local simulation              |

### Rules

* Adapters **change structure without interpreting meaning**
* Lenses **define meaning, not structure**
* UI **does not define truth**
* Observers **never define canonical truth**

Do not blur these boundaries in contributions.

---

## 📝 Writing Guidelines

### General

* Be clear and precise
* Prefer simple, direct language
* Avoid unnecessary abstraction
* Do not add “fluff” explanations

---

### When adding new concepts

1. Add the definition to:
   → `CrypSA_Terminology_Primer.md`

2. Reference it elsewhere:

```
See: Terminology Primer → [Term]
```

---

### Avoid duplication

* Define concepts once
* Reference instead of repeating
* Do not restate definitions differently in multiple places

---

## 📚 Documentation Structure

When contributing documentation:

### Use the correct location

| Type of content         | Location          |
| ----------------------- | ----------------- |
| Runtime rules           | `spec/`           |
| System structure        | `architecture/`   |
| Implementation guidance | `implementation/` |
| Visual explanation      | `diagrams/`       |
| Experimental ideas      | `exploratory/`    |

---

### Do not mix responsibilities

Examples:

❌ Spec logic inside architecture docs  
❌ Implementation details inside spec  
❌ New concepts defined inside diagrams  

---

## 🔄 Making Changes

### Small changes

* typo fixes
* wording clarity
* link fixes

→ can be submitted directly

---

### Larger changes

If your change affects:

* architecture structure
* terminology
* runtime behavior
* spec definitions

You should:

1. Open an issue first
2. Explain:

   * what is changing
   * why it is needed
   * how it affects the model

---

## 🔍 Documentation Linting

Before submitting any change, contributors should run:

→ `docs/DOCS_LINT_CHECKLIST.md`

This ensures:

* selected terminology and link checks
* manual semantic review of architectural boundaries

The repository also enforces a strict docs gate in CI.

Pull requests that introduce banned terminology drift or non-canonical phrasing in changed documentation may fail automatically.

Investigate each gate finding in context; passing the gate does not establish semantic correctness. Run `python3 scripts/test_docs_gate.py` and `bash scripts/docs_gate.sh origin/main` from the repository root.

---

## 🧪 Adding Examples or Diagrams

When adding diagrams:

* mark them as **non-authoritative**
* ensure they match current terminology
* ensure they align with spec behavior

---

## 🚫 What Not to Do

Do not:

* introduce conflicting terminology
* redefine core concepts
* blur architecture boundaries
* treat CrypSA as a game engine or networking library
* add behavior that is not defined in the spec

---

## 🧭 Contribution Mindset

Good contributions:

* improve clarity
* reinforce consistency
* strengthen boundaries
* make the system easier to understand

Bad contributions:

* add complexity without clarity
* introduce ambiguity
* weaken terminology discipline
* mix responsibilities across layers

---

## 🙌 Final Note

CrypSA is designed to be:

* deterministic
* understandable
* structurally clean

Every contribution should move the project further in that direction.

---

## One Sentence Summary

Contribute by improving clarity and consistency while respecting CrypSA’s strict terminology, architectural boundaries, and spec authority.
