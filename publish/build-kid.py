#!/usr/bin/env python3
"""build-kid.py [--root SCHOOL_ROOT] [--out OUT_DIR]

Builds a kid-only copy of the school comics into publish/out/ (rebuilt from scratch every run):
  index.html      kid home page: pick a subject, then a book (if needed), then a chapter
  School.html     one-time Desktop launcher (redirects to the shared folder on her Mac)
  <unit path>/    each READY chapter folder, plus a tiny index.html that sends the chapter's
                  "back" link to the kid home page with the right book or subject open
Never copies teacher.html, README.md, unit.json, work/, source/, or anything not-ready.
Exits 1 (and leaves any previous out/ untouched) if a ready chapter is missing a file/image
or its book identity cannot be added to the chapter template."""
import html, json, os, re, shutil, sys
from urllib.parse import quote
from kidlib import BOOKS, collect_ready_units, strip_teacher_keys

HERE = os.path.dirname(os.path.abspath(__file__))
SHARED_INDEX = 'file:///Users/Shared/School/index.html'   # where push.sh puts the kid site on her Mac
MARKER = '.kid-build'                                     # proves a dir is ours before we delete it
KEEP_EXT = ('.png', '.svg', '.jpg', '.jpeg', '.webp', '.gif')   # chapter copy allowlist: index.html, data.js and images only

args = sys.argv[1:]
def opt(name, default):
    return os.path.abspath(os.path.expanduser(args[args.index(name) + 1])) if name in args else default
root, out = opt('--root', os.path.dirname(HERE)), opt('--out', os.path.join(HERE, 'out'))

esc = lambda s: html.escape(str(s), quote=True)
url = lambda p: quote(p, safe='/')

# ---------- collect ready chapters ----------
units, problems = collect_ready_units(root)
if problems:
    print('BUILD FAILED, nothing written:'); [print(' -', p) for p in problems]; sys.exit(1)
if not units: print('BUILD FAILED: no ready chapters found under', root); sys.exit(1)

by = {}
for U in units: by.setdefault(U['subject'].lower(), []).append(U)
for s, subject_units in by.items():
    for U in subject_units: U['_pane'] = s + '/' + U['_book'] if len(subject_units) > 1 else s

# ---------- safe wipe of out/ ----------
if root == out or root.startswith(out + os.sep): sys.exit(f'refusing: out dir {out} contains the source root')
if os.path.exists(out):
    if os.listdir(out) and not os.path.exists(os.path.join(out, MARKER)): sys.exit(f'refusing to wipe {out}: not a previous kid build (no {MARKER})')
    shutil.rmtree(out)
os.makedirs(out); open(os.path.join(out, MARKER), 'w').write('kid build\n')

# ---------- copy chapters + unit redirects ----------
def redirect(to, label):
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>{esc(label)}</title><meta http-equiv="refresh" content="0; url={esc(to)}"><script>location.replace({json.dumps(to)})</script></head>'
            f'<body><p><a href="{esc(to)}">Go to School</a></p></body></html>')
def write(rel, text):
    p = os.path.join(out, rel); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w', encoding='utf-8').write(text)

for U in units:
    depth = len(U['_rel'].split(os.sep))
    write(os.path.join(U['_rel'], 'index.html'), redirect('../' * depth + 'index.html#' + url(U['_pane']), 'School'))
    for c in U['_ready']:
        skipped = []
        def keep(d, names):
            drop = [n for n in names if n.startswith('.') or os.path.isdir(os.path.join(d, n))
                    or not (n in ('index.html', 'data.js') or n.lower().endswith(KEEP_EXT))]
            skipped.extend(n for n in drop if not n.startswith('.')); return drop
        shutil.copytree(os.path.join(U['_dir'], c['slug']), os.path.join(out, U['_rel'], c['slug']), ignore=keep)
        if '_html' in c: write(os.path.join(U['_rel'], c['slug'], 'index.html'), c['_html'])
        ih = os.path.join(out, U['_rel'], c['slug'], 'index.html')
        page = re.sub(r'[ \t]*<p class="credit" id="support"[^\n]*\n', '', open(ih, encoding='utf-8').read())   # the coffee line is for parents on the public site, not the kid copy
        open(ih, 'w', encoding='utf-8').write(page)
        dj = os.path.join(out, U['_rel'], c['slug'], 'data.js')
        clean = strip_teacher_keys(open(dj, encoding='utf-8').read())   # no answer-key data in the kid copy (read BEFORE reopening for write)
        open(dj, 'w', encoding='utf-8').write(clean)
        if skipped: print(f'  note: {U["_rel"]}/{c["slug"]}: not copied (not on the allowlist): {", ".join(sorted(skipped))}')
write('School.html', redirect(SHARED_INDEX, 'School'))

# ---------- kid home page ----------
def book_style(U):
    colour, dark_colour, _ = BOOKS.get(U['_book'], ('var(--gold)', 'var(--gold)', ''))
    return f'--book-light:{colour};--book-dark:{dark_colour}'

def book_heading(U):
    emblem = BOOKS.get(U['_book'], ('', '', ''))[2]
    return (f'<span class="emblem" aria-hidden="true">{emblem}</span> ' if emblem else '') + esc(U['unit'])

def chapter_cards(U, shelved):
    cards = ''
    for c in U['_ready']:
        label = f'{U.get("sectionWord", "Chapter")} {c["n"]}'
        if not shelved: label = U['unit'] + ' · ' + label
        cards += (f'<a class="card" href="{url(U["_rel"])}/{url(c["slug"])}/index.html"><img src="{url(U["_rel"])}/{url(c["slug"])}/{url(c["cover"])}" alt="">'
                  f'<div><b>{esc(label)}</b><h3>{esc(c["title"])}</h3></div></a>')
    return cards

