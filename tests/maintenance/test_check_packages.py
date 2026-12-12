"""Direct package drift must fail without pretending to query remote versions."""
import json
from contextlib import redirect_stderr, redirect_stdout
from functools import partial
from io import StringIO
from pathlib import Path
import tempfile
import unittest
from unittest import mock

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

    def test_observation_requires_supported_schema_and_official_source(self):
        original = json.loads(self.inventory.read_text())
        invalid = [([], 'Unsupported'),
                   (dict(original, schema_version=2), 'Unsupported')]
        untrusted = dict(original)
        untrusted['packages'] = [dict(original['packages'][0],
            registry_source='https://untrusted.example/codly')]
        invalid.append((untrusted, 'official registry'))
        for document, expected in invalid:
            with self.subTest(document=document):
                self.inventory.write_text(json.dumps(document))
                with self.assertRaisesRegex(ValueError, expected):
                    check_packages.check(self.root)

    def test_cli_reports_real_inventory_failure_without_success_message(self):
        # Only relocate the repository input; the checker and CLI run unmocked.
        checker = partial(check_packages.check, self.root)
        for content in ('{malformed', '{}', '[]'):
            with self.subTest(content=content):
                self.inventory.write_text(content)
                output, errors = StringIO(), StringIO()
                with mock.patch.object(check_packages, 'check', checker), \
                        redirect_stdout(output), redirect_stderr(errors):
                    self.assertEqual(check_packages.main(), 1)
                self.assertEqual(output.getvalue(), '')
                self.assertIn('Package inventory failed:', errors.getvalue())

    def test_cli_success_names_observation_date_and_offline_limits(self):
        output, errors = StringIO(), StringIO()
        with mock.patch.object(check_packages, 'check',
                partial(check_packages.check, self.root)), \
                redirect_stdout(output), redirect_stderr(errors):
            self.assertEqual(check_packages.main(), 0)
        self.assertIn('1 direct runtime imports', output.getvalue())
        self.assertIn('2026-12-13', output.getvalue())
        self.assertIn('does not query current releases', output.getvalue())
        self.assertEqual(errors.getvalue(), '')


if __name__ == '__main__':
    unittest.main()
