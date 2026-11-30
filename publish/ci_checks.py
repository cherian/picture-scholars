#!/usr/bin/env python3
"""PR policy and chapter checks. Integration contracts: .github/CI-INTEGRATION.md."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

from ci_validate import check_manifest, strict_json

CHECKS = ('align', 'qa-check', 'codex-review', 'qa', 'study')
RIGHTS = 'I have the right to contribute this material and to share it under the license listed below.'
MANIFEST_PATH = re.compile(r'grade-\d+/[^/]+/[^/]+/unit\.json\Z')
COMMIT = re.compile(r'[0-9a-f]{40}\Z')


def git(root, *args):
    result = subprocess.run(['git', '-C', str(root), *args], capture_output=True, text=True)
    if result.returncode:
        raise ValueError(result.stderr.strip() or f'git {args[0]} failed')
    return result.stdout


def base_files(root, base):
    if not COMMIT.fullmatch(base):
        raise ValueError('base must be the full 40-character PR base commit SHA')
    git(root, 'rev-parse', '--verify', base + '^{commit}')
    return set(git(root, 'ls-tree', '-r', '--name-only', '-z', base).split('\0')) - {''}


def read_baseline(root, base):
    try:
        baseline = strict_json(git(root, 'show', base + ':ci-baseline.json'))
    except ValueError as exc:
        raise ValueError(f'ci-baseline.json must exist and be valid at the PR base commit {base}: {exc}') from exc
    if not isinstance(baseline, dict) or baseline.get('version') != 1:
        raise ValueError('unsupported ci-baseline.json schema; see .github/CI-INTEGRATION.md')
    if not isinstance(baseline.get('chapters'), dict) or not isinstance(baseline.get('units'), dict):
        raise ValueError('ci-baseline.json must contain chapters and units objects')
    for path, checks in baseline['chapters'].items():
        if not isinstance(checks, dict) or any(type(checks.get(name)) is not bool for name in CHECKS):
            raise ValueError(f'baseline chapter {path} must record a boolean for every check')
    return baseline


def manifests(root):
    result = {}
    for path in sorted(root.glob('grade-*/*/*/unit.json')):
        manifest = strict_json(path.read_text())
        check_manifest(manifest)
        result[path.parent.relative_to(root).as_posix()] = manifest
    return result


def make_plan(root, base):
    before = base_files(root, base)
    baseline = read_baseline(root, base)
    changed = set(git(root, 'diff', '--name-only', '-z', base, 'HEAD', '--').split('\0')) - {''}
    all_units = '.lesson-comic-rev' in changed
    result = {'base': base, 'units': []}
    for unit, manifest in manifests(root).items():
        if not all_units and not any(path.startswith(unit + '/') for path in changed):
            continue
        listed = {chapter['slug'] for chapter in manifest['chapters']}
        unlisted = sorted(path.parent.name for path in (root / unit).glob('ch*/data.js') if path.parent.name not in listed)
        if unlisted:
            raise ValueError(f'{unit}: chapter data missing from unit.json: ' + ', '.join(unlisted))
        chapters = []
        for chapter in manifest['chapters']:
            path = unit + '/' + chapter['slug']
            has_data = (root / path / 'data.js').is_file()
            if not has_data and chapter.get('status') != 'ready':
                continue
            if not has_data:
                raise ValueError(f'ready chapter has no data.js: {path}')
            new = path + '/data.js' not in before
            work = f'{unit}/work/ch{chapter["n"]:02d}/'
            required = new or path not in baseline['chapters'] or any(
                p.startswith(path + '/') or p.startswith(work) for p in changed)
            checks = {name: True for name in CHECKS} if required else baseline['chapters'][path]
            chapters.append({'path': path, 'n': chapter['n'], 'required': required, 'checks': checks})
        entry = {'path': unit, 'chapters': chapters}
        if manifest.get('subject') == 'science':
            old = unit + '/unit.json' in before
            record = baseline['units'].get(unit)
            if old and (not isinstance(record, dict) or type(record.get('teacher-smoke')) is not bool):
                raise ValueError(f'base baseline is missing science unit {unit}')
            teacher = record.get('teacher') if record else {'matches': True}
            if not isinstance(teacher, dict) or type(teacher.get('matches')) is not bool:
                raise ValueError(f'baseline needs teacher.matches for {unit}')
            if not teacher['matches'] and not re.fullmatch(r'[0-9a-f]{64}', teacher.get('sha256', '')):
                raise ValueError(f'grandfathered teacher.html needs its baseline sha256 for {unit}')
            entry['teacher'] = teacher
            entry['teacher-smoke'] = not old or any(c['required'] for c in chapters) or record['teacher-smoke']
        result['units'].append(entry)
    return result


def pinned_revision(root):
    revision = (root / '.lesson-comic-rev').read_text().strip()
    if not COMMIT.fullmatch(revision):
        raise ValueError(f'.lesson-comic-rev is {revision!r}; replace PENDING with the public skill commit at cutover')
    return revision


def check_rights(root, base, event):
    before = base_files(root, base)
    body = strict_json(event.read_text()).get('pull_request', {}).get('body') or ''
    # Comments in the template are instructions, not completed declarations.
    body = re.sub(r'<!--[\s\S]*?-->', '', body)
    if not re.search(r'^\s*-\s*\[[xX]\]\s*' + re.escape(RIGHTS) + r'\s*$', body, re.M):
        raise ValueError('PR body must tick the rights attestation checkbox')
    blocks = []
    block = {}
    for line in body.splitlines():
        match = re.match(r'^\s*(Unit|Source|License):\s*(.*?)\s*$', line)
        if not match:
            continue
        key, value = match.groups()
        if key == 'Unit' and block:
            blocks.append(block)
            block = {}
        if key in block:
            raise ValueError(f'PR body repeats {key}; add a Unit: line for each source block')
        block[key] = value
    if block:
        blocks.append(block)
    if not blocks or any(not b.get('Source') or not b.get('License') for b in blocks):
        raise ValueError('PR body must fill in Source: and License: fields')
    for block in blocks:
        if any(re.fullmatch(r'<.*>|\[.*\]', block[key]) for key in ('Source', 'License')):
            raise ValueError('replace the Source: and License: placeholders')
    for unit, manifest in manifests(root).items():
        if unit + '/unit.json' in before:
            continue
        candidates = [b for b in blocks if b.get('Unit') == unit]
        if len(blocks) == 1 and not blocks[0].get('Unit'):
            candidates = blocks
        if len(candidates) != 1:
            raise ValueError(f'PR body needs one Unit: {unit} source/license block')
        declared = candidates[0]
        if not isinstance(manifest.get('source'), str) or manifest['source'].strip() != declared['Source']:
            raise ValueError(f'{unit}/unit.json source must equal the PR Source: field')
        license_info = manifest.get('license', {})
        if not isinstance(license_info, dict) or declared['License'] not in {license_info.get('name'), license_info.get('url')}:
            raise ValueError(f'{unit}/unit.json license.name or license.url must equal the PR License: field')


def check_teacher_hashes(root, plan):
    for unit in plan['units']:
        teacher = unit.get('teacher')
        if not teacher or teacher['matches']:
            continue
        path = root / unit['path'] / 'teacher.html'
        if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != teacher['sha256']:
            raise ValueError(f'{unit["path"]}: grandfathered teacher.html changed; recover rubric inputs before replacing it')


def check_skill_contract(skill):
    checker = skill / 'tools/qa-check.py'
    result = subprocess.run([sys.executable, str(checker), '--help'], capture_output=True, text=True)
    if result.returncode or '--required' not in result.stdout + result.stderr:
        raise ValueError('pinned qa-check.py must support --help and advertise --required; legacy skip mode cannot validate changed chapters')


def run_checks(root, skill, plan):
    check_skill_contract(skill)
    check_teacher_hashes(root, plan)
    env = {**os.environ, 'LESSON_COMIC_ROOT': str(root), 'LESSON_COMIC_SKILL': str(skill)}
    tools = skill / 'tools'
    failed = []

    def run(label, command, required=True):
        print(f'CHECK {label}', flush=True)
        result = subprocess.run([str(x) for x in command], cwd=root, env=env)
        if result.returncode:
            print(('FAIL ' if required else 'BASELINE FAILURE ') + label, flush=True)
            if required:
                failed.append(label)
            return False
        return True

    for unit in plan['units']:
        unit_dir = root / unit['path']
        for chapter in unit['chapters']:
            chapter_dir = root / chapter['path']
            required = chapter['required']
            commands = {
                'align': [sys.executable, tools / 'align.py', chapter_dir],
                'qa-check': [sys.executable, tools / 'qa-check.py', unit_dir, str(chapter['n'])] + (['--required'] if required else []),
                'codex-review': [sys.executable, tools / 'codex-review.py', 'check', chapter_dir],
                'qa': ['node', tools / 'qa.js', chapter_dir],
                'study': ['node', tools / 'study.js', chapter_dir],
            }
            # Regenerate before browser checks, so a hand-edited index.html is
            # rejected before it is loaded by qa.js or study.js.
            if required:
                with tempfile.TemporaryDirectory(prefix='.ci-page-', dir=root) as temporary:
                    generated = Path(temporary) / 'index.html'
                    label = chapter['path'] + ': index.html regeneration'
                    if run(label, [sys.executable, tools / 'build-page.py', chapter_dir, '--name', generated]):
                        if not (chapter_dir / 'index.html').is_file() or generated.read_bytes() != (chapter_dir / 'index.html').read_bytes():
                            failed.append(label)
                            print('FAIL ' + label + ' differs from committed page', flush=True)
                            continue
                    else:
                        continue
            for name in CHECKS:
                run(chapter['path'] + ': ' + name, commands[name], chapter['checks'][name])
        if 'teacher' not in unit:
            continue
        if unit['teacher']['matches']:
            # build-teacher.py writes teacher.html in place. Give it a minimal
            # temporary unit, keeping the unit basename used in card IDs.
            with tempfile.TemporaryDirectory(prefix='.ci-teacher-', dir=root) as temporary:
                copy = Path(temporary) / unit_dir.name
                copy.mkdir()
                shutil.copy2(unit_dir / 'unit.json', copy / 'unit.json')
                for chapter in unit['chapters']:
                    slug = Path(chapter['path']).name
                    (copy / slug).mkdir()
                    shutil.copy2(root / chapter['path'] / 'data.js', copy / slug / 'data.js')
                    rubric = Path(f'work/ch{chapter["n"]:02d}/rubrics.json')
                    if (unit_dir / rubric).is_file():
                        (copy / rubric).parent.mkdir(parents=True)
                        shutil.copy2(unit_dir / rubric, copy / rubric)
                label = unit['path'] + ': teacher.html regeneration'
                if not run(label, [sys.executable, tools / 'build-teacher.py', copy]):
                    continue
                committed = unit_dir / 'teacher.html'
                if not committed.is_file() or (copy / 'teacher.html').read_bytes() != committed.read_bytes():
                    failed.append(label)
                    print('FAIL ' + label + ' differs from committed page', flush=True)
                    continue
        run(unit['path'] + ': teacher-smoke', ['node', tools / 'teacher-smoke.js', unit_dir], unit['teacher-smoke'])
    if failed:
        raise ValueError(f'{len(failed)} required check(s) failed: ' + '; '.join(failed))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    commands = parser.add_subparsers(dest='command', required=True)
    commands.add_parser('pin')
    for name in ('plan', 'rights', 'teachers', 'check'):
        command = commands.add_parser(name)
        command.add_argument('--base', required=True)
        if name == 'rights':
            command.add_argument('--event', type=Path, required=True)
        if name == 'check':
            command.add_argument('--skill', type=Path, required=True)
    contract = commands.add_parser('skill-contract')
    contract.add_argument('--skill', type=Path, required=True)
    args = parser.parse_args()
    root = args.root.resolve()
    try:
        if args.command == 'pin':
            print(pinned_revision(root))
        elif args.command == 'rights':
            check_rights(root, args.base, args.event)
            print('PR rights, source, and license checks passed.')
        elif args.command == 'skill-contract':
            check_skill_contract(args.skill.resolve())
            print('Pinned skill supports required Q&A evidence checks.')
        else:
            plan = make_plan(root, args.base)
            if args.command == 'plan':
                print(json.dumps(plan, indent=2))
            elif args.command == 'teachers':
                check_teacher_hashes(root, plan)
                print('Grandfathered teacher.html hashes match the base baseline.')
            else:
                run_checks(root, args.skill.resolve(), plan)
                print('All required chapter and teacher checks passed.')
    except (ValueError, OSError) as exc:
        print('FAIL ' + str(exc), file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