subj_btns = subj_secs = ''
for s in sorted(by):
    first = by[s][0]['_ready'][0]; fu = by[s][0]
    subj_btns += (f'<a class="subj" href="#{esc(quote(s))}" data-s="{esc(s)}"><img src="{url(fu["_rel"])}/{url(first["slug"])}/{url(first["cover"])}" alt="">'
                  f'<span>{esc(s.title())}</span></a>')
    shelved = len(by[s]) > 1
    cards, book_panes = '', ''
    for U in by[s]:
        if not shelved:
            cards += chapter_cards(U, False)
            continue
        first = U['_ready'][0]
        numbers = [c['n'] for c in U['_ready']]
        chapter_range = f'Chapters {min(numbers)}–{max(numbers)}' if len(numbers) > 1 else f'Chapter {numbers[0]}'
        cards += (f'<a class="card book-card book" style="{book_style(U)}" href="#{url(U["_pane"])}">'
                  f'<img src="{url(U["_rel"])}/{url(first["slug"])}/{url(first["cover"])}" alt="">'
                  f'<div><h3>{book_heading(U)}</h3><p>{chapter_range}</p></div></a>')
        book_panes += (f'<section class="pane book" id="p-{esc(U["_pane"])}" data-s="{esc(U["_pane"])}" style="{book_style(U)}" hidden>'
                       f'<a class="back" href="#{url(s)}">&larr; All {esc(s.title())} books</a><h2>{book_heading(U)}</h2>'
                       f'<div class="cards">{chapter_cards(U, True)}</div></section>')
    subj_secs += (f'<section class="pane" id="p-{esc(s)}" data-s="{esc(s)}" hidden><a class="back" href="#">&larr; All subjects</a><h2>{esc(s.title())}</h2>'
                  f'<div class="cards{" books" if shelved else ""}">{cards}</div></section>' + book_panes)
credits = ''.join(f'<p>{n}</p>' for n in dict.fromkeys(U['license']['noticeHtml'] + ((' ' + U['license']['extraHtml']) if U['license'].get('extraHtml') else '') for U in units))   # identical notices print once

CSS = """:root{--bg:#f8f3e8;--paper:#fffdf8;--ink:#2a2520;--muted:#6b6358;--line:#e3d9c6;--red:#8c2f1f;--gold:#a97c1f;--blue:#2f4f6f;--shadow:0 6px 24px rgba(60,40,10,.12)}
@media (prefers-color-scheme: dark){:root{--bg:#1c1915;--paper:#26221c;--ink:#efe8da;--muted:#b4aa97;--line:#3b352b;--red:#e08a76;--gold:#d9a846;--blue:#8fb2d6;--shadow:0 6px 24px rgba(0,0,0,.4)}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font-family:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,serif;font-size:22px;line-height:1.5}
.wrap{max-width:980px;margin:0 auto;padding:0 18px 60px}header{padding:40px 0 10px;text-align:center}h1{font-size:clamp(38px,8vw,64px);line-height:1.1;margin:0}
.sub{color:var(--muted);margin:8px 0 0}h2{font-size:clamp(30px,6vw,44px);margin:10px 0 18px}
.subjects,.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:20px;margin:26px 0}
.subj,.card{display:block;text-decoration:none;color:inherit;background:var(--paper);border:3px solid var(--gold);border-radius:18px;overflow:hidden;box-shadow:var(--shadow)}
.subj:active,.card:active{transform:scale(.98)}.subj img,.card img{display:block;width:100%;aspect-ratio:16/9;object-fit:cover}
.subj span{display:block;padding:12px 16px 16px;font-size:34px;font-weight:700;text-align:center;color:var(--red)}
.card div{padding:12px 18px 18px}.card b{display:block;font:700 13px/1.3 system-ui,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:var(--red)}.card h3{margin:6px 0 0;font-size:27px;line-height:1.2}
.book{--book-colour:var(--book-light)}
@media (prefers-color-scheme: dark){.book{--book-colour:var(--book-dark)}}
.books{grid-template-columns:repeat(auto-fit,minmax(270px,1fr))}.book-card,.book .card{border-color:var(--book-colour);border-width:6px}
.book h2,.book .card b,.book-card h3{color:var(--book-colour)}.book-card h3{font-size:34px}.book-card .emblem{display:block;font-size:44px;margin-bottom:8px}.book-card p{margin:12px 0 0;color:var(--muted)}
.back{display:inline-block;margin-top:24px;padding:12px 22px;border:2px solid var(--blue);border-radius:999px;color:var(--blue);font:700 20px system-ui,sans-serif;text-decoration:none}
.credit{font-size:14px;color:var(--muted);line-height:1.5;margin-top:50px}.credit a{color:var(--blue)}.credit p{margin:0 0 8px}"""
JS = """<script>
(function(){var panes=[].slice.call(document.querySelectorAll('.pane')),home=document.getElementById('home');
function show(){var s=decodeURIComponent(location.hash.slice(1)),hit=false;
panes.forEach(function(p){var on=p.getAttribute('data-s')===s;p.hidden=!on;hit=hit||on;});home.hidden=hit;window.scrollTo(0,0);}
window.addEventListener('hashchange',show);show();})();
</script>"""
write('index.html',
      f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>My School</title><style>{CSS}</style></head><body>'
      f'<div class="wrap"><div id="home"><header><h1>My School</h1><p class="sub">Pick a subject</p></header><div class="subjects">{subj_btns}</div></div>{subj_secs}'
      f'<div class="credit">{credits}</div></div>{JS}</body></html>')

n = sum(len(U['_ready']) for U in units)
print(f'built {n} chapter(s) in {len(by)} subject(s) -> {out}')
