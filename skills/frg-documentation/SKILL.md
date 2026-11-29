---
name: frg-documentation
description: Turn accepted Forge evidence into navigable functional, technical and project-status documentation and three presentation lenses useful for operational delivery.
---

# Useful delivery documentation

Write for a concrete reader task: understand an area, assess a change, implement/test it, diagnose a failure or judge delivery readiness. Start `knowledge/index.md` as the map of accepted records; link rather than copy the same facts between documents. Split genuinely separate concerns into focused pages. Keep editable Markdown and diagram sources as canonical local outputs; publishing to a wiki or documentation site is a separate authorised operation.

Each document declares purpose/audience, scope, owner, source baseline/as-of date, review state and open gaps. Lead with what the reader needs, then one clear visual where helpful, responsibilities/behaviour, relevant evidence and practical next links. Use the business glossary consistently; distinguish specified, implemented and observed behaviour visibly. Never hide uncertainty in footnotes or turn an inference into a factual diagram label.

Functional area pages link context and decomposed DFDs, business scenarios/rules, data dictionary, exceptions, external dependencies, acceptance criteria and code/test mappings. Technical pages link architecture/interfaces, repo navigation, safe setup, development/delivery process and diagnostic evidence. Project pages link previous/current/next release status, dependencies, decisions and proposed next work. Keep security-sensitive implementation details in appropriately restricted records.

Generate three presentations only after the supporting records are reviewed: project/release status; functional areas/DFDs; technical architecture/development/delivery. Use an installed presentation tool if accessible (for example the Presentation Forge app itself); do not assume its tools are available to every mate. Otherwise provide a clearly labelled editable slide outline and record the rendering gap. Diagrams, short explanations and source links serve the story; decks are summaries, never the sole knowledge store. Include scope, freshness and unresolved material issues. Render and inspect generated visual documents when tooling is available; record any unverified format.

Spec reviewer checks navigation, terminology, factual consistency, diagram readability, evidence and audience usefulness. Perform a retrieval exercise: from the index, locate the affected process, rule, code, tests and delivery status for one representative request. Record actual gaps and fix broken links. Deliver a reviewed document set, three presentation artifacts or explicitly pending outputs, and an index of owned questions. File existence is not acceptance.
