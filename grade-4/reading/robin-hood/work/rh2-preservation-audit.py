#!/usr/bin/env python3
"""Read-only final lane audit; writes only the two audit reports beside this file.

Run after the final Ch14/15 ready commits:
  python3 -I grade-4/reading/robin-hood/work/rh2-preservation-audit.py

No build, browser, image-lifecycle, ready, staging, or commit command is invoked.
"""
from collections import Counter
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys


WORK = Path(__file__).resolve().parent
UNIT = WORK.parent
ROOT = UNIT.parents[2]
EXPECTED_ROOT = Path('/private/tmp/codex-lanes/school-e8b52337/rh2')
EXPECTED_BRANCH = 'codex/robin-hood-11-15/rh2'
NEW_CHAPTERS = {
    11: ('ch11-queen-eleanor', 42),
    12: ('ch12-kings-tournament', 57),
    13: ('ch13-tinker', 40),
    14: ('ch14-sir-richard', 40),
    15: ('ch15-bishop-dined', 32),
}


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    if ROOT != EXPECTED_ROOT:
        sys.exit('Refusing to run outside the authorized rh2 lane; no report written.')
    record = {
        'audited_at_utc': datetime.now(timezone.utc).isoformat(timespec='seconds'),
        'checks': [], 'commands': [], 'findings': [],
        'limitations': [
            'Snapshot after final chapter commits; parent still owns final Git-status confirmation.',
            'No content/browser gates, generators, lifecycle mutations, readiness or commit commands run.',
            'Root-index scope is checked by exact comparison, without rerunning its generator.',
        ],
    }

    def git(*args):
        result = subprocess.run(['git', *args], cwd=ROOT, capture_output=True)
        record['commands'].append({'command': ['git', *args], 'exit_code': result.returncode})
        if result.returncode:
            raise RuntimeError('Git command failed: ' + ' '.join(args) + ': ' + result.stderr.decode().strip())
        return result.stdout

    def check(name, passed, details, impact=3):
        record['checks'].append({'name': name, 'pass': bool(passed), 'details': details})
        if not passed:
            record['findings'].append({'check': name, 'likelihood': 5, 'impact': impact, 'details': details})

    try:
        branch = git('branch', '--show-current').decode().strip()
        if branch != EXPECTED_BRANCH:
            sys.exit('Refusing to run on a different branch; no report written.')
        record['branch'] = branch
        record['head_start'] = git('rev-parse', 'HEAD').decode().strip()
        baseline = json.loads((WORK / 'rh2-baseline.json').read_text())
        base = record['baseline_commit'] = baseline['commit']
        unit_rel = UNIT.relative_to(ROOT).as_posix()

        data_hashes = []
        for name, expected in baseline['files'].items():
            actual = sha256(UNIT / name)
            data_hashes.append({'path': unit_rel + '/' + name, 'expected_sha256': expected,
                                'actual_sha256': actual, 'pass': actual == expected})
        record['data_js'] = data_hashes
        check('Ch1–10 data.js hashes', len(data_hashes) == 10 and all(x['pass'] for x in data_hashes),
              {'checked': len(data_hashes), 'mismatches': [x['path'] for x in data_hashes if not x['pass']]}, 4)

        protected_dirs = [unit_rel + '/' + str(Path(p).parent) for p in baseline['files']
                          if int(Path(p).parts[0][2:4]) <= 9]
        entries = git('ls-tree', '-r', '-z', base, '--', *protected_dirs).split(b'\0')
        baseline_blobs = {}
        for entry in filter(None, entries):
            meta, path = entry.split(b'\t', 1)
            mode, kind, oid = meta.split()
            if kind != b'blob':
                raise RuntimeError('Protected chapter contains a non-blob entry: ' + path.decode())
            baseline_blobs[path.decode()] = {'mode': mode.decode(), 'oid': oid.decode()}
        current_paths = set(filter(None, git('ls-files', '-z', '--', *protected_dirs).decode().split('\0')))
        mismatches = []
        for name, entry in baseline_blobs.items():
            path = ROOT / name
            if not path.is_file() or path.is_symlink():
                mismatches.append(name)
                continue
            contents = path.read_bytes()
            blob = hashlib.sha1(b'blob ' + str(len(contents)).encode() + b'\0' + contents).hexdigest()
            if blob != entry['oid']:
                mismatches.append(name)
        protected_diff = git('diff', '--name-status', base, '--', *protected_dirs).decode()
        protected = {'tracked_files': len(baseline_blobs), 'byte_mismatches': mismatches,
                     'tracked_path_sets_equal': set(baseline_blobs) == current_paths,
                     'missing_paths': sorted(set(baseline_blobs) - current_paths),
                     'extra_paths': sorted(current_paths - set(baseline_blobs)),
                     'git_diff': protected_diff,
                     'per_chapter_counts': {d: sum(p.startswith(d + '/') for p in baseline_blobs)
                                            for d in protected_dirs}}
        record['chapters_1_to_9'] = protected
        check('Ch1–9 tracked bytes and path sets', not mismatches and not protected_diff
              and protected['tracked_path_sets_equal'], protected, 4)

        ch10 = unit_rel + '/ch10-beggar'
        ch10_changes = git('diff', '--name-only', base, '--', ch10).decode().splitlines()
        old = git('show', base + ':' + ch10 + '/index.html')
        old_next = b'  <p class="next" id="next"><a href="../../../../index.html#reading">Back to Reading</a></p>'
        new_next = ('  <p class="next" id="next"><a href="../ch11-queen-eleanor/index.html">'
                    'Next: Chapter 11 · How Robin Hood Came Before Queen Eleanor</a></p>').encode()
        exact_next = old.count(old_next) == 1 and old.replace(old_next, new_next) == (ROOT / ch10 / 'index.html').read_bytes()
        check('Ch10 exact Next-only difference', ch10_changes == [ch10 + '/index.html'] and exact_next,
              {'changed_paths': ch10_changes, 'exact_replacement': exact_next,
               'before': old_next.decode().strip(), 'after': new_next.decode().strip()}, 4)

        expected_chars = (WORK / 'rh2-characters-sha256.txt').read_text().strip().split()[0]
        actual_chars = sha256(WORK / 'characters.json')
        check('Frozen shared characters', actual_chars == expected_chars,
              {'expected_sha256': expected_chars, 'actual_sha256': actual_chars}, 4)

        changed = git('diff', '--name-only', base, '--').decode().splitlines()
        violations = [p for p in changed if not (p.startswith(unit_rel + '/') or p == 'index.html')]
        record['tracked_changed_paths'] = changed
        check('Owned tracked change scope', not violations,
              {'checked_paths': len(changed), 'violations': violations}, 4)

        pdf = unit_rel + '/CC_RobinHood_Reader.pdf'
        pdf_tracked = bool(git('ls-files', '--', pdf).strip())
        pdf_history = git('log', '--format=%H', '--name-only', base + '..HEAD', '--', pdf).decode().strip()
        check('Standalone Reader PDF excluded', not pdf_tracked and pdf not in changed and not pdf_history,
              {'tracked': pdf_tracked, 'changed_since_baseline': pdf in changed,
               'lane_history_changes': pdf_history}, 4)

        manifest = json.loads((UNIT / 'unit.json').read_text())
        chapters = {c['n']: c for c in manifest['chapters']}
        image_counts = []
        record['accepted_image_sha256'] = {}
        for n, (slug, expected_count) in NEW_CHAPTERS.items():
            chapter = UNIT / slug
            lesson_text = (chapter / 'data.js').read_text()
            lesson = json.loads(re.fullmatch(r'\s*window\.LESSON\s*=\s*(\{.*\})\s*;\s*', lesson_text, re.S).group(1))
            panel_names = [p['img'] for p in lesson['panels']]
            expected_slugs = {Path(p).stem for p in panel_names}
            lifecycle = json.loads((WORK / ('ch%02d' % n) / 'images.json').read_text())
            states = dict(Counter(e.get('status') for e in lifecycle.values()))
            bad_entries = {s: e for s, e in lifecycle.items() if e.get('status') not in ('accepted', 'deframed')
                           or e.get('provider') != 'codex' or not isinstance(e.get('tries'), int) or e['tries'] < 1}
            actual_pngs = {p.name for p in chapter.glob('*.png')}
            tracked = set(filter(None, git('ls-files', '-z', '--', unit_rel + '/' + slug).decode().split('\0')))
            missing_tracked = [name for name in [*panel_names, 'data.js', 'index.html']
                               if unit_rel + '/' + slug + '/' + name not in tracked]
            bad_pngs = []
            for name in panel_names:
                path = chapter / name
                if not path.is_file() or path.read_bytes()[:8] != b'\x89PNG\r\n\x1a\n':
                    bad_pngs.append(name)
                else:
                    record['accepted_image_sha256'][slug + '/' + name] = sha256(path)
            row = {'chapter': n, 'slug': slug, 'expected_panels': expected_count, 'panels': len(panel_names),
                   'lifecycle_entries': len(lifecycle), 'states': states,
                   'redos': sum(max(0, e.get('tries', 0) - 1) for e in lifecycle.values()),
                   'lifecycle_slugs_match_panels': set(lifecycle) == expected_slugs,
                   'png_names_match_panels': actual_pngs == set(panel_names),
                   'bad_lifecycle_entries': bad_entries, 'bad_or_missing_pngs': bad_pngs,
                   'missing_tracked_files': missing_tracked, 'manifest_status': chapters[n]['status'],
                   'cover_is_accepted_panel': chapters[n].get('cover') in panel_names}
            image_counts.append(row)
            passed = (len(panel_names) == len(set(panel_names)) == len(lifecycle) == expected_count
                      and row['lifecycle_slugs_match_panels'] and row['png_names_match_panels']
                      and not bad_entries and not bad_pngs and not missing_tracked
                      and row['manifest_status'] == 'ready' and row['cover_is_accepted_panel'])
            check('Ch%d accepted images and lifecycle' % n, passed, row, 3)
        record['new_chapter_images'] = image_counts

        root_old = git('show', base + ':index.html').decode()
        root_new = (ROOT / 'index.html').read_text()
        rh_pattern = r'<details class="unit" open><summary><b>Robin Hood</b>.*?</details>'
        sub_pattern = r'<p class="sub">.*?</p>'
        old_rh, new_rh = [re.search(rh_pattern, text, re.S).group() for text in (root_old, root_new)]
        old_sub, new_sub = [re.search(sub_pattern, text, re.S).group() for text in (root_old, root_new)]
        only_scope = root_old.replace(old_rh, 'RH_BLOCK').replace(old_sub, 'READY_COUNT') == root_new.replace(new_rh, 'RH_BLOCK').replace(new_sub, 'READY_COUNT')
        old_items = re.findall(r'<li\b.*?</li>', old_rh, re.S)
        new_items = re.findall(r'<li\b.*?</li>', new_rh, re.S)
        counts_pattern = r'(\d+) of (\d+) chapters ready across (\d+) unit'
        old_counts, new_counts = [tuple(map(int, re.search(counts_pattern, text).groups())) for text in (old_sub, new_sub)]
        all_new_ready = all('class="ready"' in item for item in new_items)
        counts_ok = new_counts == (old_counts[0] + 5, old_counts[1] + 5, old_counts[2])
        root_details = {'only_robin_hood_block_and_overall_count_changed': only_scope,
                        'original_ten_entries_unchanged': len(old_items) == 10 and new_items[:10] == old_items,
                        'robin_hood_entries': len(new_items), 'all_entries_ready': all_new_ready,
                        'before_overall_counts': old_counts, 'after_overall_counts': new_counts,
                        'counts_match_five_added_ready_chapters': counts_ok}
        check('Root-index generated scope', only_scope and root_details['original_ten_entries_unchanged']
              and len(new_items) == 15 and all_new_ready and counts_ok, root_details, 3)

        record['status_snapshot'] = git('status', '--short').decode()
        record['head_end'] = git('rev-parse', 'HEAD').decode().strip()
        check('Stable final-commit snapshot', record['head_start'] == record['head_end'],
              {'head_start': record['head_start'], 'head_end': record['head_end']}, 3)
    except Exception as error:
        check('Audit execution', False, {'error': str(error)}, 3)

    record['status'] = 'PASS' if not record['findings'] else 'FAIL'
    (WORK / 'rh2-preservation-audit.json').write_text(json.dumps(record, ensure_ascii=False, indent=2) + '\n')
    lines = ['# Lane rh2 preservation audit', '', 'Status: ' + record['status'] + '.', '',
             'Time: ' + record['audited_at_utc'] + '.',
             'Baseline: `' + record.get('baseline_commit', 'unavailable') + '`.',
             'HEAD: `' + record.get('head_start', 'unavailable') + '` → `' + record.get('head_end', 'unavailable') + '`.', '',
             '| Check | Result |', '| --- | --- |']
    lines += ['| ' + item['name'] + ' | ' + ('PASS' if item['pass'] else 'FAIL') + ' |' for item in record['checks']]
    if record.get('new_chapter_images'):
        lines += ['', '| Chapter | Accepted/deframed PNGs | Redos |', '| --- | ---: | ---: |']
        for row in record['new_chapter_images']:
            accepted = row['states'].get('accepted', 0) + row['states'].get('deframed', 0)
            lines.append('| ' + str(row['chapter']) + ' | ' + str(accepted) + ' | ' + str(row['redos']) + ' |')
    if record['findings']:
        lines += ['', 'Findings:']
        lines += ['- L%d/I%d %s: %s' % (f['likelihood'], f['impact'], f['check'], json.dumps(f['details'], ensure_ascii=False)) for f in record['findings']]
    else:
        lines += ['', 'No findings. All command exits, tracked path sets, blob/hash comparisons, lifecycle counts and accepted PNG hashes are recorded in `rh2-preservation-audit.json`.']
    lines += ['', 'Reproduce: `python3 -I grade-4/reading/robin-hood/work/rh2-preservation-audit.py`.', '',
              'Commands used: read-only `git branch`, `rev-parse`, `ls-tree`, `ls-files`, `diff`, `show`, `log`, `status`; Python JSON, byte and hash comparisons. No build, browser, image-lifecycle, ready, staging or commit command ran.', '']
    lines += ['- ' + item for item in record['limitations']]
    (WORK / 'rh2-preservation-audit.md').write_text('\n'.join(lines) + '\n')
    print('PRESERVATION AUDIT ' + record['status'] + ': ' + str(len(record['checks'])) + ' checks; ' + str(len(record['findings'])) + ' findings.')
    return 0 if record['status'] == 'PASS' else 1


if __name__ == '__main__':
    sys.exit(main())
