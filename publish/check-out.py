#!/usr/bin/env python3
"""check-out.py [OUT_DIR]  (default: publish/out)
Independent checker for the kid build. Exits 1 on any problem:
  - every literal local href/src (real HTML parse) resolves inside the build; folder links need an index.html
  - redirects (location.replace + meta refresh) resolve, agree, and point at a real subject
  - no teacher-only data (probes/listenFor/commonWrong) inside any data.js; build has a home page and >= 1 chapter
  - every image a data.js names is a plain filename that exists next to it
  - chapters in a named book have that book's badge and a tab title prefixed with its name
  - no public coffee gate assets or Google Analytics/gtag snippets
  - nothing but index.html / data.js / images / School.html / the build marker; no teacher.html, README.md,
    unit.json, work/, source/, _demo-v2/; no link to teacher.html; no file: links except the launcher's target
(Deliberately does not grep for the word "teacher": chapter text may use it.)"""
import html, json, os, re, sys
from html.parser import HTMLParser
from urllib.parse import unquote
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kidlib import BOOKS, image_refs, ref_problem, teacher_keys_in

out = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out'))
LAUNCHER_TARGET = 'file:///Users/Shared/School/index.html'    # the only file: URL allowed, and only inside School.html
FORBID_FILES = {'teacher.html', 'readme.md', 'unit.json', 'gate.js', 'gate.css'}
FORBID_DIRS = {'work', 'source', '_demo-v2'}
OK_EXT = ('.html', '.png', '.svg', '.jpg', '.jpeg', '.webp', '.gif')
GA_SNIPPET = re.compile(r'googletagmanager\.com|google-analytics\.com|\bgtag\s*(?:\(|=)|\bdataLayer\s*=', re.I)
bad, stats = [], dict(html=0, links=0, imgs=0, data=0)

class Refs(HTMLParser):
    def __init__(self):
        super().__init__(); self.refs = []; self.titles = []; self.badges = []
        self.in_title = self.in_badge = False
    def handle_starttag(self, tag, attrs):
        self.refs += [v for k, v in attrs if k in ('href', 'src', 'action', 'poster') and v is not None]
        if tag == 'title': self.titles.append(''); self.in_title = True
        if tag == 'div' and {'eyebrow', 'book-badge'} <= set((dict(attrs).get('class') or '').split()):
            self.badges.append(''); self.in_badge = True
    def handle_data(self, data):
        if self.in_title: self.titles[-1] += data
        if self.in_badge: self.badges[-1] += data
    def handle_endtag(self, tag):
        if tag == 'title': self.in_title = False
        if tag == 'div': self.in_badge = False

if not os.path.isdir(out): sys.exit(f'no such dir: {out}')
index_text = open(os.path.join(out, 'index.html'), encoding='utf-8').read() if os.path.isfile(os.path.join(out, 'index.html')) else ''
if not index_text: bad.append('missing index.html (nothing to publish)')
subjects = set(re.findall(r'data-s="([^"]+)"', index_text))

def check_link(page_rel, page_dir, ref, what='link'):
    if not ref or ref.startswith('#'): return
    if re.search(r'(?:^|/)gate\.(?:js|css)(?:[?#]|$)', unquote(ref), re.I):
        bad.append(f'{page_rel}: public coffee gate in {what}: {ref}')
    if ref.lower().startswith(('http:', 'https:', 'mailto:')): return
    if ref.lower().startswith('file:'):
        if not (page_rel == 'School.html' and ref == LAUNCHER_TARGET): bad.append(f'{page_rel}: {what} to a file: URL outside the build: {ref}')
        return
    if re.match(r'^[a-z][a-z0-9+.-]*:', ref, re.I): bad.append(f'{page_rel}: unexpected URL scheme in {what}: {ref}'); return
    path, _, frag = unquote(ref).partition('#'); path = path.split('?')[0]; stats['links'] += 1
    if os.path.basename(path).lower() == 'teacher.html': bad.append(f'{page_rel}: {what} to teacher.html')
    tgt = os.path.normpath(os.path.join(page_dir, path)) if path else os.path.join(out, page_rel)
    if os.path.isdir(tgt): tgt = os.path.join(tgt, 'index.html')
    if not os.path.isfile(tgt): bad.append(f'{page_rel}: broken {what} {ref}'); return
    if not tgt.startswith(out + os.sep): bad.append(f'{page_rel}: {what} escapes the build: {ref}'); return
    if frag and tgt == os.path.join(out, 'index.html') and frag not in subjects: bad.append(f'{page_rel}: {what} {ref} names an unknown subject #{frag}')

for dp, dns, fns in os.walk(out):
    for d in dns:
        if d.lower() in FORBID_DIRS: bad.append(f'forbidden dir: {os.path.relpath(os.path.join(dp, d), out)}')
    for f in fns:
        full, rel = os.path.join(dp, f), os.path.relpath(os.path.join(dp, f), out)
        if f.lower() in FORBID_FILES: bad.append(f'forbidden file: {rel}'); continue
        if f == '.kid-build' and dp == out: continue
        if f.lower().endswith(('.html', '.svg', '.js', '.css')):
            if GA_SNIPPET.search(open(full, encoding='utf-8').read()):
                bad.append(f'{rel}: Google Analytics/gtag snippet is not allowed in the kid build')
        if f == 'data.js':
            try: refs = image_refs(open(full, encoding='utf-8').read())
            except ValueError as e: bad.append(f'{rel}: data.js not parseable ({e})'); continue
            tk = teacher_keys_in(open(full, encoding='utf-8').read())
            if tk: bad.append(f'{rel}: teacher-only data present: {", ".join(tk)}')
            stats['data'] += 1
            for r in refs:
                stats['imgs'] += 1; why = ref_problem(r, dp)
                if why: bad.append(f'{rel}: {why}')
        elif not f.lower().endswith(OK_EXT): bad.append(f'unexpected file in build: {rel}')
        if f.lower().endswith('.html'):
            stats['html'] += 1; text = open(full, encoding='utf-8').read(); p = Refs(); p.feed(text)
            for ref in p.refs: check_link(rel, dp, ref)
            unit = os.path.basename(os.path.dirname(dp))
            if f == 'index.html' and 'data.js' in fns and unit in BOOKS:
                book = unit.replace('-', ' ').title(); emblem = BOOKS[unit][2]
                badge_prefix = f'{emblem} {book.upper()} · Chapter '
                if len(p.badges) != 1 or not re.fullmatch(re.escape(badge_prefix) + r'\d+', p.badges[0].strip()):
                    bad.append(f'{rel}: missing or incorrect {book} book badge')
                if len(p.titles) != 1 or not p.titles[0].startswith(book + ' · '):
                    bad.append(f'{rel}: tab title must start with {book} · ')
            js = [json.loads(m) for m in re.findall(r'location\.replace\(("(?:[^"\\]|\\.)*")\)', text)]
            meta = [html.unescape(m) for m in re.findall(r'http-equiv="refresh"\s+content="[^"]*?url=([^"]*)"', text)]
            if js or meta:
                if len(js) != 1 or len(meta) != 1 or js[0] != meta[0]: bad.append(f'{rel}: redirect targets disagree (js={js}, meta={meta})')
                for t in set(js + meta): check_link(rel, dp, t, 'redirect')

if not stats['data']: bad.append('no chapter (data.js) found in the build')
if bad:
    print('CHECK FAILED:'); [print(' -', b) for b in sorted(set(bad))]; sys.exit(1)
print(f"ok: {stats['html']} html files, {stats['links']} local links, {stats['imgs']} data.js images, no forbidden files")
