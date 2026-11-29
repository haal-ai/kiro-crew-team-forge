---
name: frg-pr-practices
description: Extract scoped, evidence-backed Forge engineering practices from historical PR reviews, fixes, regressions and tests, distinguishing accepted rules from candidate advice.
---

# Learn from delivery history

Code reviewer leads, with technical/delivery/security expertise as relevant. Write `knowledge/practices/`. Select a bounded, documented sample across repos and functional areas: successful changes, contested reviews, defect fixes, regressions, cross-repo changes and recent practice. State sampling limitations; comment volume is not importance and frequent authors are not automatically policy owners.

For each candidate read the PR discussion, relevant before/after code, fix commits and associated tests/issues. Retain repo/PR/comment permalinks and revisions. Identify the observed problem, change and result separately from inferred root cause. A fix-labelled commit alone does not prove the cause or outcome. Reverted, superseded and disputed suggestions stay labelled. Check against current code/config and existing guidance before suggesting reuse.

Each practice record has stable ID, situation, observed failure or improvement, evidence, inferred cause if any, recommended action, applicability/exclusions, verification example, owner, status and review date. Statuses: candidate, accepted, rejected or superseded. Include rationale when rejecting a misleading historical rule. Avoid copying private review conversations broadly.

Store reference evidence in shared versioned knowledge. Only accepted project requirements become project guidance through the authorised path; reusable procedures belong in skills; personal role experience belongs in private memory with pointers. Do not put the whole PR corpus into memory or promote a reviewer preference to a mandatory rule. Knowledge Library indexing is optional through verified approved tools and correct access scope; canonical records remain usable without it.

Independent review checks at least the underlying defect/change and a counterexample or limitation for each high-impact proposed practice. Deliver the scoped catalogue and candidate improvements to the PM; extraction does not authorise edits to product repos or automatic global lessons.
