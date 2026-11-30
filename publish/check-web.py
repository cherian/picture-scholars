#!/usr/bin/env python3
"""check-web.py [OUT_DIR] [--root SCHOOL_ROOT]

Independently validate the public output before it can be uploaded. Reads the
ready manifests, HTML, CSS, chapter data, and sitemap; never runs site scripts.
"""
import argparse
from datetime import datetime
import html
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET

from kidlib import collect_ready_units, image_refs, ref_problem, teacher_keys_in


HERE = Path(__file__).resolve().parent
CSS_URL = re.compile(r'url\(\s*(?:"([^"]*)"|\'([^\']*)\'|([^\s)]*))\s*\)', re.I)
VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'param', 'source', 'track', 'wbr'}
FORBIDDEN_FILES = {'teacher.html', 'unit.json', 'readme.md', 'gate-preview.html', 'test-gate.cjs'}
FORBIDDEN_DIRS = {'source', 'work', '_demo-v2', '.webcache'}
GITHUB = 'https://github.com/cherian/picture-scholars'
LANDING_PAGES = {'index.html', 'chapters/index.html', 'privacy/index.html', 'thanks/index.html',
                 'make-your-own/index.html', 'make-your-own/setup/index.html',
                 'make-your-own/first-chapter/index.html', 'make-your-own/contribute/index.html',
                 'takedown/index.html'}


def plain_text(value):
    """The lessons use small HTML fragments in captions and speech bubbles."""
    return ' '.join(html.unescape(re.sub(r'<[^>]*>', '', str(value))).split())


def css_refs(text):
    return [next(value for value in match.groups() if value is not None) for match in CSS_URL.finditer(text)]


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.refs, self.anchors, self.ids, self.titles = [], [], set(), []
        self.meta, self.canonicals, self.scripts, self.styles, self.stylesheets = {}, [], [], [], []
        self.stack = []
        self.header_anchors, self.footer_anchors, self.outside_footer_anchors, self.footer_text = [], [], [], []
        self.script = self.style = self.title = None
        self.chapter_depth = None
        self.chapter_text, self.chapter_blocks, self.chapter_in_main = [], 0, False
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get('id'):
            self.ids.add(attrs['id'])
        if tag == 'a' and attrs.get('name'):
            self.ids.add(attrs['name'])
        self.refs.extend(value for key, value in attrs.items() if key in ('href', 'src', 'action', 'poster') and value is not None)
        if tag == 'a' and 'href' in attrs:
            self.anchors.append(attrs['href'])
            if 'header' in self.stack:
                self.header_anchors.append(attrs['href'])
            if 'footer' in self.stack:
                self.footer_anchors.append(attrs['href'])
            else:
                self.outside_footer_anchors.append(attrs['href'])
        if attrs.get('style'):
            self.refs.extend(css_refs(attrs['style']))
        if tag == 'meta':
            key = (attrs.get('name') or attrs.get('property') or '').lower()
            self.meta.setdefault(key, []).append(attrs.get('content', ''))
            if key in ('og:image', 'og:image:url', 'og:image:secure_url', 'twitter:image'):
                self.refs.append(attrs.get('content', ''))
        if tag == 'link' and 'canonical' in attrs.get('rel', '').lower().split():
            self.canonicals.append(attrs.get('href', ''))
        if tag == 'link' and 'stylesheet' in attrs.get('rel', '').lower().split() and 'head' in self.stack:
            self.stylesheets.append(attrs.get('href', ''))
        if tag == 'script':
            self.script = {'attrs': attrs, 'text': '', 'head': 'head' in self.stack}
            self.scripts.append(self.script)
        if tag == 'style':
            self.style = []
        if tag == 'title':
            self.title = []
        if attrs.get('id') == 'chapter-text':
            self.chapter_blocks += 1
            self.chapter_in_main = 'main' in self.stack
            self.chapter_depth = len(self.stack) + 1
        if tag not in VOID:
            self.stack.append(tag)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.handle_endtag(tag)

    def handle_data(self, data):
        if 'footer' in self.stack and self.script is None and self.style is None:
            self.footer_text.append(data)
        if self.script is not None:
            self.script['text'] += data
        if self.style is not None:
            self.style.append(data)
        if self.title is not None:
            self.title.append(data)
        if self.chapter_depth is not None and self.script is None and self.style is None:
            self.chapter_text.append(data)

    def handle_endtag(self, tag):
        if tag == 'script':
            self.script = None
        if tag == 'style' and self.style is not None:
            self.styles.append(''.join(self.style))
            self.style = None
        if tag == 'title' and self.title is not None:
            self.titles.append(''.join(self.title).strip())
            self.title = None
        if tag in self.stack:
            self.stack = self.stack[:len(self.stack) - 1 - self.stack[::-1].index(tag)]
        if self.chapter_depth is not None and len(self.stack) < self.chapter_depth:
            self.chapter_depth = None


