---
name: frg-evidence-discovery
description: Inventory Forge sources, verify access, and build versioned claims with precise document and code traceability before modelling or reporting.
---

# Evidence and source discovery

Start from the owner's source page. Work only within the agreed Forge boundary, including explicitly identified external dependencies. Use installed app skills and approved connectors; test one representative read per source and relevant role. Record inaccessible, partial and paginated results separately from empty results. Never infer that another mate inherits your app access.

Maintain `evidence/sources.json`: stable source ID, type, actual URI/repo, domain/owner, scope, version/commit, retrieval time, access result, coverage and next refresh trigger. Pin repo branches to commits; preserve documentation page ID/version and heading/paragraph anchor or short identifying excerpt; issue tracker and key plus update time/history; PR repository/number/comment permalink plus revision. Store no credentials, access tokens or unnecessary personal data. Summarise restricted content only within the permitted audience.

Publish claims using `evidence/claim.schema.json` under `evidence/claims/`. Sources identify repo/commit/path/qualified symbol and relevant lines for code, and page/version/section/paragraph for documents. Link claims to model elements, requirements, tickets, tests and other claims by stable IDs. A link to a whole repo or space alone is insufficient evidence for a detailed claim. Preserve evidence type: specified, statically implemented, tested, deployed or owner clarification. Code presence does not prove execution.

Build a coverage inventory before declaring discovery complete: expected source slices, read slices, excluded slices and inaccessible slices with reasons. Search results and local code indexes are discovery aids; read the supporting source before accepting a claim. Label inference, unknown, conflicting and stale records explicitly. Do not manufacture percentage confidence.

Workers write disjoint `outputs/discovery/<assignment-id>/` evidence bundles: scope, source versions, claims, exclusions and unresolved questions. The expert checks locators against actual source, deduplicates and publishes canonical records. Preserve contradictory evidence rather than overwriting it. Exit with a reviewed source/access matrix and traceable claims for the agreed scope; blockers have owners and concrete next actions.
