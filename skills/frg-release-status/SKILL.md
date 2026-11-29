---
name: frg-release-status
description: Reconstruct previous, current and next Forge release status and dependencies from git history, pull requests and issues, without confusing planned, merged, released, deployed and accepted work.
---

# Release and dependency baseline

PM owns `status/`. First establish the actual release conventions of the source repositories: long-lived branches (for Presentation Forge, `next` for reviewed work and `latest` for stable), tags, version fields in manifests, changelogs, milestones or labels where they are used, and who owns planning. Record the report's as-of time, the pinned commits and the access coverage. Read actual history, pull requests, issues and release evidence; today's issue state is not the historical state at a past release.

Previous release: link what was planned (issues, milestones, changelog entries) to what was merged, tagged, promoted from `next` to `latest`, installed and accepted. Record each of these states separately. Current cycle: work merged into `next` but not yet in `latest`, open pull requests, open issues in scope, blockers and scope changes. Next release: distinguish accepted commitments from backlog or forecasts, with source date and owner. Do not invent dates or infer acceptance from a closed issue.

Maintain `status/work-items.json` linking issue and pull-request IDs, repository, commit SHAs, branch or tag, DFD areas/components and separate delivery-state evidence. Preserve unknown values. Avoid double-counting a pull request and the issue it closes. Report counts only with explicit filters, denominator and snapshot time.

Maintain `status/dependencies.json`: provider/consumer, deliverable or interface (for example a Kiro Crew host API, a Python or Node package, a rendering tool), related work IDs, needed-by date, promised date if evidenced, owner, state, impact and last confirmation. Identify dependencies on other apps or upstream projects without silently expanding the Forge team's remit. Conflicting dates become an owned discrepancy. Ask the responsible human only when the uncertainty blocks a decision.

Deliver a concise previous/current/next release narrative, a timeline when dates are reliable, a scoped status breakdown and a dependency/blocker register. BA checks functional mapping, technical lead checks delivery evidence and the PM reconciles. Each proposed next action has benefit, evidence, dependency, owner and any required human decision. Planning documentation does not authorise issue edits or implementation.
