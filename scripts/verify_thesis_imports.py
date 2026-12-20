#!/usr/bin/env python3
"""Check preserved donor bytes and explicit later adaptations without Git writes."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path, PurePosixPath
import sys

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = 'provenance/thesis-consolidation/source-manifest.json'
RELEASES = 'provenance/thesis-consolidation/releases.json'
RELEASE_DIRECTORY = 'provenance/thesis-consolidation/releases'


def confined(root: Path, relative: str) -> Path:
    parts = PurePosixPath(relative)
    if parts.is_absolute() or any(p in ('', '.', '..') for p in relative.split('/')):
        raise ValueError('Unsafe import path')
    path = root / relative
    if any(p.is_symlink() for p in (path, *path.parents) if p != root and p.is_relative_to(root)):
        raise ValueError('Linked import path')
    if not path.is_file() or not path.resolve().is_relative_to(root.resolve()):
        raise ValueError('Missing or escaping import path: ' + relative)
    return path


def verify(root: Path = ROOT) -> dict:
    root = root.resolve()
    data = json.loads(confined(root, MANIFEST).read_text())
    if data.get('schema_version') != 1:
        raise ValueError('Unsupported import manifest')
    result = {}
    for donor in data['donors']:
        destination = donor['destination']
        if destination != 'engines/' + donor['engine'] or donor['engine'] not in ('latex', 'quarto'):
            raise ValueError('Unexpected thesis engine destination')
        if donor['engine'] in result:
            raise ValueError('Duplicate thesis engine')
        adaptations = donor.get('adaptations', {})
        if 'LICENSE' in adaptations:
            raise ValueError('The original donor license must remain unchanged')
        paths = [row['path'] for row in donor['files']]
        if len(paths) != len(set(paths)) or 'LICENSE' not in paths or set(adaptations) - set(paths):
            raise ValueError('Incomplete or duplicate imported inventory')
        for row in donor['files']:
            path = confined(root, destination + '/' + row['path'])
            expected = row['sha256']
            if row['path'] in adaptations:
                change = adaptations[row['path']]
                if not change.get('reason', '').strip():
                    raise ValueError('An adaptation needs its reason')
                expected = change['sha256']
            content = path.read_bytes()
            if hashlib.sha256(content).hexdigest() != expected:
                raise ValueError('Unexpected imported byte drift: ' + str(path.relative_to(root)))
            if row['path'] not in adaptations:
                blob = hashlib.sha1(b'blob ' + str(len(content)).encode() + b'\0' + content).hexdigest()
                if blob != row['git_blob']:
                    raise ValueError('Imported Git blob identity differs')
            mode = '100755' if path.stat().st_mode & 0o111 else '100644'
            if row['mode'] != mode:
                raise ValueError('Imported executable mode differs')
        result[donor['engine']] = {'source_head': donor['source_head'], 'files': len(paths),
                                   'documented_adaptations': len(adaptations)}
    if set(result) != {'latex', 'quarto'}:
        raise ValueError('Both donor engines must be retained')
    return result


def verify_release_assets(root: Path = ROOT) -> dict:
    """Check recorded historical asset bytes, not PDF validity or inventory completeness."""
    root = root.resolve()
    data = json.loads(confined(root, RELEASES).read_text())
    if data.get('schema_version') != 1:
        raise ValueError('Unsupported release manifest')
    result = {}
    seen = set()
    for engine in ('latex', 'quarto'):
        releases = data[engine]
        if not isinstance(releases, list):
            raise ValueError('Release inventory must be a list')
        assets = []
        for release in releases:
            tag = release['tag']
            if not isinstance(tag, str) or tag in ('', '.', '..') or '/' in tag or '\\' in tag:
                raise ValueError('Unsafe release tag')
            if not isinstance(release['assets'], list):
                raise ValueError('Release assets must be a list')
            for asset in release['assets']:
                name = asset['name']
                if not isinstance(name, str) or name in ('', '.', '..') or '/' in name or '\\' in name:
                    raise ValueError('Unsafe release asset name')
                expected_path = f'{RELEASE_DIRECTORY}/{engine}/{tag}/{name}'
                if asset['preserved_path'] != expected_path:
                    raise ValueError('Unexpected release asset path')
                if expected_path in seen:
                    raise ValueError('Duplicate release asset path')
                seen.add(expected_path)
                path = confined(root, expected_path)
                content = path.read_bytes()
                if type(asset['size']) is not int or asset['size'] != len(content):
                    raise ValueError('Historical release asset size differs: ' + expected_path)
                digest = 'sha256:' + hashlib.sha256(content).hexdigest()
                if asset['digest'] != digest:
                    raise ValueError('Historical release asset digest differs: ' + expected_path)
                assets.append({'tag': tag, 'name': name, 'preserved_path': expected_path,
                               'size': len(content), 'digest': digest})
        result[engine] = assets
    return result


def main() -> int:
    try:
        print(json.dumps({'status': 'preserved-source-integrity', 'engines': verify(),
                          'historical_release_assets': verify_release_assets()}, indent=2))
    except (OSError, ValueError, TypeError, KeyError) as error:
        print('Thesis source integrity failed: ' + str(error), file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
