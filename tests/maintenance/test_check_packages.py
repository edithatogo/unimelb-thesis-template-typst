"""Direct package drift must fail without pretending to query remote versions."""
import json
from pathlib import Path
import tempfile
import unittest

from scripts import check_packages


class PackageInventoryTests(unittest.TestCase):
    def setUp(self):
        self.work = tempfile.TemporaryDirectory()
        self.root = Path(self.work.name)
        for name in check_packages.RUNTIME_PATHS:
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text('// synthetic runtime\n')
        self.source = self.root / 'utils/style.typ'
        self.source.write_text('#import "@preview/codly:2.0.0" as codly\n')
        self.inventory = self.root / 'tooling/typst-packages.json'
        self.inventory.parent.mkdir()
        self.inventory.write_text(json.dumps({'schema_version': 1, 'observed_on': '2026-12-13', 'packages': [{
            'name': 'codly', 'version': '2.0.0',
            'registry_source': 'https://api.github.com/repos/typst/packages/contents/packages/preview/codly?ref=main'}]}))

    def tearDown(self):
        self.work.cleanup()

    def test_matching_pin_reports_dated_observation(self):
        self.assertEqual(check_packages.check(self.root), ('2026-12-13', 1))

    def test_changed_missing_or_extra_pin_is_rejected(self):
        for content in ('', '#import "@preview/codly:1.3.0": *',
                        '#import "@preview/codly:2.0.0": *\n#import "@preview/unify:0.8.1": unit'):
            with self.subTest(content=content), self.assertRaisesRegex(ValueError, 'differ'):
                self.source.write_text(content)
                check_packages.check(self.root)

    def test_conflicting_versions_across_runtime_files_are_rejected(self):
        (self.root / 'lib.typ').write_text('#import "@preview/codly:1.3.0": *')
        with self.assertRaisesRegex(ValueError, 'Conflicting'):
            check_packages.check(self.root)

    def test_observation_does_not_accept_duplicate_or_unpinned_versions(self):
        original = json.loads(self.inventory.read_text())
        for version in ('latest', '2.0'):
            value = dict(original)
            value['packages'] = [dict(original['packages'][0], version=version)]
            self.inventory.write_text(json.dumps(value))
            with self.assertRaisesRegex(ValueError, 'unpinned'):
                check_packages.check(self.root)
        original['packages'] *= 2
        self.inventory.write_text(json.dumps(original))
        with self.assertRaisesRegex(ValueError, 'Duplicate'):
            check_packages.check(self.root)

    def test_external_symlink_cannot_supply_the_observed_imports(self):
        outside = self.root.parent / (self.root.name + '-external.typ')
        outside.write_text(self.source.read_text())
        try:
            self.source.unlink()
            self.source.symlink_to(outside)
            with self.assertRaises(check_packages.PackageError):
                check_packages.check(self.root)
        finally:
            outside.unlink()


if __name__ == '__main__':
    unittest.main()
