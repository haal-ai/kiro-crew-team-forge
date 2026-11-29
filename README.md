# Forge crew

Version 0.3.0 — proof of concept; package validation is separate from a live installation test.

A Kiro Crew team package (team code `frg`, display name Forge): seven mates and two helper templates that onboard a software
application from its sources, keep that knowledge current, and support evidence-backed
delivery with independent review. Its initial mission is the **Presentation Forge** app,
[`haal-ai/kiro-crew-presentation-forge`](https://github.com/haal-ai/kiro-crew-presentation-forge).

Each of the seven mates and two helpers has its own explicit Forge identity.
Parents collect normal child replies with session_read_message and verify the
actual output files. Work-ledger reporting is optional; missing reporting tools
do not stop an otherwise executable task. A captain renderer that replaces the
base prompt's opening identity is required to remove the inherited Conductor
name. This procedure requires neither a core patch nor Shared MCP Gateway;
automatic task-status wake-ups are separate and are not promised by it.

The Forge PM coordinates business, technical, delivery and independent review mates.
Experts dispatch bounded worker assignments and reconcile their evidence before reporting.
Initial assignment: onboarding, waiting for the owner's source page.

## Mates

- `frg-pm-project-manager`: PM and captain; coordinates the experts and proposes priorities to the owner.
- `frg-ba-business-expert`: requirements, business rules and specification-derived DFDs.
- `frg-tec-technical-lead`: implementation-derived flows, architecture and reconciliation.
- `frg-dev-delivery-engineer`: approved implementation and testing work.
- `frg-rev-code-reviewer`: independent code and test review.
- `frg-rev-spec-reviewer`: independent specification, documentation and traceability review.
- `frg-sec-security-reviewer`: independent security review.

Two leaf helper templates support bounded parallel research and implementation:
`frg-wrk-research-worker` and `frg-wrk-delivery-worker`.

PM -> persistent expert sessions -> leaf worker sessions. Experts inspect worker
evidence and reconcile disagreements; the PM checks their consolidated outputs.

## Initial mission

The owner gives the PM the source page. For the initial mission it is the Presentation
Forge repository URL (public, read-only for this team). It starts source/access discovery,
separate specification and implementation models, DFD reconciliation, previous/current/next
release status, external dependencies, historical PR practices, three presentation views,
readiness review and a maintenance plan. No onboarding or schedule starts during installation.

## Packaged onboarding methods

All seven mates and both helper templates load a role-specific skill guide. It routes
them to ten detailed methods: source/evidence discovery, functional domain modelling,
multi-level DFD modelling and reconciliation, architecture and delivery discovery,
passive security discovery, release/dependency status,
historical PR practices, useful documentation and presentations, human clarification,
and maintenance/readiness. The procedures define outputs and independent review
checks; they do not grant connector access or prove live execution.

For an existing Forge installation, use Team Hub's Repair action for Forge from this
local source, then reopen the mate chats so their updated resources are loaded.
Do not uninstall the team or erase its workspace. Package creation does not itself
update the installed mates; verify the installed manifest version and skill guide.

## Workspace

The shared workspace defaults to `~/workspace/forge`. Create it from the packaged
template (refuses to overwrite an existing workspace):

```bash
python3 scripts/init_workspace.py --workspace ~/workspace/forge
```

## Package checks

```bash
python3 -B scripts/validate_package.py --team-hub <installed Team Hub app folder> --workspace ~/workspace/forge
```

The checks use Team Hub's own loader: seven mates and two helpers, resource references,
declared delegation routes, dispatch transport declarations, captain construction and
the shared workspace records. See `docs/VALIDATION.md`. These are package checks, not a
live dispatch test.

## Installation limitation

The inspected Team Hub assigns new members to `default`; it does not consume a
workspace setting from team.yml. After loading the package, register/bind the Forge
workspace through owner controls before starting the PM. No existing settings or
Kiro Crew core code have been changed. Individual app access remains a live check.

The MCP servers inherit `KIROCREW_HOME` from the Kiro Crew instance that launches the
mates, so the same package works in a live installation and in an isolated `kirocrew pod`.
