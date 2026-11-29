# Team Hub installation and readiness

Version 0.3.0 proof of concept. Package checks do not prove live Forge source access.

## Load

In Team Hub add the local source <team package folder>, validate it, inspect the seven mates and two helper templates, then install Forge. The PM is frg-pm-project-manager. The manifest is team.yml; prompts, rules and skills are packaged with it. Team Hub builds the PM from the installed kirocrew-conductor and substitutes the gateway launcher for experts/helpers. No Kiro Crew core change or manual write to protected agent directories is required.

## Required workspace binding

The inspected Team Hub currently registers new members with workspace=default and memory_store=default; team.yml does not support overriding that. Create the physical Forge workspace with `python3 scripts/init_workspace.py --workspace ~/workspace/forge`. Neither this file nor a prompt changes the live binding.

After installation, use the owner dashboard to register a workspace named forge at ~/workspace/forge and assign all seven Forge mates to it. Keep the default workspace unchanged. Use the member settings to choose/verify private member memory through supported controls; do not assume Team Hub's private-memory checkbox provisions it in this version. If binding cannot be done in the current UI, stop and report the missing integration. Do not directly edit protected config or invent a team.yml workspace key.

The equivalent supported owner-terminal member operation is kirocrew agent update <exact-member-name> --workspace forge, after forge has been registered. No credential minting is needed.

## Live acceptance (after install)

- All seven members resolve to their own named template and forge workspace; the two helpers resolve as templates.
- The PM receives a harmless setup-check message, dispatches a business or technical expert in a persistent session, and that expert dispatches two disjoint research-worker probes under ~/workspace/forge/outputs/smoke/. No business sources or external sends are needed.
- Each worker returns a normal reply with status, output paths and checks. The expert retrieves those replies with session_read_message, reads both actual files, reconciles them and replies to the PM; the PM verifies the final evidence. Verify optional ledger bindings only when used, and no writes in the default workspace.
- Check each delegating mate's session-control tools and each worker's actual task tools. Work-ledger reporting is optional; verify that missing work_brief/work_report does not stop the reply handoff. Native policy/approval gates still apply; no blanket tool auto-approval is shipped. This procedure requires no core patch or Shared MCP Gateway setting.
- Audit access to the enabled app skills and approved app operations per mate. GitHub read access to the source repository and any other app access is pending until a real source or safe operation succeeds. Do not claim live capability from template inspection alone.
- Keep bootstrap awaiting_source_page after the smoke test. The owner gives the PM the source page (initial mission: https://github.com/haal-ai/kiro-crew-presentation-forge); do not launch onboarding automatically.

The source package does not modify Team Hub, Kiro Crew, security settings, tokens, schedules, or existing members.
