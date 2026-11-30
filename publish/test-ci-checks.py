#!/usr/bin/env python3
"""Exercise CI policy against small, real Git repositories."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

HERE = Path(__file__).resolve().parent
CHECK = HERE / 'ci_checks.py'
UNIT = 'grade-5/science/example'
FIRST = UNIT + '/ch01-first'
SECOND = UNIT + '/ch02-second'
RIGHTS = 'I have the right to contribute this material and to share it under the license listed below.'


class PolicyTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='.ci-test-', dir=HERE)
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.git('init', '-q')
        self.manifest = {'grade': 5, 'subject': 'science', 'unit': 'Example', 'source': 'Example book',
                         'license': {'name': 'CC BY 4.0', 'url': 'https://creativecommons.org/licenses/by/4.0/'},
                         'chapters': [{'n': 1, 'slug': 'ch01-first', 'status': 'ready', 'title': 'First'},
                                      {'n': 2, 'slug': 'ch02-second', 'status': 'ready', 'title': 'Second'}]}
        self.write(UNIT + '/unit.json', json.dumps(self.manifest))
        for path in (FIRST, SECOND):
            self.write(path + '/data.js', 'window.LESSON = {"panels": []};')
            self.write(path + '/index.html', 'committed page\n')
        self.write(UNIT + '/teacher.html', 'committed teacher\n')
        self.baseline = {'version': 1,
                         'chapters': {p: {'align': True, 'qa-check': False, 'codex-review': True, 'qa': True, 'study': True} for p in (FIRST, SECOND)},
                         'units': {UNIT: {'teacher-smoke': True, 'teacher': {'matches': False, 'sha256': hashlib.sha256(b'committed teacher\n').hexdigest()}}}}
        self.write('ci-baseline.json', json.dumps(self.baseline))
        self.write('.lesson-comic-rev', 'a' * 40 + '\n')
        self.commit()
        self.base = self.git('rev-parse', 'HEAD').strip()

    def git(self, *args):
        result = subprocess.run(['git', '-c', 'user.name=CI Test', '-c', 'user.email=ci@example.test', *args], cwd=self.root, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout

    def write(self, path, content):
        target = self.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content)

    def commit(self):
        self.git('add', '.')
        self.git('commit', '-qm', 'fixture', '--no-gpg-sign')

    def command(self, *args, ok=True):
        result = subprocess.run([sys.executable, str(CHECK), '--root', str(self.root), *args], capture_output=True, text=True)
        self.assertEqual(result.returncode == 0, ok, result.stdout + result.stderr)
        return result

    def plan(self):
        return json.loads(self.command('plan', '--base', self.base).stdout)

    def test_changed_chapter_is_strict_and_sibling_keeps_base_requirements(self):
        self.write(FIRST + '/data.js', 'window.LESSON = {"panels": [], "change": true};')
        self.commit()
        chapters = self.plan()['units'][0]['chapters']
        self.assertTrue(chapters[0]['required'])
        self.assertTrue(chapters[0]['checks']['qa-check'])
        self.assertFalse(chapters[1]['required'])
        self.assertFalse(chapters[1]['checks']['qa-check'])
        self.assertTrue(chapters[1]['checks']['codex-review'])

    def test_work_chapter_change_is_strict(self):
        self.write(UNIT + '/work/ch02/maps.pins.json', '{}')
        self.commit()
        chapters = self.plan()['units'][0]['chapters']
        self.assertFalse(chapters[0]['required'])
        self.assertTrue(chapters[1]['required'])

    def test_new_chapter_cannot_bypass_checks_by_omitting_manifest_entry(self):
        self.write(UNIT + '/ch03-unlisted/data.js', 'window.LESSON = {"panels": []};')
        self.write(UNIT + '/ch03-unlisted/index.html', 'unreviewed page')
        self.commit()
        result = self.command('plan', '--base', self.base, ok=False)
        self.assertIn('ch03-unlisted', result.stderr)
        self.assertIn('missing from unit.json', result.stderr)

    def test_shared_unit_input_checks_every_chapter(self):
        self.write(UNIT + '/work/characters.json', '{}')
        self.commit()
        chapters = self.plan()['units'][0]['chapters']
        self.assertEqual([c['path'] for c in chapters], [FIRST, SECOND])

    def test_pin_bump_checks_all_units_without_regenerating_old_pages(self):
        self.write('.lesson-comic-rev', 'b' * 40 + '\n')
        self.commit()
        plan = self.plan()
        self.assertEqual(len(plan['units']), 1)
        self.assertFalse(any(c['required'] for c in plan['units'][0]['chapters']))

    def test_pr_cannot_weaken_the_base_baseline(self):
        self.baseline['chapters'][SECOND]['codex-review'] = False
        self.write('ci-baseline.json', json.dumps(self.baseline))
        self.write(UNIT + '/README.md', 'change')
        self.commit()
        sibling = self.plan()['units'][0]['chapters'][1]
        self.assertTrue(sibling['checks']['codex-review'])

    def test_missing_baseline_fails_closed(self):
        self.git('rm', 'ci-baseline.json')
        self.commit()
        missing_base = self.git('rev-parse', 'HEAD').strip()
        result = self.command('plan', '--base', missing_base, ok=False)
        self.assertIn('base commit', result.stderr)

    def test_pending_pin_fails_closed(self):
        self.write('.lesson-comic-rev', 'PENDING\n')
        result = self.command('pin', ok=False)
        self.assertIn('PENDING', result.stderr)

    def body(self, text):
        path = self.root / 'event.json'
        path.write_text(json.dumps({'pull_request': {'body': text}}))
        return str(path)

    def test_rights_checkbox_and_fields_are_required(self):
        for body in (f'- [ ] {RIGHTS}\nSource: Example book\nLicense: CC BY 4.0\n',
                     f'- [x] {RIGHTS}\nSource: <!-- fill me -->\nLicense: CC BY 4.0\n',
                     f'- [x] {RIGHTS}\nSource: Example book\nLicense:\n'):
            with self.subTest(body=body):
                self.command('rights', '--base', self.base, '--event', self.body(body), ok=False)
        self.command('rights', '--base', self.base, '--event', self.body(f'- [x] {RIGHTS}\nSource: Example book\nLicense: CC BY 4.0\n'))

    def test_new_unit_source_and_license_must_match_pr(self):
        new_unit = 'grade-5/reading/new-book'
        self.write(new_unit + '/unit.json', json.dumps({**self.manifest, 'subject': 'reading'}))
        self.commit()
        body = f'- [x] {RIGHTS}\nUnit: {new_unit}\nSource: Different book\nLicense: CC BY 4.0\n'
        result = self.command('rights', '--base', self.base, '--event', self.body(body), ok=False)
        self.assertIn('source', result.stderr)
        body = body.replace('Different book', 'Example book')
        self.command('rights', '--base', self.base, '--event', self.body(body))
        self.command('rights', '--base', self.base, '--event', self.body(body.replace('CC BY 4.0', 'MIT')), ok=False)

    def test_grandfathered_teacher_cannot_change(self):
        self.write(UNIT + '/teacher.html', 'changed teacher\n')
        self.commit()
        result = self.command('teachers', '--base', self.base, ok=False)
        self.assertIn('grandfathered teacher.html', result.stderr)

    def test_grandfathered_teacher_can_remain_unchanged(self):
        self.write(UNIT + '/README.md', 'change')
        self.commit()
        self.command('teachers', '--base', self.base)

    def test_required_mode_must_be_advertised_before_using_skill(self):
        tool = self.root / 'skill/tools/qa-check.py'
        tool.parent.mkdir(parents=True)
        tool.write_text('print("legacy checker skips")\n')
        result = self.command('skill-contract', '--skill', str(tool.parent.parent), ok=False)
        self.assertIn('--required', result.stderr)
        tool.write_text('print("usage: qa-check.py unit n --required")\n')
        self.command('skill-contract', '--skill', str(tool.parent.parent))

    def fake_skill(self):
        """Only the external tool processes are doubled; Git and CI policy stay real."""
        tools = self.root / 'skill/tools'
        tools.mkdir(parents=True)
        for name in ('align', 'codex-review'):
            (tools / (name + '.py')).write_text(
                'from pathlib import Path\nimport sys\n'
                f'sys.exit(1 if Path("fail-{name}").exists() else 0)\n')
        (tools / 'qa-check.py').write_text(
            'from pathlib import Path\nimport sys\n'
            'if "--help" in sys.argv:\n print("--required"); sys.exit(0)\n'
            'if "--required" in sys.argv and not (Path(sys.argv[1]) / "work" / ("ch%02d" % int(sys.argv[2])) / "qa-evidence.json").exists():\n'
            ' print("required evidence missing"); sys.exit(1)\n')
        (tools / 'build-page.py').write_text(
            'from pathlib import Path\nimport sys\n'
            'Path(sys.argv[sys.argv.index("--name") + 1]).write_text("committed page\\n")\n')
        (tools / 'build-teacher.py').write_text(
            'from pathlib import Path\nimport sys\n'
            '(Path(sys.argv[1]) / "teacher.html").write_text("committed teacher\\n")\n')
        for name in ('qa', 'study', 'teacher-smoke'):
            (tools / (name + '.js')).write_text(
                'const fs = require("node:fs");\n'
                f'fs.appendFileSync("browser-calls.txt", "{name}:" + process.argv[2] + "\\n");\n')
        return tools.parent

    def test_changed_legacy_chapter_requires_its_own_evidence(self):
        skill = self.fake_skill()
        self.write(FIRST + '/data.js', 'window.LESSON = {"panels": [], "change": true};')
        self.commit()
        result = self.command('check', '--base', self.base, '--skill', str(skill), ok=False)
        self.assertIn('required evidence missing', result.stdout)
        self.assertIn(FIRST + ': qa-check', result.stderr)

    def test_regenerated_page_mismatch_stops_that_chapter_browser_checks(self):
        skill = self.fake_skill()
        self.write(FIRST + '/index.html', '<script>bad()</script>')
        self.commit()
        result = self.command('check', '--base', self.base, '--skill', str(skill), ok=False)
        self.assertIn('differs from committed page', result.stdout)
        self.assertEqual((self.root / FIRST / 'index.html').read_text(), '<script>bad()</script>')
        calls = (self.root / 'browser-calls.txt').read_text()
        self.assertNotIn(FIRST, calls)
        self.assertIn(SECOND, calls)

    def test_baseline_failed_checks_run_but_do_not_block_unchanged_chapters(self):
        for checks in self.baseline['chapters'].values():
            checks['align'] = False
        self.write('ci-baseline.json', json.dumps(self.baseline))
        self.commit()
        self.base = self.git('rev-parse', 'HEAD').strip()
        skill = self.fake_skill()
        self.write(UNIT + '/README.md', 'change')
        self.write('fail-align', '')
        self.commit()
        result = self.command('check', '--base', self.base, '--skill', str(skill))
        self.assertEqual(result.stdout.count('BASELINE FAILURE'), 2)
        self.assertIn('study:', (self.root / 'browser-calls.txt').read_text())

    def test_chapter_absent_from_baseline_passes_with_all_checks(self):
        del self.baseline['chapters'][SECOND]
        self.write('ci-baseline.json', json.dumps(self.baseline))
        self.write(UNIT + '/work/ch02/qa-evidence.json', '{}')
        self.commit()
        self.base = self.git('rev-parse', 'HEAD').strip()
        skill = self.fake_skill()
        self.write(UNIT + '/README.md', 'change')
        self.commit()
        chapter = self.plan()['units'][0]['chapters'][1]
        self.assertTrue(chapter['required'])
        self.assertEqual(chapter['checks'], {'align': True, 'qa-check': True,
                                           'codex-review': True, 'qa': True, 'study': True})
        self.command('check', '--base', self.base, '--skill', str(skill))

    def test_chapter_absent_from_baseline_fails_without_required_evidence(self):
        del self.baseline['chapters'][SECOND]
        self.write('ci-baseline.json', json.dumps(self.baseline))
        self.commit()
        self.base = self.git('rev-parse', 'HEAD').strip()
        skill = self.fake_skill()
        self.write(UNIT + '/README.md', 'change')
        self.commit()
        result = self.command('check', '--base', self.base, '--skill', str(skill), ok=False)
        self.assertIn('required evidence missing', result.stdout)
        self.assertIn(SECOND + ': qa-check', result.stderr)

    def test_pin_bump_passes_with_chapter_absent_from_baseline(self):
        del self.baseline['chapters'][SECOND]
        self.write('ci-baseline.json', json.dumps(self.baseline))
        self.write(UNIT + '/work/ch02/qa-evidence.json', '{}')
        self.commit()
        self.base = self.git('rev-parse', 'HEAD').strip()
        skill = self.fake_skill()
        self.write('.lesson-comic-rev', 'b' * 40 + '\n')
        self.commit()
        chapters = self.plan()['units'][0]['chapters']
        self.assertFalse(chapters[0]['required'])
        self.assertTrue(chapters[1]['required'])
        self.command('check', '--base', self.base, '--skill', str(skill))

    def test_previously_passing_check_cannot_regress(self):
        skill = self.fake_skill()
        self.write(UNIT + '/README.md', 'change')
        self.write('fail-codex-review', '')
        self.commit()
        result = self.command('check', '--base', self.base, '--skill', str(skill), ok=False)
        self.assertIn(FIRST + ': codex-review', result.stderr)
        self.assertIn(SECOND + ': codex-review', result.stderr)

    def test_teacher_comparison_uses_temporary_unit_and_keeps_committed_file(self):
        self.baseline['units'][UNIT]['teacher'] = {'matches': True}
        self.write('ci-baseline.json', json.dumps(self.baseline))
        self.commit()
        self.base = self.git('rev-parse', 'HEAD').strip()
        skill = self.fake_skill()
        self.write(UNIT + '/teacher.html', 'hand edited teacher')
        self.commit()
        result = self.command('check', '--base', self.base, '--skill', str(skill), ok=False)
        self.assertIn('teacher.html regeneration differs', result.stdout)
        self.assertEqual((self.root / UNIT / 'teacher.html').read_text(), 'hand edited teacher')
        self.assertNotIn('teacher-smoke', (self.root / 'browser-calls.txt').read_text())


if __name__ == '__main__':
    unittest.main()
