#!/usr/bin/env python3
"""make_read.py <unit-dir>  (run AFTER extract.py, BEFORE tg_extract.py)
  work/chNN/read.txt = the chapter's text with spaces intact (pdftotext -layout), one paragraph per line, '[p. N]' markers (printed pages). For reading/quoting.
  work/chNN/sr.txt   = the same text WITHOUT page furniture (footers, page numbers, running heads), lines kept, so align.py's word checks see real
                       words (pdftotext -raw glues them: "unhappyanniversaryofmylanding") and sentences that cross a page break match. Illustration
                       captions (all-caps lines) stay: they are book text, and a sentence split by one needs an align exception.
  extract.py's raw text is kept as work/chNN/sr.raw.txt."""
import json, os, re, subprocess, sys, zipfile
U = sys.argv[1]; M = json.load(open(os.path.join(U, 'unit.json')))
z = zipfile.ZipFile(os.path.join(U, M['zip'])); pdf = os.path.join(U, 'work', '.cache', 'reader-layout.pdf')
if not os.path.exists(pdf): open(pdf, 'wb').write(z.read(M['pdfs']['reader']))
HEADS = '|'.join(re.escape(h) for h in ['THE LIFE AND STRANGE ADVENTURES OF ROBINSON CRUSOE'] + [c['title'].upper() for c in M['chapters']])
for c in M['chapters']:
    a, b = c['readerPages']; out = []; srl = []
    wdir = os.path.join(U, 'work', 'ch%02d' % c['n']); raw = os.path.join(wdir, 'sr.txt')
    if os.path.exists(raw) and not os.path.exists(os.path.join(wdir, 'sr.raw.txt')): os.rename(raw, os.path.join(wdir, 'sr.raw.txt'))
    for p in range(a, b + 1):
        t = subprocess.run(['pdftotext', '-layout', '-f', str(p), '-l', str(p), pdf, '-'], capture_output=True, text=True).stdout
        out.append(f'\n[p. {p - 14}]\n')
        lines = []
        for ln in t.split('\n'):
            s = ln.strip()
            if re.match(r'RobinsCRUSOE', s) or re.fullmatch(r'\d+', s) or re.fullmatch(r'(\d+\s+)?(' + HEADS + r')(\s+\d+)?', s) or re.fullmatch(r'C\s*H\s*A\s*P\s*T\s*E\s*R\s*\d+', s):
                lines.append(''); continue                    # footer, page number, running head, chapter heading
            lines.append(re.sub(r'\s{2,}', ' ', s))
        txt = '\n'.join(lines); srl.append(re.sub(r'(\w)-\n(\w)', r'\1\2', '\n'.join(x for x in lines if x)))
        txt = re.sub(r'(\w)-\n(\w)', r'\1\2', txt)          # re-join hyphenated words
        paras = [re.sub(r'\s+', ' ', x).strip() for x in re.split(r'\n\s*\n', txt)]
        out.append('\n'.join(x for x in paras if x))
    open(os.path.join(U, 'work', 'ch%02d' % c['n'], 'read.txt'), 'w').write('\n'.join(out).strip() + '\n')
    open(raw, 'w').write('\n'.join(srl).strip() + '\n' + 'Printed pages: ' + ' '.join(str(p - 14) for p in range(a, b + 1)) + '\n')   # the page numbers, so page citations like (p. 70) pass the number check
    print(c['n'], 'ok')
