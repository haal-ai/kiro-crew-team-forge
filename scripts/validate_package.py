"""Read-only package checks using Team Hub's actual loader; never installs agents."""
from __future__ import annotations

import argparse
import importlib
import json
import re
from pathlib import Path
import sys
import types


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--team-hub', type=Path, required=True)
    parser.add_argument('--workspace', type=Path, default=Path('~/workspace/forge'))
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    workspace = args.workspace.expanduser().resolve()
    package = types.ModuleType('forge_team_hub_validation')
    package.__path__ = [str(args.team_hub / 'backend')]
    sys.modules[package.__name__] = package
    service = importlib.import_module(package.__name__ + '.team_service')
    manifest = service.load_manifest(root)
    errors = service.validate_manifest(manifest)
    if errors:
        raise AssertionError(errors)
    skill_names = set(manifest.skills)
    packaged_skills = {p.parent.name for p in (root / 'skills').glob('*/SKILL.md')}
    assert skill_names == packaged_skills, (skill_names, packaged_skills)
    guide = root / 'skills/frg-skill-guide/SKILL.md'
    for relative in re.findall(r'`(\.\./[^`]+/SKILL\.md)`', guide.read_text()):
        assert (guide.parent / relative).is_file(), relative
    for skill in packaged_skills:
        content = (root / 'skills' / skill / 'SKILL.md').read_text()
        assert content.startswith('---\n'), skill
        assert f'name: {skill}\n' in content, skill
        assert re.search(r'^description: .+', content, re.MULTILINE), skill
    assert len(manifest.members) == 7
    assert len(manifest.helpers) == 2
    assert sum(a.get('role') == 'captain' for a in manifest.members) == 1
    all_names = set(manifest.member_names)
    helper_names = {a['name'] for a in manifest.helpers}
    lead_names = {a['name'] for a in manifest.members if a.get('role') != 'captain'}
    captain_spec = None
    for agent in manifest.all_agents:
        spec = json.loads((root / agent['file']).read_text())
        assert spec['name'] == agent['name']
        prompt = (root / 'prompts' / (agent['name'] + '.md')).read_text()
        assert f"You are `{agent['name']}`" in prompt
        assert 'You are `kirocrew-conductor`' not in prompt
        assert 'its initial state is awaiting_source_page' not in prompt
        assert 'work_brief' in prompt or agent.get('role') == 'captain'
        assert 'work_report' in prompt
        assert '## Reply handoff' in prompt
        assert 'session_read_message' in prompt
        assert 'stop the affected task' not in prompt
        assert 'absence must not prevent this handoff' in prompt
        refs = [spec['prompt'], *spec['resources']]
        assert 'file://__TEAM_ROOT__/skills/frg-skill-guide/SKILL.md' in refs
        for ref in refs:
            assert ref.startswith('file://__TEAM_ROOT__/'), ref
            assert (root / ref.removeprefix('file://__TEAM_ROOT__/')).is_file(), ref
        if agent.get('role') == 'captain':
            captain_spec = spec
            assert set(agent['delegates_to']) == lead_names
            assert spec['tools'] == []
            continue
        if agent in manifest.members:
            assert set(agent['delegates_to']) == helper_names
        else:
            assert not agent.get('delegates_to')
            assert '@kirocrew-dashboard/session_create' not in spec['allowedTools']
        for server, verb in [('kirocrew-core', 'mcp-core'),
                             ('kirocrew-dashboard', 'mcp-dashboard'),
                             ('kirocrew-work', 'mcp-work')]:
            assert '@' + server in spec['tools']
            entry = spec['mcpServers'][server]
            assert entry['command'] == '__KIROCREW_BIN__'
            assert entry['args'] == [verb]
            assert entry.get('type', 'stdio') in ('stdio', 'registry')
            assert 'KIROCREW_HOME' not in entry.get('env', {}), 'KIROCREW_HOME must be inherited'
        assert not spec['includeMcpJson']
        assert 'execute_bash' not in spec['allowedTools']
        assert '@kirocrew-dashboard' not in spec['allowedTools']
    # Exercise Team Hub's captain construction with a harmless base fixture.
    base = {'name': 'kirocrew-conductor', 'tools': ['fs_read', '@kirocrew-work'],
            'mcpServers': {'kirocrew-work': {'command': 'fixture'}},
            'allowedTools': ['fs_read'], 'hooks': {}, 'permissions': {},
            'includeMcpJson': False,
            'prompt': '# Kiro Crew Conductor\n\nYou are `kirocrew-conductor`. BASE CHARTER',
            'resources': []}
    addendum = (root / 'prompts/frg-pm-project-manager.md').read_text()
    built = service.build_captain_spec(base, name='frg-pm-project-manager',
        description=captain_spec['description'], addendum=addendum,
        extra_resources=captain_spec['resources'])
    for key in ['tools', 'mcpServers', 'allowedTools', 'hooks', 'permissions', 'includeMcpJson']:
        assert built[key] == base[key], key
    assert 'BASE CHARTER' in built['prompt'] and addendum.strip() in built['prompt']
    assert built['prompt'].startswith('# frg-pm-project-manager\n')
    assert 'You are `kirocrew-conductor`' not in built['prompt']
    bootstrap = json.loads((workspace / 'control/bootstrap.json').read_text())
    assert isinstance(bootstrap['state'], str) and bootstrap['state']
    assert 'source_page' in bootstrap
    assert bootstrap['workspace']['directory'] == str(workspace)
    assert not bootstrap['external_posting_authorised']
    for name in [a['name'] for a in manifest.members]:
        assert (workspace / 'knowledge/roles' / (name + '.md')).is_file()
    schema = json.loads((root / 'schemas/evidence.schema.json').read_text())
    assert schema == json.loads((workspace / 'evidence/claim.schema.json').read_text())
    assert {'id','statement','status','owner','sources'} <= set(schema['required'])
    for path in root.rglob('*.json'):
        json.loads(path.read_text())
    print(json.dumps({'manifest': 'PASS', 'members': 7, 'helpers': 2,
        'resource_paths': 'PASS', 'packaged_skills': len(packaged_skills),
        'skill_routing': 'PASS', 'delegation_routes': 'PASS',
        'mounted_dispatch_transports': 'PASS', 'captain_construction': 'PASS',
        'role_identity_and_reporting': 'PASS',
        'workspace_records': 'PASS', 'bootstrap': bootstrap['state'],
        'live_installation': 'NOT TESTED', 'workspace_registry_binding': 'PENDING',
        'app_access': 'NOT TESTED'}, indent=2))


if __name__ == '__main__':
    main()
