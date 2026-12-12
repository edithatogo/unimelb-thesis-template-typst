#!/usr/bin/env python3
"""Render synthetic books in a fresh source copy and inspect actual artifacts."""
from __future__ import annotations

import argparse
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
VERSION = '1.11.9'


def command(args, cwd):
    result = subprocess.run(args, cwd=cwd, text=True, capture_output=True, timeout=300)
    if result.returncode:
        raise RuntimeError(f'{args[0]} failed:\n{result.stdout[-6000:]}\n{result.stderr[-6000:]}')
    if 'Unable to resolve crossref' in result.stdout + result.stderr:
        raise RuntimeError('Quarto emitted an unresolved cross-reference')
    return result.stdout


class Text(HTMLParser):
    def __init__(self):
        super().__init__()
        self.pieces = []
    def handle_data(self, data):
        self.pieces.append(data)


def verify(project, target):
    quarto = shutil.which('quarto')
    if quarto is None:
        raise RuntimeError('Install the pinned Quarto CLI before verification')
    if command([quarto, '--version'], ROOT).strip() != VERSION:
        raise RuntimeError(f'Verification requires Quarto {VERSION}')
    title = 'A Quarto PhD Thesis' if project == '.' else 'A Modernised Thesis Template'
    with tempfile.TemporaryDirectory(prefix='quarto-thesis-') as work:
        checkout = Path(work) / 'source'
        shutil.copytree(ROOT, checkout, ignore=shutil.ignore_patterns(
            '.git', '_book', '_output', '.quarto', '.venv', 'build', '__pycache__'))
        book = checkout / project
        command([quarto, 'render', str(book), '--to', target], checkout)
        output = book / '_book'
        if target == 'html':
            path = output / 'index.html'
            parser = Text()
            parser.feed(path.read_text(encoding='utf-8'))
            text = ' '.join(parser.pieces)
            if title not in text or not (output / 'chapters/Chapter1.html').is_file():
                raise RuntimeError('HTML book metadata or chapter output missing')
            detail = {'html_pages': len(list(output.rglob('*.html')))}
        else:
            path = output / 'thesis.pdf'
            if not path.is_file() or path.read_bytes()[:5] != b'%PDF-':
                raise RuntimeError('Fresh PDF artifact missing')
            command(['qpdf', '--check', str(path)], checkout)
            info = command(['pdfinfo', str(path)], checkout)
            pages = re.search(r'^Pages:\s+(\d+)$', info, re.MULTILINE)
            if pages is None or int(pages[1]) < 4:
                raise RuntimeError('PDF page inventory is incomplete')
            text = command(['pdftotext', '-enc', 'UTF-8', str(path), '-'], checkout)
            first = ' '.join(text.split('\f')[0].split())
            for expected in (title, 'Synthetic Student', 'Doctor of Philosophy', 'Synthetic School'):
                if expected not in first:
                    raise RuntimeError('Title-page metadata missing or misplaced: ' + expected)
            for expected in ('Abstract', 'Declaration', 'Acknowledgements'):
                if expected not in text:
                    raise RuntimeError('Rendered front matter missing: ' + expected)
            detail = {'physical_pages': int(pages[1]), 'title_page': 1}
        return {'project': project, 'format': target, 'quarto': VERSION,
                'artifact_sha256': hashlib.sha256(path.read_bytes()).hexdigest(),
                'status': 'synthetic-render-verified', **detail,
                'institutional_approval': 'unverified', 'accessibility': 'unverified'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--format', choices=('unimelb-typst', 'html', 'pdf'), required=True)
    parser.add_argument('--project', choices=('.', 'example'), action='append')
    args = parser.parse_args()
    results = [verify(project, args.format) for project in (args.project or ['.', 'example'])]
    print(json.dumps(results, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
