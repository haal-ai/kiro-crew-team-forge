"""Create a Forge shared workspace from the packaged template; never overwrites."""
from __future__ import annotations

import argparse
import json
import shutil
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workspace', type=Path, default=Path('~/workspace/forge'))
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    workspace = args.workspace.expanduser().resolve()
    if workspace.exists() and any(workspace.iterdir()):
        raise SystemExit(f'{workspace} already exists and is not empty')
    shutil.copytree(root / 'workspace-template', workspace, dirs_exist_ok=True)
    shutil.copyfile(root / 'schemas/evidence.schema.json', workspace / 'evidence/claim.schema.json')
    bootstrap_path = workspace / 'control/bootstrap.json'
    bootstrap = json.loads(bootstrap_path.read_text())
    bootstrap['workspace']['directory'] = str(workspace)
    bootstrap_path.write_text(json.dumps(bootstrap, indent=2) + '\n')
    print(json.dumps({'workspace': str(workspace), 'state': bootstrap['state']}))


if __name__ == '__main__':
    main()
