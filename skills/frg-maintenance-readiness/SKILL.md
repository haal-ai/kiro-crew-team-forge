---
name: frg-maintenance-readiness
description: Keep Forge knowledge fresh and assess delivery readiness by tracing changes and requests through evidence, functional models, code, tests and release dependencies.
---

# Maintain the baseline and use it for delivery

PM owns the baseline manifest `control/baselines.json`: source versions/as-of times, accepted artifact paths and revisions, reviewers, coverage, owned unknowns and last successful update. Never mark all onboarding complete because documents exist. Business, technical, release and practice outputs each retain separate readiness/gap states.

For maintenance compare scoped source versions: commits/PRs, documentation page versions including deletion, issue history, releases and accepted clarification answers. Build impact sets through source -> claims -> DFD/architecture/rules/tests -> documents/status/decks. Mark affected evidence stale before refreshing. When exact mapping is missing, conservatively flag the broader affected area and record the mapping gap. Do not silently reuse claims when a source becomes inaccessible.

Give workers disjoint changed slices and preserve the previous accepted baseline. Experts reconcile changes; independent reviewers inspect material differences, balancing and evidence. Update dependent summaries after canonical records are accepted. Keep superseded IDs/history and last-good artifacts; a partial failed refresh stays visibly partial. Agree cadence and ownership with the owner; no monitor or schedule is armed by this skill.

Readiness exercise: select one representative business request and trace intent -> specification paragraph -> DFD process/data -> implementing repo symbols/interfaces -> external dependencies -> test assertions -> delivery/acceptance evidence. Check that another mate can follow the links. Record missing sources, unverified access, contradictions and human decisions. Declare readiness only for the demonstrated scope, with remaining gaps and owners.

For operational intake the PM records desired outcome, acceptance criteria, scope and constraints. Experts use the baseline to propose review, impact analysis, implementation or test augmentation as appropriate. Produce an evidence-backed plan with affected repos/processes, dependencies, tests, unknowns, estimate basis and required decisions. Prioritise concrete next work for the owner; discovery and planning do not authorise implementation, publishing or deployment. Re-check stale evidence before action and update the baseline after accepted delivery.
