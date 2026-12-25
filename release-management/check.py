"""Fast static contracts, shell parsing, and optional actionlint validation."""
import ast
from pathlib import Path
import re
import sys
from common import ROOT, REPOSITORY, run, yaml_read


CALLERS = {
    ('import-zensical-sites.yml', 'import'): f'{REPOSITORY}/.github/workflows/import-zensical-sites.yml@v1',
    ('zensical-to-preview.yml', 'site'): f'{REPOSITORY}/.github/workflows/build-fr-zensical.yml@v1',
}


def check_action_pins(workflows, composites):
    errors = []

    def check_ref(path, location, uses):
        if uses.startswith('./'):
            return
        if uses.startswith('docker://'):
            if re.fullmatch(r'docker://[^@\s]+@sha256:[0-9a-f]{64}', uses):
                return
            required = 'a SHA-256 image digest'
        else:
            if re.fullmatch(r'[^@\s]+@[0-9a-f]{40}', uses):
                return
            required = 'a full 40-character commit SHA'
        errors.append(f'{path}: {location} uses {uses!r}. Pin it to {required}.')

    def check_steps(path, location, steps):
        for index, step in enumerate(steps, 1):
            if 'uses' in step:
                check_ref(path, f'{location} step {index}', step['uses'])

    for path, workflow in workflows.items():
        for name, job in workflow['jobs'].items():
            if 'uses' in job and job['uses'] != CALLERS.get((str(path), name)):
                check_ref(path, f'job {name}', job['uses'])
            check_steps(path, f'job {name}', job.get('steps', []))
    for path, steps in composites.items():
        check_steps(path, 'composite', steps)
    if errors:
        for error in errors:
            message = error.replace('%', '%25').replace('\r', '%0D').replace('\n', '%0A')
            print(f'::error::{message}', file=sys.stderr)
        raise SystemExit(1)


def check_shell(steps):
    for step in steps:
        if 'run' in step:
            # Substitute expressions before bash parses its script.
            script = re.sub(r'\$\{\{.*?\}\}', 'EXPRESSION', step['run'])
            run('bash', '-n', input=script)


def check():
    files = sorted(p for p in (ROOT / '.github/workflows').iterdir()
                   if p.suffix in ('.yml', '.yaml') and p.is_file())
    files += [ROOT / template for template, _ in CALLERS]
    workflows = {p.relative_to(ROOT): yaml_read(p) for p in files}
    composites = {}
    for path in sorted(ROOT.rglob('action.y*ml')):
        if path.name not in ('action.yml', 'action.yaml') or not path.is_file():
            continue
        runs = yaml_read(path).get('runs', {})
        if runs.get('using') == 'composite':
            composites[path.relative_to(ROOT)] = runs['steps']
    check_action_pins(workflows, composites)

    docs = {p.name: doc for p, doc in workflows.items() if p.parent == Path('.github/workflows')}
    for path, workflow in workflows.items():
        assert 'on' in workflow, path
        for job in workflow['jobs'].values():
            if 'uses' in job and job['uses'].startswith((REPOSITORY + '/', './.github/workflows/')):
                match = re.fullmatch(r'(?:' + re.escape(REPOSITORY) + r'/|\./)([\w./-]+)(?:@(v1|[0-9a-f]{40}))?', job['uses'])
                assert match, job['uses']
                target = workflows[Path(match[1])]
                spec = target['on']['workflow_call'].get('inputs', {})
                supplied = job.get('with', {})
                assert not supplied.keys() - spec.keys(), (path, supplied.keys() - spec.keys())
                for key, value in spec.items():
                    assert not value.get('required') or key in supplied, (path, key)
            check_shell(job.get('steps', []))
    builder = docs['build-zensical-artifact.yml']
    assert builder['permissions'] == {'contents': 'read'}
    assert set(builder['jobs']) == {'build'}
    assert 'permissions' not in builder['jobs']['build']
    importer = docs['import-zensical-sites.yml']
    for job in importer['jobs'].values():
        assert not {'pages', 'id-token'} & job.get('permissions', {}).keys()
    assert importer['jobs']['build']['uses'] == './.github/workflows/build-zensical-artifact.yml'
    assert docs['build-fr-zensical.yml']['jobs']['build']['uses'] == './.github/workflows/build-zensical-artifact.yml'
    deployment = docs['build-fr-zensical.yml']['jobs']['deploy']
    assert deployment['permissions'] == {'pages': 'write', 'id-token': 'write'}
    assert deployment['if'] == 'inputs.deploy'
    assert docs['local-ci.yml']['on']['push']['branches'] == ['main']
    assert docs['local-ci.yml']['on']['pull_request']['branches'] == ['main']
    assert set(docs['local-release.yml']['on']) == {'workflow_dispatch'}
    test_workflow = docs['local-test.yml']
    assert set(test_workflow['on']) == {'workflow_dispatch'}
    assert test_workflow['jobs']['test']['uses'] == './.github/workflows/local-release-e2e.yml'
    assert 'secrets.' not in (ROOT / '.github/workflows/local-test.yml').read_text()
    release_job = docs['local-release.yml']['jobs']['release']
    assert release_job['permissions'] == {'contents': 'write', 'actions': 'write', 'pull-requests': 'write'}
    assert 'secrets.' not in (ROOT / '.github/workflows/local-release.yml').read_text()
    harness = docs['local-release-e2e.yml']['jobs']
    for job_name, template, template_job in [('import', 'import-zensical-sites.yml', 'import'),
                                             ('preview', 'zensical-to-preview.yml', 'site')]:
        caller = workflows[Path(template)]['jobs'][template_job]
        expected_path = './' + caller['uses'].split(REPOSITORY + '/', 1)[1].split('@', 1)[0]
        assert harness[job_name]['uses'] == expected_path
    assert harness['import']['with']['create-pr'] is True
    assert harness['import']['with']['release-test'] is True
    assert harness['preview']['with']['deploy'] is False
    assert harness['preview']['with']['preview-urls'] is True

    for path in [*ROOT.glob('release-management/**/*.py'), *ROOT.glob('import-zensical-sites/*.py')]:
        ast.parse(path.read_text(), filename=str(path))
    for steps in composites.values():
        check_shell(steps)
    if '--actionlint' in sys.argv:
        # GitHub.com's workflow identity contexts and Ubuntu 26.04 hosted label
        # are newer than this pinned linter's schema. Keep exceptions exact.
        run('actionlint', '-ignore', r'property "workflow_(repository|sha)" is not defined',
            '-ignore', r'^label "ubuntu-26\.04" is unknown\.',
            *map(str, files))
    print('Action pins, workflow interfaces, permission boundaries, Python and shell syntax passed.')


if __name__ == '__main__':
    check()
