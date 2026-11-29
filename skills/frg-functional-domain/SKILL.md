---
name: frg-functional-domain
description: Build Forge business terminology, functional area guides, scenarios, rules and acceptance mappings from specifications while preserving conflicts with implementation.
---

# Functional understanding for delivery

Business expert owns `knowledge/functional/` and `knowledge/glossary.md`. Begin with actors, business outcomes, domain boundary and responsibilities from source evidence. Group by recognisable business capability rather than repository layout. Record related external domains and their owners without inventing their internals.

Glossary entries represent concepts: stable concept ID, definition, usual terms/acronyms, context, concerned roles, aliases, source claims and disputed meanings. Same word with different meanings needs separate concepts; synonyms share a concept. Use concept IDs in functional models and the DFD dictionary to avoid terminology drift.

Each area guide states purpose, actors, triggers, preconditions, normal outcome, exceptions, data involved and dependencies. Derive scenarios and business rules independently from specifications before comparing with code. Give rules stable IDs, applicability, conditions, result, source paragraph/version and acceptance examples. Missing details are questions, not inferred requirements. Retain specified versus implemented distinctions and links to the DFD reconciliation register.

Maintain a traceability map from scenario/rule -> DFD processes/data -> implementing symbols/interfaces -> tests/acceptance evidence -> related issues where available. An existing test is evidence only for what its assertions cover. Record uncovered rules and implementation-only behaviour. Quantify coverage only against an explicitly scoped inventory.

Review with the specification reviewer for source fidelity and clarity; use the technical lead for implementation mappings. Nominate the appropriate business human for unresolved intent. Deliver a functional area index, concept glossary, rule/scenario catalogue and testable acceptance examples suitable for impact analysis. Do not rewrite approved requirements or initiate formal SDD gates unless separately requested.
