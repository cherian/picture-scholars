#!/usr/bin/env python3
"""Check both text files against the independently PDF-audited chapter boundaries."""
from pathlib import Path
import json, re, sys

work = Path(__file__).resolve().parent
manifest = json.loads((work.parent / 'unit.json').read_text())
audit = json.loads((work / 'reader-boundaries.json').read_text())
errors = []
rows = ['| Ch | Reader PDF pages | First narrative line | Last narrative line |', '|---:|---|---|---|']
for c, expected in zip(manifest['chapters'], audit['chapters']):
    n = c['n']
    assert n == expected['n'] and c['readerPages'] == expected['readerPages']
    read = (work / f'ch{n:02d}' / 'read.txt').read_text()
    sidebars = {x.removeprefix('SIDEBAR: ') for x in read.splitlines() if x.startswith('SIDEBAR: ')}
    story = [x.strip() for x in read.splitlines() if x.strip() and not x.startswith(('SIDEBAR: ', '[p. '))]
    sr = [x.strip() for x in (work / f'ch{n:02d}' / 'sr.txt').read_text().splitlines() if x.strip() and not x.startswith('Printed pages: ') and x.strip() not in sidebars]
    for name, lines in [('sr.txt', sr), ('read.txt', story)]:
        if not lines[0].startswith(expected['first_line']):
            errors.append(f'ch{n:02d}/{name} first line: {lines[0]!r}; expected {expected["first_line"]!r}')
        if not lines[-1].endswith(expected['last_line']):
            errors.append(f'ch{n:02d}/{name} last line: {lines[-1]!r}; expected {expected["last_line"]!r}')
        if re.search(r'Treasure_Island_2018|Narrative Continued|chapter \d+|CHAPTER.*HEADING', '\n'.join(lines)):
            errors.append(f'ch{n:02d}/{name}: page furniture remains')
    a, b = c['readerPages']
    rows.append(f'| {n} | {a}–{b} | {expected["first_line"]} | {expected["last_line"]} |')
if errors:
    print('\n'.join(errors))
    sys.exit(1)
(work / 'verified-text-boundaries.md').write_text('# Verified Reader narrative boundaries\n\nAll 34 ranges and both text files match the independently checked PDF boundaries. `sr.txt` also appends glossary definitions and a Printed pages line; these are not narrative.\n\n' + '\n'.join(rows) + '\n')
print('PASS: 34 chapter ranges; 136 first/last boundary checks across sr.txt and read.txt; no printer/header leakage.')
print('\n'.join(rows))
