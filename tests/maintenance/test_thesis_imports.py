"""The consolidation must detect missing, replaced or linked source assets."""
from contextlib import redirect_stderr, redirect_stdout
from copy import deepcopy
from functools import partial
import hashlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from scripts import verify_thesis_imports as imports


class ThesisImportTests(unittest.TestCase):
    def setUp(self):
        self.work = tempfile.TemporaryDirectory()
        self.root = Path(self.work.name)
        donors = []
        for engine in ('latex', 'quarto'):
            directory = self.root / 'engines' / engine
            directory.mkdir(parents=True)
            data = b'Synthetic license fixture\n'
            (directory / 'LICENSE').write_bytes(data)
            donors.append({'engine': engine, 'destination': 'engines/' + engine,
                'source_head': 'a' * 40, 'files': [{'path': 'LICENSE', 'mode': '100644',
                'sha256': hashlib.sha256(data).hexdigest(),
                'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}]})
        for donor in donors:
            source = self.root / donor['destination'] / 'sample.typ'
            source.write_bytes(data)
            donor['files'].append(dict(donor['files'][0], path='sample.typ'))
        self.manifest = self.root / imports.MANIFEST
        self.manifest.parent.mkdir(parents=True)
        self.manifest.write_text(json.dumps({'schema_version': 1, 'donors': donors}))
        self.release_bytes = b'%PDF-1.4\nSynthetic truncated historical fixture\n'
        self.release_path = self.root / imports.RELEASE_DIRECTORY / 'latex/v1.2.0/Thesis.pdf'
        self.release_path.parent.mkdir(parents=True)
        self.release_path.write_bytes(self.release_bytes)
        self.release_manifest = self.root / imports.RELEASES
        self.release_data = {'schema_version': 1, 'latex': [{'tag': 'v1.2.0', 'assets': [{
            'name': 'Thesis.pdf', 'size': len(self.release_bytes),
            'digest': 'sha256:' + hashlib.sha256(self.release_bytes).hexdigest(),
            'preserved_path': str(self.release_path.relative_to(self.root)),
            'validation': {'status': 'invalid-historical-pdf'},
        }]}], 'quarto': []}
        self.release_manifest.write_text(json.dumps(self.release_data))

    def tearDown(self):
        self.work.cleanup()

    def test_preserved_bytes_have_an_explicit_engine_receipt(self):
        self.assertEqual(set(imports.verify(self.root)), {'latex', 'quarto'})

    def test_missing_or_replaced_license_fails(self):
        path = self.root / 'engines/latex/LICENSE'
        path.write_text('Wrong source')
        with self.assertRaisesRegex(ValueError, 'byte drift'):
            imports.verify(self.root)
        path.unlink()
        with self.assertRaisesRegex(ValueError, 'Missing'):
            imports.verify(self.root)

    def test_symlink_cannot_substitute_identical_license_bytes(self):
        path = self.root / 'engines/latex/LICENSE'
        path.unlink()
        path.symlink_to('../quarto/LICENSE')
        with self.assertRaisesRegex(ValueError, 'Linked'):
            imports.verify(self.root)

    def test_deliberate_adaptation_keeps_original_identity_and_needs_reason(self):
        path = self.root / 'engines/latex/sample.typ'
        path.write_text('Synthetic documented adaptation')
        manifest = json.loads(self.manifest.read_text())
        change = {'sha256': hashlib.sha256(path.read_bytes()).hexdigest(), 'reason': ''}
        manifest['donors'][0]['adaptations'] = {'sample.typ': change}
        self.manifest.write_text(json.dumps(manifest))
        with self.assertRaisesRegex(ValueError, 'reason'):
            imports.verify(self.root)
        change['reason'] = 'Fixture only; real donor license notices remain preserved.'
        self.manifest.write_text(json.dumps(manifest))
        self.assertEqual(imports.verify(self.root)['latex']['documented_adaptations'], 1)

    def test_invalid_historical_pdf_is_preserved_without_claiming_pdf_validity(self):
        result = imports.verify_release_assets(self.root)
        self.assertEqual(len(result['latex']), 1)
        self.assertEqual(result['latex'][0]['digest'],
                         'sha256:' + hashlib.sha256(self.release_bytes).hexdigest())
        self.assertEqual(result['quarto'], [])

    def test_same_size_release_corruption_fails_digest_check(self):
        self.release_path.write_bytes(b'X' + self.release_bytes[1:])
        with self.assertRaisesRegex(ValueError, 'digest differs'):
            imports.verify_release_assets(self.root)

    def test_truncated_release_asset_fails_size_check(self):
        self.release_path.write_bytes(self.release_bytes[:-1])
        with self.assertRaisesRegex(ValueError, 'size differs'):
            imports.verify_release_assets(self.root)

    def test_release_manifest_cannot_substitute_an_unrelated_or_escaping_path(self):
        for path in ('../../outside.pdf', '/tmp/outside.pdf', 'engines/latex/LICENSE'):
            with self.subTest(path=path):
                self.release_data['latex'][0]['assets'][0]['preserved_path'] = path
                self.release_manifest.write_text(json.dumps(self.release_data))
                with self.assertRaisesRegex(ValueError, 'release asset path'):
                    imports.verify_release_assets(self.root)

    def test_identical_release_bytes_cannot_be_read_through_a_symlink(self):
        other = self.root / 'other.pdf'
        other.write_bytes(self.release_bytes)
        self.release_path.unlink()
        self.release_path.symlink_to(other)
        with self.assertRaisesRegex(ValueError, 'Linked'):
            imports.verify_release_assets(self.root)

    def test_duplicate_release_asset_is_not_counted_as_independent_preservation(self):
        self.release_data['latex'][0]['assets'].append(
            dict(self.release_data['latex'][0]['assets'][0]))
        self.release_manifest.write_text(json.dumps(self.release_data))
        with self.assertRaisesRegex(ValueError, 'Duplicate release asset path'):
            imports.verify_release_assets(self.root)

    def test_malformed_release_metadata_cannot_support_a_preservation_receipt(self):
        cases = (
            (('schema_version',), 99, 'Unsupported'),
            (('latex',), {}, 'inventory must be a list'),
            (('latex', 0, 'tag'), '../outside', 'Unsafe release tag'),
            (('latex', 0, 'assets'), {}, 'assets must be a list'),
            (('latex', 0, 'assets', 0, 'name'), '../outside.pdf', 'Unsafe release asset name'),
            (('latex', 0, 'assets', 0, 'size'), True, 'size differs'),
        )
        for keys, value, message in cases:
            with self.subTest(keys=keys):
                manifest = deepcopy(self.release_data)
                target = manifest
                for key in keys[:-1]:
                    target = target[key]
                target[keys[-1]] = value
                self.release_manifest.write_text(json.dumps(manifest))
                with self.assertRaisesRegex(ValueError, message):
                    imports.verify_release_assets(self.root)

    def test_cli_emits_no_success_receipt_after_release_corruption(self):
        source_check = partial(imports.verify, self.root)
        release_check = partial(imports.verify_release_assets, self.root)
        with patch.object(imports, 'verify', source_check), \
                patch.object(imports, 'verify_release_assets', release_check):
            stdout, stderr = io.StringIO(), io.StringIO()
            with redirect_stdout(stdout), redirect_stderr(stderr):
                self.assertEqual(imports.main(), 0)
            receipt = json.loads(stdout.getvalue())
            self.assertEqual(receipt['historical_release_assets']['latex'][0]['size'],
                             len(self.release_bytes))
            self.assertEqual(stderr.getvalue(), '')
            self.release_path.write_bytes(b'X' + self.release_bytes[1:])
            stdout, stderr = io.StringIO(), io.StringIO()
            with redirect_stdout(stdout), redirect_stderr(stderr):
                self.assertEqual(imports.main(), 1)
            self.assertEqual(stdout.getvalue(), '')
            self.assertIn('Historical release asset digest differs', stderr.getvalue())


if __name__ == '__main__':
    unittest.main()
