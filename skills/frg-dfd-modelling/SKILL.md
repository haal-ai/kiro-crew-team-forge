---
name: frg-dfd-modelling
description: Build and reconcile multi-level Forge data flow diagrams independently from specifications and code, with balanced decomposition, data dictionaries and element-level evidence.
---

# Multi-level DFD reconstruction

Produce two independent views: `models/dfd/specified/` owned by the business expert and `models/dfd/implemented/` owned by the technical lead. Use the evidence-discovery procedure first. Record scope, exclusions, source baselines and notation conventions. Do not start the second view by copying the first: compare only after each has an evidence-backed baseline. A partial view is valid when labelled with its coverage gaps.

## Model the hierarchy

- Use an explicit convention: context = level 0 with process `0` representing Forge; level 1 = processes `1`, `2`, ...; children of `2` = `2.1`, `2.2`, ... . Keep stable IDs when labels change; retire rather than reuse an ID.
- Context shows external actors/systems and named information crossing Forge's boundary. Internals belong in decompositions. Other train domains remain external unless scope is explicitly expanded.
- Processes use verb-object names; entities, stores and flows use meaningful noun phrases. Name the data being moved, not an activity such as “call API”. Each directed flow has a source, destination and data definition. Model request and response separately.
- Decompose a process when it hides distinct transformations, business rules or interfaces needed for impact analysis or delivery. Stop at an understandable responsibility with a brief process specification, evidence, rules and tests or test gaps. Do not turn every class or helper function into a process.
- Balance each child diagram against its parent: the child's boundary input/output data must equal the parent's, including named splits/joins defined in the data dictionary. New discoveries require a traceable parent correction or an explicit unresolved imbalance. Record the parent flow to child flow mapping.
- Processes transform data. Flag unexplained outputs, inputs with no meaningful result, or outputs unsupported by the available inputs. Route entity-to-store, store-to-store and entity-to-entity transfers through a process within the model boundary; external-only exchanges are outside scope. DFD arrows express data movement, not timing or control sequence. Put ordering/concurrency in a separate scenario or sequence view.

## Extract from each source

For specifications, read business scenarios, interfaces, input/output definitions, rules and exceptions. Give each element document claim references down to section/paragraph. Distinguish required behaviour from examples, proposals and historical text.

For code, follow representative entry points through transformation, validation, persistence, events, outbound interfaces and error paths. Read configuration, schemas, migrations and relevant tests across repos. Record symbol/commit evidence for each element. Static call edges, dead code and feature-flagged paths are not proven runtime flows. Mark reflection, generated code, missing services and deployment/config uncertainty. Describe logical responsibility first; retain component and physical-store mappings separately.

## Deliver editable documentation

Each view has an `index.md` linking the hierarchy and a machine-readable `model.json` with `elements`, `flows`, `diagrams` and `dictionary` arrays. Elements carry `id`, `kind` (process/entity/store), label, parent process when applicable, claim IDs and status. Flows carry ID, source/destination IDs, data dictionary ID and claim IDs. Diagrams carry ID, parent process, displayed element/flow IDs and parent-to-child boundary mappings. Dictionary entries define the payload meaning, fields or source schema reference, composition, constraints and sensitivity without copying sensitive data.

For each diagram provide a readable `.md` page with editable Mermaid source, legend, scope, linked child/parent diagrams and cited evidence. Use shapes consistently and identify Mermaid as the rendering notation; a flowchart alone does not establish DFD correctness. Include process briefs: purpose, inputs/outputs, transformation/rules, exceptions, dependencies and tests. Inspect rendering when a renderer is available; otherwise record visual verification pending rather than claiming it passed.

## Reconcile and review

Create `models/dfd/reconciliation.md` mapping specified IDs to implemented IDs, including one-to-many and unmapped relationships. Classify supported alignment, undocumented implementation, specified-but-not-found within searched scope, conflicting behaviour, intentional accepted difference, and unknown. Cite both source baselines and assess delivery impact. Never mark not-found as definitively unimplemented without adequate coverage; never invent a common truth by merging disagreements.

The spec reviewer independently checks syntax/semantics, every parent-child balance, dictionary consistency, orphan elements, sample evidence links and disputed mappings. The code reviewer checks implementation evidence and important failure paths; security reviews data sensitivity and boundary crossings. Acceptance records coverage and owned gaps, not an assertion of exhaustive correctness. Maintenance follows source-to-claim-to-element links.

Method references: [UCT context convention](https://www.cs.uct.ac.za/mit_notes/software/htmls/ch06s06.html), [decomposition](https://www.cs.uct.ac.za/mit_notes/software/htmls/ch06s08.html), [balancing](https://www.cs.uct.ac.za/mit_notes/software/htmls/ch06s10.html). These define modelling technique, not Forge facts.
