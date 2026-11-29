---
name: frg-security-discovery
description: Produce a scoped passive Forge security baseline from DFDs, code and documented controls, with evidence, uncertainty and reviewable delivery implications.
---

# Security understanding during onboarding

Security reviewer owns restricted records under `knowledge/security/` with access appropriate to their contents. Use source evidence and the Forge DFD/architecture methods. Inventory sensitive data categories, assets, external identities, trust boundaries, inbound/outbound interfaces, roles and authorisation checks. Record intended controls separately from implementation and deployed configuration evidence. Do not collect or reproduce secrets.

For each important boundary describe a concrete misuse scenario, affected asset/flow IDs, entry conditions, relevant controls, code/config/test evidence and residual uncertainty. Inspect input validation, authorisation, tenant/data separation where applicable, event/API trust, logging/redaction, dependency exposure and retention using the actual architecture. Do not assert a vulnerability from a keyword match or a dependency version alone; establish applicability and relevant reachability or mark it unverified.

Use an installed security-review skill/tool only after confirming its availability, scope and permissions. Onboarding is passive source analysis: no exploitation, production traffic, dependency upgrades or changes to access policy are authorised. A tool's empty/unparsed output or an inaccessible repo cannot support a clean assessment.

Findings carry stable ID, evidence, scope, scenario, impact, likelihood basis without invented scores, mitigation proposal, verification method, owner and status. Separate confirmed findings, hypotheses and missing evidence. Technical/code reviewers verify implementation claims without removing the security reviewer's independence. PM receives a concise restricted-summary pointer and any delivery decision needed; never claim compliance or full security clearance from this baseline.
