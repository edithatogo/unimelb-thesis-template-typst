"""The consolidation must detect missing, replaced or linked source assets."""
import hashlib
import json
from pathlib import Path
import tempfile
import unittest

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


if __name__ == '__main__':
    unittest.main()
