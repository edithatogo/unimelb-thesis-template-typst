#!/usr/bin/env python3
"""Check direct runtime pins against a dated official-registry inventory, offline."""
from __future__ import annotations

import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
if __package__ in (None, ''):
    sys.path.insert(0, str(ROOT))
from scripts.package_template import PackageError, RUNTIME_PATHS, source_bytes

IMPORT = re.compile(r'#import\s+"@preview/([a-z0-9-]+):([^"\s]+)"')
VERSION = re.compile(r'\d+\.\d+\.\d+')


def check(root: Path = ROOT) -> tuple[str, int]:
    inventory = json.loads(source_bytes(root, 'tooling/typst-packages.json'))
    if not isinstance(inventory, dict) or inventory.get('schema_version') != 1:
        raise ValueError('Unsupported package observation inventory')
    expected = {}
    for row in inventory['packages']:
        name, version = row['name'], row['version']
        if name in expected or not VERSION.fullmatch(version):
            raise ValueError('Duplicate or unpinned package observation: ' + name)
        if row['registry_source'] != f'https://api.github.com/repos/typst/packages/contents/packages/preview/{name}?ref=main':
            raise ValueError('Package observation needs the official registry source: ' + name)
        expected[name] = version
    observed = {}
    for relative in RUNTIME_PATHS:
        for name, version in IMPORT.findall(source_bytes(root, relative).decode('utf-8')):
            if name in observed and observed[name] != version:
                raise ValueError('Conflicting direct package versions: ' + name)
            observed[name] = version
    if not observed or observed != expected:
        raise ValueError('Direct runtime imports differ from tooling/typst-packages.json; research and qualify the changed pins')
    return inventory['observed_on'], len(observed)


def main() -> int:
    try:
        date, count = check()
    except (KeyError, TypeError, ValueError, OSError, PackageError) as error:
        print('Package inventory failed: ' + str(error), file=sys.stderr)
        return 1
    print(f'{count} direct runtime imports match official registry observations from {date}.')
    print('This offline check does not query current releases, prove package usage, or replace native validation.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