def public_path(rel):
    if rel == 'index.html':
        return '/'
    if rel.endswith('/index.html'):
        return '/' + rel[:-len('index.html')]
    return '/' + rel


def check_build(out, root):
    out, root = out.resolve(), root.resolve()
    bad = []
    stats = {'files': 0, 'bytes': 0, 'pages': 0, 'chapters': 0, 'links': 0, 'images': 0}
    if not out.is_dir():
        return [f'no such output directory: {out}'], stats
    try:
        config = json.loads((root / 'landing/site.json').read_text(encoding='utf-8'))
        site = config['site_url'].rstrip('/')
        expected_ps = {'coffee': config['coffee_url'], 'ga': config['ga_id']}
    except (OSError, ValueError, KeyError) as error:
        return [f'landing/site.json is missing or invalid: {error}'], stats
    host = urlsplit(site).netloc.lower()
    try:
        units, problems = collect_ready_units(root)
        bad.extend('source: ' + problem for problem in problems)
    except (OSError, ValueError, KeyError, TypeError) as error:
        return [f'cannot read ready manifests: {error}'], stats
    ready = {f'{unit["_rel"]}/{chapter["slug"]}/index.html': (unit, chapter)
             for unit in units for chapter in unit['_ready']}
    if not ready:
        bad.append('no ready chapters found in source manifests')
    required = LANDING_PAGES | {'404.html'}
    required.update(f'{unit["_rel"]}/index.html' for unit in units)
    required.update(ready)
    pages, documents, data, files = {}, {}, {}, []
    for full in sorted(out.rglob('*')):
        rel = full.relative_to(out).as_posix()
        if full.is_symlink():
            bad.append(f'{rel}: symlink is not allowed in the public build')
            continue
        if full.is_dir():
            if full.name.lower() in FORBIDDEN_DIRS:
                bad.append(f'forbidden directory: {rel}')
            continue
        files.append(full)
        stats['files'] += 1
        size = full.stat().st_size
        stats['bytes'] += size
        if size > 25 * 1024 * 1024:
            bad.append(f'{rel}: file exceeds the 25 MiB Pages limit ({size} bytes)')
        if full.name.lower() in FORBIDDEN_FILES:
            bad.append(f'forbidden file: {rel}')
        if full.suffix.lower() in ('.html', '.svg'):
            try:
                page = Page(full.read_text(encoding='utf-8'))
                documents[rel] = page
                if full.suffix.lower() == '.html':
                    pages[rel] = page
            except (OSError, UnicodeError) as error:
                bad.append(f'{rel}: cannot read page ({error})')
        if full.name == 'data.js':
            chapter_page = full.parent.relative_to(out).as_posix() + '/index.html'
            try:
                text = full.read_text(encoding='utf-8')
                lesson = json.loads(text[text.index('{'):text.rindex('}') + 1])
                data[chapter_page] = lesson
                keys = teacher_keys_in(text)
                if keys:
                    bad.append(f'{rel}: teacher-only data present: {", ".join(keys)}')
                for ref in image_refs(text):
                    stats['images'] += 1
                    problem = ref_problem(ref, full.parent)
                    if problem:
                        bad.append(f'{rel}: {problem}')
                    if urlsplit(ref).path.lower().endswith('.png'):
                        bad.append(f'{rel}: PNG reference remains: {ref}')
            except (OSError, ValueError, TypeError) as error:
                bad.append(f'{rel}: data.js is not parseable ({error})')
    stats['pages'], stats['chapters'] = len(pages), len(data)
    if stats['files'] >= 20000:
        bad.append(f'file count must be below 20,000 (found {stats["files"]})')
    for rel in sorted(required - pages.keys()):
        bad.append(f'missing required page: {rel}')
    for rel in sorted(ready.keys() - data.keys()):
        bad.append(f'missing ready chapter data: {rel}')
    for rel in sorted(data.keys() - ready.keys()):
        bad.append(f'unexpected chapter data: {rel}')
    for rel, lesson in data.items():
        if rel in documents:
            # These IDs are created by the existing lesson renderer from panels.
            documents[rel].ids.update(f'p{panel["n"]}' for panel in lesson.get('panels', []) if 'n' in panel)
            if lesson.get('bq', {}).get('reasons') is not None:
                documents[rel].ids.add(f'p{len(lesson.get("panels", [])) + 1}')

    def resolve(ref, origin):
        """Return a build-relative destination and fragment for a local URL."""
        parts = urlsplit(ref)
        if parts.scheme.lower() in ('http', 'https') or parts.netloc:
            if parts.netloc.lower() != host:
                return None
        elif parts.scheme:
            if parts.scheme.lower() not in ('mailto', 'tel', 'data'):
                bad.append(f'{origin}: unexpected URL scheme: {ref}')
            return None
        path = unquote(parts.path)
        if not path:
            target = out / origin
        elif path.startswith('/'):
            target = out / path.lstrip('/')
        else:
            target = (out / origin).parent / path
        target = target.resolve()
        if not target.is_relative_to(out):
            bad.append(f'{origin}: link escapes the build: {ref}')
            return None
        if path.endswith('/') or target.is_dir():
            target = target / 'index.html'
        return target.relative_to(out).as_posix(), unquote(parts.fragment)

    def check_ref(ref, origin):
        destination = resolve(ref, origin)
        if destination is None:
            return
        rel, fragment = destination
        stats['links'] += 1
        if Path(rel).name.lower() == 'teacher.html':
            bad.append(f'{origin}: link to teacher.html: {ref}')
        if not (out / rel).is_file():
            bad.append(f'{origin}: broken internal link: {ref}')
        elif fragment and rel in documents and fragment not in documents[rel].ids:
            bad.append(f'{origin}: missing fragment target: {ref}')

    descriptions = {}
    for rel, page in pages.items():
        for ref in page.refs:
            check_ref(ref, rel)
        for style in page.styles:
            for ref in css_refs(style):
                check_ref(ref, rel)
        if not any(resolve(ref, rel) == ('privacy/index.html', '') for ref in page.anchors):
            bad.append(f'{rel}: missing privacy link')
        if rel in ('index.html', 'chapters/index.html'):
            if GITHUB not in page.header_anchors:
                bad.append(f'{rel}: missing GitHub header link')
            for target in ('make-your-own/index.html', 'takedown/index.html'):
                if not any(resolve(ref, rel) == (target, '') for ref in page.anchors):
                    bad.append(f'{rel}: missing link to {public_path(target)}')
        if rel == 'takedown/index.html' and 'mailto:hello@picturescholars.com' not in page.anchors:
            bad.append(f'{rel}: missing public contact')
        if rel in LANDING_PAGES:
            credit_text = ' '.join(''.join(page.footer_text).split())
            for unit in units:
                license = unit.get('license', {})
                pieces = [unit['unit'], *[license[key] for key in ('name', 'noticeHtml', 'extraHtml') if license.get(key)]]
                if license and any(plain_text(piece) not in credit_text for piece in pieces):
                    bad.append(f'{rel}: missing manifest credit for {unit["unit"]}')
        ps_values = []
        for script in page.scripts:
            if not script['head']:
                continue
            for match in re.finditer(r'\bwindow\.PS\s*=\s*(\{.*?\})', script['text'], re.S):
                try:
                    ps_values.append(json.loads(match[1]))
                except ValueError:
                    ps_values.append(None)
        if ps_values != [expected_ps]:
            bad.append(f'{rel}: window.PS configuration is missing or differs from landing/site.json')
        analytics = [script for script in page.scripts if script['attrs'].get('id') == 'ps-analytics' and script['head']]
        if len(analytics) != 1:
            bad.append(f'{rel}: missing or duplicate ps-analytics script in head')
        else:
            snippet = analytics[0]['text']
            for token in ('location.hostname', 'picturescholars.com', 'ga_debug', 'googletagmanager.com/gtag/js', 'window.gtag'):
                if token not in snippet:
                    bad.append(f'{rel}: ps-analytics missing {token}')
            for setting in ('allow_google_signals', 'allow_ad_personalization_signals'):
                if not re.search(r'["\']?' + setting + r'["\']?\s*:\s*false\b', snippet):
                    bad.append(f'{rel}: ps-analytics must set {setting}:false')
        if rel not in ready:
            continue
        unit, chapter = ready[rel]
        if GITHUB not in page.footer_anchors:
            bad.append(f'{rel}: missing GitHub footer link')
        if GITHUB in page.outside_footer_anchors:
            bad.append(f'{rel}: GitHub link must appear only in the chapter footer')
        if len(page.titles) != 1 or not page.titles[0] or unit['unit'] not in page.titles[0]:
            bad.append(f'{rel}: chapter title is missing or does not include its book')
        values = page.meta.get('description', [])
        if len(values) != 1 or not values[0].strip() or len(values[0]) >= 160:
            bad.append(f'{rel}: chapter description must be non-empty and under 160 characters')
        else:
            description = ' '.join(values[0].split()).casefold()
            if description in descriptions:
                bad.append(f'{rel}: duplicate description also used in {descriptions[description]}')
            descriptions[description] = rel
        canonical = site + public_path(rel)
        if page.canonicals != [canonical]:
            bad.append(f'{rel}: canonical must be {canonical}')
        gate_scripts = [script for script in page.scripts if script['head'] and
                        resolve(script['attrs'].get('src', ''), rel) == ('gate.js', '') and
                        'defer' in script['attrs']]
        if len(gate_scripts) != 1:
            bad.append(f'{rel}: expected one deferred gate.js script in head')
        if not any(resolve(ref, rel) == ('gate.css', '') for ref in page.stylesheets):
            bad.append(f'{rel}: missing gate.css stylesheet in head')
        resources = []
        for script in page.scripts:
            if script['attrs'].get('type') == 'application/ld+json':
                try:
                    value = json.loads(script['text'])
                    resources.extend(value if isinstance(value, list) else [value])
                except ValueError as error:
                    bad.append(f'{rel}: invalid JSON-LD ({error})')
        resources = [value for value in resources if isinstance(value, dict) and value.get('@type') == 'LearningResource']
        if len(resources) != 1:
            bad.append(f'{rel}: expected one JSON-LD LearningResource')
        else:
            resource = resources[0]
            grade = f'Grade {unit["grade"]}'
            if resource.get('educationalLevel') != grade or resource.get('isAccessibleForFree') is not True:
                bad.append(f'{rel}: LearningResource must be {grade} and freely accessible')
            book = resource.get('isPartOf', {})
            if not isinstance(book, dict) or book.get('name') != unit['unit']:
                bad.append(f'{rel}: LearningResource must name its book in isPartOf')
        if page.chapter_blocks != 1 or not page.chapter_in_main:
            bad.append(f'{rel}: expected one chapter-text block inside main')
        if rel in data:
            crawlable = ' '.join(' '.join(page.chapter_text).split())
            for panel in data[rel].get('panels', []):
                pieces = [panel.get('caption', '')] + [bubble.get('text', '') for bubble in panel.get('bubbles', [])]
                if any(plain_text(piece) and plain_text(piece) not in crawlable for piece in pieces):
                    bad.append(f'{rel}: crawlable text omits caption or bubble in panel {panel.get("n", "?")}')
    for full in files:
        if full.suffix.lower() == '.css':
            rel = full.relative_to(out).as_posix()
            for ref in css_refs(full.read_text(encoding='utf-8')):
                check_ref(ref, rel)

    library = pages.get('chapters/index.html')
    if library:
        linked = set()
        for ref in library.anchors:
            destination = resolve(ref, 'chapters/index.html')
            if destination and re.match(r'grade-[^/]+/[^/]+/[^/]+/[^/]+/index\.html$', destination[0]):
                linked.add(destination[0])
        for rel in sorted(ready.keys() - linked):
            bad.append(f'chapters/index.html: missing ready chapter: {rel}')
        for rel in sorted(linked - ready.keys()):
            bad.append(f'chapters/index.html: unexpected chapter: {rel}')
    thanks = pages.get('thanks/index.html')
    if thanks and not any('noindex' in value.lower().split(',') for value in thanks.meta.get('robots', [])):
        bad.append('thanks/index.html: missing noindex robots meta')

    for rel, page in sorted(pages.items()):
        if rel in ('thanks/index.html', '404.html'):
            continue
        if len(page.meta.get('description', [])) != 1 or not page.meta['description'][0].strip():
            bad.append(f'{rel}: expected one non-empty meta description')
        if not page.meta.get('og:image') or not page.meta.get('og:title'):
            bad.append(f'{rel}: missing Open Graph title or image')
    if not (out / 'llms.txt').is_file():
        bad.append('llms.txt: missing')
    else:
        llms = ' '.join((out / 'llms.txt').read_text(encoding='utf-8').split())
        for unit in units:
            license = unit.get('license', {})
            pieces = [unit['unit'], *[license[key] for key in ('name', 'noticeHtml', 'extraHtml') if license.get(key)]]
            if license and any(plain_text(piece) not in llms for piece in pieces):
                bad.append(f'llms.txt: missing manifest credit for {unit["unit"]}')
    for card in sorted(out.rglob('social.jpg')):
        if card.stat().st_size > 300_000:
            bad.append(f'{card.relative_to(out)}: social card over 300 KB (WhatsApp may drop the preview)')

    expected_urls = {site + public_path(rel) for rel in pages if rel not in ('thanks/index.html', '404.html')}
    try:
        sitemap = ET.parse(out / 'sitemap.xml').getroot()
        entries = sitemap.findall('{*}url')
        urls = []
        for entry in entries:
            url = entry.findtext('{*}loc', '')
            urls.append(url)
            lastmod = entry.findtext('{*}lastmod', '')
            try:
                datetime.fromisoformat(lastmod.replace('Z', '+00:00'))
            except ValueError:
                bad.append(f'sitemap.xml: missing or invalid lastmod for {url}')
        if len(urls) != len(set(urls)):
            bad.append('sitemap.xml: duplicate page URL')
        for url in sorted(expected_urls - set(urls)):
            bad.append(f'sitemap.xml: missing built page: {url}')
        for url in sorted(set(urls) - expected_urls):
            bad.append(f'sitemap.xml: unexpected page: {url}')
    except (OSError, ET.ParseError) as error:
        bad.append(f'sitemap.xml: cannot parse sitemap ({error})')
    return sorted(set(bad)), stats


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('out', nargs='?', type=Path, default=HERE / 'web')
    parser.add_argument('--root', type=Path, default=HERE.parent)
    args = parser.parse_args()
    problems, stats = check_build(args.out, args.root)
    summary = (f'{stats["chapters"]} chapters, {stats["pages"]} HTML pages, {stats["links"]} internal references, '
               f'{stats["images"]} data images; {stats["files"]} files, {stats["bytes"]:,} bytes '
               f'({stats["bytes"] / (1024 * 1024):.2f} MiB)')
    if problems:
        print('CHECK FAILED:')
        for problem in problems:
            print(' -', problem)
        print(summary)
        return 1
    print('ok:', summary)
    return 0


if __name__ == '__main__':
    sys.exit(main())
