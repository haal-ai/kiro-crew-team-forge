# Forge package validation

Run with Python 3 against the installed Team Hub app and an initialised workspace:

```bash
python3 scripts/init_workspace.py --workspace /tmp/forge-ws
python3 -B scripts/validate_package.py --team-hub <Team Hub app folder> --workspace /tmp/forge-ws
```

The validator checks:

- Manifest: seven mates, two helper templates, one captain, accepted by Team Hub's loader.
- All packaged prompt, rule and skill references exist; manifest skill names match the packaged directories; each skill has a name and description.
- Every mate/helper binds the skill guide; its relative method paths resolve.
- PM routes to the six expert mates; each expert routes to the two helpers.
- Every expert/helper declares core, dashboard and work MCP transports through the gateway launcher, with no hard-coded `KIROCREW_HOME`.
- Helper session creation is not auto-approved; helpers are instructed to remain leaves.
- Team Hub captain construction preserves the base tools, grants, hooks and permissions and replaces the stock opening identity.
- Each role prompt names its own Forge identity, describes the reply handoff and reads the current bootstrap state.
- Workspace records: bootstrap state, workspace directory, no external posting authorised, one role brief per mate, and an evidence schema identical to the packaged one.

Not tested by the validator: live installation, registry workspace binding, actual
PM/expert/worker dispatch, current provider compatibility, private-memory provisioning
or app access. Follow INSTALL.md to check those after installation. Validation does not
change the live agent registry, team record, workspace configuration or credentials.
