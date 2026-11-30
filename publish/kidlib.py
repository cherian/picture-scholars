"""Shared ready-chapter selection, book identities, edits, and data.js checks."""
import glob, html, json, os, re

BOOKS = {   # unit directory: (light colour, dark colour, emblem)
    'robin-hood': ('#286341', '#8fc99e', '🏹'),
    'robinson-crusoe': ('#245f87', '#8bbfe0', '⛵'),
}

def inject_book(text, book, chapter):
    """Brand a copied chapter; reject changed templates before the build wipes out/."""
    colour, dark_colour, emblem = BOOKS[book]
    name = book.replace('-', ' ').title()
    eyebrow = f'<span class="here" aria-current="page">Chapter {chapter}</span></nav>'   # the breadcrumb's last item (it replaced the old Chapter-N eyebrow)
    titles = list(re.finditer(r'<title>([^<]*)</title>', text))
    for label, count in (('title', len(titles)), ('eyebrow', text.count(eyebrow)), ('</head>', text.count('</head>'))):
        if count != 1: raise ValueError(f'book identity: expected exactly one {label}, found {count}')
    title = titles[0]
    text = text[:title.start()] + f'<title>{html.escape(name)} · {title[1]}</title>' + text[title.end():]
    badge = f'<div class="eyebrow book-badge">{emblem} {html.escape(name.upper())} · Chapter {chapter}</div>'
    text = text.replace(eyebrow, eyebrow + '\n    ' + badge, 1)
    style = (f'<style id="book-identity">\n:root{{--book-colour:{colour}}}\n'
             f'@media (prefers-color-scheme: dark){{:root:not([data-theme="light"]){{--book-colour:{dark_colour}}}}}\n'
             f':root[data-theme="dark"]{{--book-colour:{dark_colour}}}\n'
             'header.hero{border-top:8px solid var(--book-colour)}\n'
             'nav.here{border-left:6px solid var(--book-colour)}\n'
             '.eyebrow.book-badge{display:inline-block;max-width:100%;padding:10px 16px;border:2px solid currentColor;'
             'border-radius:12px;color:var(--book-colour);font-size:18px;font-weight:700;line-height:1.5;letter-spacing:.06em}\n'
             '</style>\n')
    return text.replace('</head>', style + '</head>', 1)

PLAIN = re.compile(r'^[A-Za-z0-9._-]+$')        # chapters do img.src = <value>, so '#', '?', '%', spaces would break the URL
IMG_EXT = r'(?:png|svg|jpe?g|webp|gif)'
LOOKS_LIKE_IMAGE = re.compile(r'^\S+\.' + IMG_EXT + r'(?:[?#]\S*)?$', re.I)

def image_refs(text):
    """data.js is `window.LESSON = {json};`. Parse it (so quoting/escaping can't hide a ref) and return every
    value under an 'img' key, plus any whitespace-free string that looks like an image file."""
    data = json.loads(text[text.index('{'): text.rindex('}') + 1])
    refs = set()
    def walk(v, key=None):
        if isinstance(v, dict):
            for k, x in v.items(): walk(x, k)
        elif isinstance(v, list):
            for x in v: walk(x, key)
        elif isinstance(v, str) and (key == 'img' or LOOKS_LIKE_IMAGE.match(v)): refs.add(v)
    walk(data)
    return sorted(refs)

def ref_problem(ref, chapter_dir):
    """None if ref is a plain filename that exists in chapter_dir, else a short reason."""
    import os
    if not PLAIN.match(ref): return f'not a plain filename: {ref!r}'
    if not os.path.isfile(os.path.join(chapter_dir, ref)): return f'missing image {ref}'
    return None

TEACHER_KEYS = {'probes', 'listenFor', 'commonWrong'}   # grown-up oral-quiz data; only teacher.html uses it, never the chapter page

def strip_teacher_keys(text):
    """Return data.js text with teacher-only top-level keys removed (prefix/suffix around the JSON object kept)."""
    i, j = text.index('{'), text.rindex('}')
    data = json.loads(text[i:j + 1])
    for k in TEACHER_KEYS: data.pop(k, None)
    return text[:i] + json.dumps(data, ensure_ascii=False, indent=1) + text[j + 1:]

def teacher_keys_in(text):
    """Teacher-only key names that appear anywhere in the parsed data.js."""
    data = json.loads(text[text.index('{'): text.rindex('}') + 1]); found = set()
    def walk(v):
        if isinstance(v, dict):
            for k, x in v.items():
                if k in TEACHER_KEYS: found.add(k)
                walk(x)
        elif isinstance(v, list):
            for x in v: walk(x)
    walk(data); return sorted(found)


def collect_ready_units(root):
    """Return (units, problems) without writing files.

    Units have the original manifest fields plus _dir, _rel, _book and _ready.
    Named-book chapters also have their validated, branded _html. Paths stay
    strings so both builders can use the same ready selection and diagnostics.
    """
    root = os.fspath(root)
    problems, units = [], []
    for uj in sorted(glob.glob(os.path.join(root, 'grade-*', '*', '*', 'unit.json'))):
        with open(uj, encoding='utf-8') as f: U = json.load(f)
        d = os.path.dirname(uj)
        U['_dir'], U['_rel'], U['_book'] = d, os.path.relpath(d, root), os.path.basename(d)
        U['_ready'] = [c for c in U['chapters'] if c['status'] == 'ready']
        if U['_ready']: units.append(U)
        for c in U['_ready']:
            cd, tag = os.path.join(d, c['slug']), f'{U["_rel"]}/{c["slug"]}'
            for need in ('index.html', 'data.js', c.get('cover')):
                if not need or not os.path.isfile(os.path.join(cd, need)): problems.append(f'{tag}: missing {need or "cover (none set in unit.json)"}')
            page = os.path.join(cd, 'index.html')
            if U['_book'] in BOOKS and os.path.isfile(page):
                try:
                    with open(page, encoding='utf-8') as f: c['_html'] = inject_book(f.read(), U['_book'], c['n'])
                except ValueError as e: problems.append(f'{tag}: {e}')
            dj = os.path.join(cd, 'data.js')
            if os.path.isfile(dj):
                try:
                    with open(dj, encoding='utf-8') as f: refs = image_refs(f.read())
                except ValueError as e: problems.append(f'{tag}: data.js is not parseable ({e})'); refs = []
                for ref in refs + ([c['cover']] if c.get('cover') else []):
                    why = ref_problem(ref, cd)
                    if why: problems.append(f'{tag}: {why}')
    return units, problems
