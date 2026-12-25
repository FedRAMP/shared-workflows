"""Pinning rules exercised by quick CI and release checks."""
from contextlib import redirect_stderr
import io
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'release-management'))
import check
from common import yaml_read


class ActionPinTests(unittest.TestCase):
    def test_pinned_and_local_references_and_release_callers_pass(self):
        workflows = {Path(name): yaml_read(ROOT / name)
                     for name in ('import-zensical-sites.yml', 'zensical-to-preview.yml')}
        for workflow in workflows.values():
            self.assertTrue(next(iter(workflow['jobs'].values()))['uses'].endswith('@v1'))
        workflows[Path('.github/workflows/test.yml')] = {'jobs': {
            'local': {'uses': './.github/workflows/build.yml'},
            'external': {'uses': 'org/repo/.github/workflows/build.yml@' + 'a' * 40},
            'build': {'steps': [{'uses': './local'}, {'uses': 'org/repo/subdir@' + 'b' * 40}]},
        }}
        check.check_action_pins(workflows, {Path('local/action.yml'): [
            {'uses': 'docker://example/image@sha256:' + 'c' * 64},
        ]})

    def test_v1_exception_applies_only_to_the_expected_caller_job(self):
        caller = 'FedRAMP/shared-workflows/.github/workflows/import-zensical-sites.yml@v1'
        workflows = {
            Path('import-zensical-sites.yml'): {'jobs': {
                'import': {'uses': 'other/repo/.github/workflows/build.yml@v1'},
                'extra': {'uses': caller},
            }},
            Path('.github/workflows/import-zensical-sites.yml'): {'jobs': {'import': {'uses': caller}}},
        }
        errors = io.StringIO()
        with redirect_stderr(errors), self.assertRaises(SystemExit):
            check.check_action_pins(workflows, {})
        self.assertEqual(errors.getvalue().count('::error::'), 3)

    def test_quick_check_reports_all_unpinned_references_and_fails(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            for name in ('import-zensical-sites.yml', 'zensical-to-preview.yml'):
                shutil.copy(ROOT / name, root / name)
            workflows = root / '.github/workflows'
            workflows.mkdir(parents=True)
            (workflows / 'test.yaml').write_text("""\
on: push
jobs:
  call:
    uses: org/repo/.github/workflows/test.yml@main
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v5
      - uses: org/action@1234567
      - uses: org/action@v1.2.3
      - uses: org/action
""")
            for extension in ('yml', 'yaml'):
                action = root / 'tools' / extension / f'action.{extension}'
                action.parent.mkdir(parents=True)
                action.write_text('runs:\n  using: composite\n  steps:\n    - uses: docker://example/image:latest\n')

            errors = io.StringIO()
            with patch.object(check, 'ROOT', root), redirect_stderr(errors), self.assertRaises(SystemExit) as result:
                check.check()
            self.assertEqual(result.exception.code, 1)
            log = errors.getvalue()
            self.assertEqual(log.count('::error::'), 7)
            self.assertIn("test.yaml: job call uses 'org/repo/.github/workflows/test.yml@main'", log)
            self.assertIn("test.yaml: job build step 1 uses 'actions/checkout@v5'", log)
            self.assertIn('full 40-character commit SHA', log)
            self.assertIn('tools/yml/action.yml: composite step 1', log)
            self.assertIn('tools/yaml/action.yaml: composite step 1', log)
            self.assertIn('SHA-256 image digest', log)
