#!/usr/bin/env python3
"""Build the public site from ready manifests and landing/ (no source edits).

Usage: build-web.py [--root ROOT] [--out OUT] [--cache CACHE]
Requires cwebp and Pillow. Cached WebP files use source SHA256 + encoder settings.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import hashlib
import html
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import posixpath
import re
import shutil
import subprocess
import sys
import tempfile
from urllib.parse import quote, urlsplit, urlunsplit
from xml.etree import ElementTree as ET

from PIL import Image, ImageDraw, ImageFont, ImageOps
from kidlib import collect_ready_units, strip_teacher_keys

HERE = Path(__file__).resolve().parent
MARKER = '.web-build'
QUALITY, METHOD = 80, 6
IMAGE_EXTS = {'.png', '.svg', '.jpg', '.jpeg', '.webp', '.gif'}
ESC = lambda value: html.escape(str(value), quote=True)
GITHUB = 'https://github.com/cherian/picture-scholars'
LANDING_PAGES = [('index.html', '/', 'Home'), ('library.html', '/chapters/', 'All chapters'),
                 ('privacy.html', '/privacy/', 'Privacy'), ('thanks.html', '/thanks/', 'Thanks'),
                 ('make-your-own/index.html', '/make-your-own/', 'Make your own'),
                 ('make-your-own/setup/index.html', '/make-your-own/setup/', 'Setup'),
                 ('make-your-own/first-chapter/index.html', '/make-your-own/first-chapter/', 'Build your first chapter'),
                 ('make-your-own/contribute/index.html', '/make-your-own/contribute/', 'Contribute'),
                 ('takedown/index.html', '/takedown/', 'Report a concern')]


def plain(value):
    return ' '.join(html.unescape(re.sub(r'<[^>]*>', '', str(value))).split())


def trim(value, length=155):
    value = plain(value)
    if len(value) <= length:
        return value
    return value[:length - 1].rsplit(' ', 1)[0].rstrip('.,;:') + '…'


def read_lesson(path):
    text = strip_teacher_keys(path.read_text())
    return json.loads(text[text.index('{'):text.rindex('}') + 1])


def rewrite_data(value):
    if isinstance(value, dict):
        return {k: rewrite_data(v) for k, v in value.items()}
    if isinstance(value, list):
        return [rewrite_data(v) for v in value]
    if isinstance(value, str) and re.fullmatch(r'[A-Za-z0-9._-]+\.png', value, re.I):
        return value[:-4] + '.webp'
    return value


def public_ref(ref, source, unit=None):
    parts = urlsplit(html.unescape(ref))
    if parts.scheme or parts.netloc or ref.startswith('data:'):
        return ref
    path = posixpath.normpath(posixpath.join(posixpath.dirname('/' + source), parts.path)) if parts.path else '/' + source
    if parts.path.endswith('/') and not path.endswith('/'):
        path += '/'
    if unit and path == '/index.html':
        return '/chapters/#' + unit
    paths = {'/landing/index.html': '/', '/landing/library.html': '/chapters/',
             '/landing/thanks.html': '/thanks/', '/landing/privacy.html': '/privacy/'}
    path = paths.get(path, path)
    if path.startswith('/landing/'):
        path = path[len('/landing'):]
    if path.endswith('/index.html'):
        path = path[:-len('index.html')]
    if path.lower().endswith('.png'):
        path = path[:-4] + '.webp'
    return urlunsplit(('', '', path, parts.query, parts.fragment))


def rewrite_css(text, source, unit=None):
    def replace(match):
        ref = match[2].strip()
        return 'url(' + match[1] + public_ref(ref, source, unit) + match[1] + ')'
    return re.sub(r'url\(\s*([\'\"]?)(.*?)\1\s*\)', replace, text, flags=re.I)


class Relocate(HTMLParser):
    """Rewrite real markup attributes, leaving the lesson's JavaScript untouched."""
    def __init__(self, source, unit=None):
        super().__init__(convert_charrefs=False)
        self.source, self.unit, self.parts, self.in_style = source, unit, [], False

    def handle_starttag(self, tag, attrs):
        raw = self.get_starttag_text()
        def attr(match):
            key, q, value = match[1], match[2], match[3]
            if key.lower() in ('href', 'src', 'poster', 'action'):
                value = public_ref(value, self.source, self.unit)
            elif key.lower() == 'style':
                value = rewrite_css(value, self.source, self.unit)
            return key + '=' + q + value + q
        raw = re.sub(r'\b(href|src|poster|action|style)\s*=\s*([\'\"])(.*?)\2', attr, raw, flags=re.I | re.S)
        self.parts.append(raw)
        if tag == 'style':
            self.in_style = True

    handle_startendtag = handle_starttag

    def handle_endtag(self, tag):
        self.parts.append('</' + tag + '>')
        if tag == 'style':
            self.in_style = False

    def handle_data(self, data):
        self.parts.append(rewrite_css(data, self.source, self.unit) if self.in_style else data)

    def handle_entityref(self, name): self.parts.append('&' + name + ';')
    def handle_charref(self, name): self.parts.append('&#' + name + ';')
    def handle_decl(self, decl): self.parts.append('<!' + decl + '>')
    def handle_comment(self, data): self.parts.append('<!--' + data + '-->')


def relocate(text, source, unit=None):
    parser = Relocate(source, unit)
    parser.feed(text)
    return ''.join(parser.parts)


def counts(text, units):
    numbers = {u['_book']: len(u['_ready']) for u in units}
    numbers['chapters'] = sum(numbers.values())
    def replace(m):
        if m[2] not in numbers:
            raise ValueError('unknown landing chapter count: ' + m[2])
        return m[1] + str(numbers[m[2]]) + m[3]
    text = re.sub(r'(<span\b[^>]*data-count=[\'\"]([^\'\"]+)[\'\"][^>]*>).*?(</span>)', replace, text, flags=re.S)
    # Title/description attributes cannot contain count spans.
    text = re.sub(r'(<title>)(.*?)(</title>)', lambda m: m[1] + re.sub(r'\b\d+(?= chapters\b)', str(numbers['chapters']), m[2]) + m[3], text, flags=re.S)
    text = re.sub(r'(<meta\b[^>]*name="description"[^>]*content=")(.*?)(")', lambda m: m[1] + re.sub(r'\b\d+(?= chapters\b| are free\b)', str(numbers['chapters']), m[2]) + m[3], text)
    return text


def grade_label(units):
    grades = sorted({str(unit['grade']) for unit in units}, key=lambda grade: (not grade.isdigit(), int(grade) if grade.isdigit() else grade))
    return ('Grade ' if len(grades) == 1 else 'Grades ') + ', '.join(grades)


def source_credits(units):
    """Keep each book's attribution and any guide exclusions with its license."""
    credits = ['<details class="credit"><summary>Book sources and licenses</summary>']
    for unit in units:
        license = unit.get('license', {})
        source = unit['unit'] + (' · ' + unit['publisher'] if unit.get('publisher') else '')
        credits.append('<p><b>' + ESC(source) + '</b>' +
                       (' · ' + ESC(license['name']) if license.get('name') else '') + '</p>')
        for key in ('noticeHtml', 'extraHtml'):
            if license.get(key):
                credits.append('<p>' + license[key] + '</p>')
    return '\n'.join(credits) + '\n</details>'


def library(template, units):
    by_slug = {u['_book']: u for u in units}
    seen = set()
    def section(match):
        block = match[0]
        slug_match = re.search(r'\bid="([^"]+)"', block)
        slug = slug_match[1] if slug_match else ''
        if slug not in by_slug:
            return ''
        seen.add(slug)
        unit = by_slug[slug]
        links = ''.join(f'<li><a href="/{quote(unit["_rel"])}/{quote(c["slug"])}/"><span class="n">{c["n"]}</span>{ESC(c["title"])}</a></li>' for c in unit['_ready'])
        block, changed = re.subn(r'<ol\b[^>]*>.*?</ol>', '<ol>' + links + '</ol>', block, count=1, flags=re.S)
        if changed != 1:
            raise ValueError('library template has no chapter list for ' + slug)
        return block
    text = re.sub(r'<section\b[^>]*class="shelfbook"[^>]*>.*?</section>', section, template, flags=re.S)
    if seen != set(by_slug):
        raise ValueError('library template missing book sections: ' + ', '.join(sorted(set(by_slug) - seen)))
    jump = '<nav class="jump" aria-label="Books">' + ''.join(f'<a href="#{ESC(u["_book"])}">{ESC(u["unit"])}</a>' for u in units) + '</nav>'
    text = re.sub(r'<nav\b[^>]*class="jump"[^>]*>.*?</nav>', lambda _: jump, text, count=1, flags=re.S)
    return counts(text, units)


def analytics(config):
    settings = json.dumps({'coffee': config['coffee_url'], 'ga': config['ga_id']}, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')
    return '<script>window.PS=' + settings + '</script>\n' + '''<script id="ps-analytics">
(function(){
  if(location.hostname!=="picturescholars.com" && !new URLSearchParams(location.search).has("ga_debug")) return;
  window.dataLayer=window.dataLayer||[];
  window.gtag=function(){window.dataLayer.push(arguments);};
  gtag('js',new Date());
  gtag('config',window.PS.ga,{allow_google_signals:false,allow_ad_personalization_signals:false});
  var s=document.createElement('script');s.async=true;
  s.src='https://www.googletagmanager.com/gtag/js?id='+encodeURIComponent(window.PS.ga);
  document.head.appendChild(s);
})();
</script>\n'''


def common(text, route, config, noindex=False):
    canonical = config['site_url'].rstrip('/') + route
    text = re.sub(r'<link\b(?=[^>]*\brel=[\'\"]canonical[\'\"])[^>]*>', '', text, flags=re.I)
    extra = (f'<link rel="canonical" href="{ESC(canonical)}">\n'
             '<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n'
             '<link rel="icon" href="/favicon.ico" sizes="32x32">\n'
             '<link rel="apple-touch-icon" href="/apple-touch-icon.png">\n' + analytics(config))
    if noindex:
        text = re.sub(r'<meta\b(?=[^>]*name=[\'\"]robots[\'\"])[^>]*>', '', text, flags=re.I)
        extra += '<meta name="robots" content="noindex,follow">\n'
    if text.count('</head>') != 1:
        raise ValueError(route + ': expected one </head>')
    text = text.replace('</head>', extra + '</head>', 1)
    text = text.replace('href="https://buymeacoffee.com/"', 'href="' + ESC(config['coffee_url']) + '"')
    if not re.search(r'href=[\'\"]/privacy/[\'\"]', text):
        privacy = '<p class="credit"><a href="/privacy/">Privacy</a></p>'
        text = text.replace('</footer>', privacy + '</footer>', 1) if '</footer>' in text else text.replace('</body>', '<footer class="wrap">' + privacy + '</footer></body>', 1)
    return text


def description(unit, chapter, data):
    summary = chapter.get('summary') or chapter.get('description') or data.get('summary') or data.get('meta', {}).get('summary') or data.get('bq', {}).get('summary')
    if not summary:
        summary = ' '.join(p.get('caption', '') for p in data['panels'][:3])
    # The prefix makes even repeated first-panel captions unique across books.
    return trim(f'{unit["unit"]}, Chapter {chapter["n"]}: {summary or chapter["title"]}')


def social_tags(title, desc, url, image, alt, og_type='website'):
    tags = ''
    for key, val in [('og:type', og_type), ('og:site_name', 'Picture Scholars'), ('og:title', title),
                     ('og:description', desc), ('og:url', url), ('og:image', image), ('og:image:type', 'image/jpeg'),
                     ('og:image:width', '1200'), ('og:image:height', '630'), ('og:image:alt', alt)]:
        tags += f'<meta property="{key}" content="{ESC(val)}">\n'
    for key, val in [('twitter:card', 'summary_large_image'), ('twitter:title', title), ('twitter:description', desc), ('twitter:image', image)]:
        tags += f'<meta name="{key}" content="{ESC(val)}">\n'
    return tags


def json_ld(data):
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False).replace('<', '\\u003c') + '</script>\n'


def crumbs(base, items):
    return {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i, 'name': name, 'item': base + route} for i, (name, route) in enumerate(items, 1)]}


def page_head(text, route, config, image, modified, ld_extra=None, desc=None):
    """Description, social card and WebPage JSON-LD for pages that do not already carry them."""
    base = config['site_url'].rstrip('/')
    title = html.unescape(re.search(r'<title>(.*?)</title>', text, flags=re.S)[1].strip())
    found = re.search(r'<meta\b[^>]*name="description"[^>]*content="([^"]*)"', text)
    if found:
        desc = html.unescape(found[1])
        tags = ''
    else:
        tags = f'<meta name="description" content="{ESC(desc)}">\n'
    tags += social_tags(title, desc, base + route, image, title)
    page = {'@context': 'https://schema.org', '@type': 'WebPage', '@id': base + route + '#page', 'url': base + route,
            'name': title, 'description': desc, 'dateModified': modified, 'inLanguage': 'en',
            'isPartOf': {'@id': base + '/#website'}}
    page.update(ld_extra or {})
    tags += json_ld(page)
    return text.replace('</head>', tags + '</head>', 1)


def chapter_page(unit, chapter, data, config, modified):
    source = Path(unit['_dir']) / chapter['slug'] / 'index.html'
    route = '/' + unit['_rel'] + '/' + chapter['slug'] + '/'
    title = f'{unit["unit"]}, Chapter {chapter["n"]}: {chapter["title"]}'
    desc = description(unit, chapter, data)
    text = chapter.get('_html', source.read_text())
    text = relocate(text, source.relative_to(Path(unit['_dir']).parents[2]).as_posix(), unit['_book'])
    text = text.replace('>My School</a>', '>All chapters</a>')
    text = re.sub(r'<title>.*?</title>', '<title>' + ESC(title) + '</title>', text, count=1, flags=re.S)
    text = re.sub(r'<meta\b(?=[^>]*name=[\'\"]description[\'\"])[^>]*>', '', text, flags=re.I)
    base = config['site_url'].rstrip('/')
    ld = {'@context': 'https://schema.org', '@type': 'LearningResource', 'name': title,
          'description': desc, 'url': base + route, 'educationalLevel': grade_label([unit]),
          'isAccessibleForFree': True, 'learningResourceType': 'Comic lesson',
          'inLanguage': 'en', 'dateModified': modified,
          'isPartOf': {'@type': 'Book', 'name': unit['unit'], 'url': base + '/' + unit['_rel'] + '/'},
          'image': base + route + 'social.jpg',
          'breadcrumb': crumbs(base, [('Home', '/'), ('All chapters', '/chapters/'), (unit['unit'], '/' + unit['_rel'] + '/'), (f'Chapter {chapter["n"]}', route)])}
    tags = f'<meta name="description" content="{ESC(desc)}">\n'
    tags += social_tags(title, desc, base + route, base + route + 'social.jpg', title, 'article')
    tags += json_ld(ld)
    tags += '<link rel="stylesheet" href="/gate.css">\n<script src="/gate.js" defer></script>\n'
    text = text.replace('</head>', tags + '</head>', 1)
    transcript = '<section id="chapter-text" aria-label="Chapter text">\n'
    for panel in data['panels']:
        transcript += '<p>' + ESC(plain(panel.get('caption', ''))) + '</p>\n'
        for bubble in panel.get('bubbles', []):
            transcript += '<p>' + ESC(plain(bubble.get('who', ''))) + ': ' + ESC(plain(bubble.get('text', ''))) + '</p>\n'
    transcript += '</section>\n'
    text, count = re.subn(r'(<main\b[^>]*>)', lambda m: m[1] + transcript, text, count=1)
    if count != 1:
        raise ValueError(route + ': expected <main> for crawlable chapter text')
    # Keep readable fallback if the existing renderer fails or JavaScript is disabled.
    cleanup = '<script>if(document.querySelector("main > section.panel")){document.getElementById("chapter-text").remove();}</script>\n'
    text = text.replace('</body>', cleanup + '</body>', 1)
    links = ('<nav class="ps-chapter-links" aria-label="Site">'
             '<a href="/make-your-own/">Make your own</a><span aria-hidden="true">·</span>'
             f'<a href="{GITHUB}">GitHub</a><span aria-hidden="true">·</span>'
             '<a href="/takedown/">Report a concern</a><span aria-hidden="true">·</span>'
             '<a href="/privacy/">Privacy</a></nav>')
    text = text.replace('</footer>', links + '</footer>', 1) if '</footer>' in text else text.replace('</body>', '<footer class="wrap">' + links + '</footer></body>', 1)
    return common(text, route, config)


def convert_webp(source, dest, cache, encoder, width=None):
    settings = f'cwebp-q{QUALITY}-m{METHOD}' + (f'-resize{width}' if width else '')
    digest = hashlib.sha256(source.read_bytes() + settings.encode()).hexdigest()
    cached = cache / (digest + '.webp')
    hit = cached.is_file()
    if not hit:
        fd, temp = tempfile.mkstemp(suffix='.webp', dir=cache)
        os.close(fd)
        try:
            resize = ['-resize', str(width), '0'] if width else []
            subprocess.run([encoder, '-quiet', '-q', str(QUALITY), '-m', str(METHOD), *resize, str(source), '-o', temp], check=True)
            os.replace(temp, cached)
        finally:
            if os.path.exists(temp): os.unlink(temp)
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(cached, dest)
    return hit


def save_card(image, dest, limit=250_000):
    # WhatsApp drops preview images much over ~300 KB, so step quality down until the card fits.
    for quality in (86, 80, 74, 68, 62, 56):
        image.save(dest, quality=quality, optimize=True, progressive=True)
        if dest.stat().st_size <= limit: return
    raise ValueError(f'{dest}: social card still over {limit} bytes')


def social(source, dest):
    with Image.open(source) as image:
        save_card(ImageOps.fit(image.convert('RGB'), (1200, 630), method=Image.Resampling.LANCZOS), dest)


IOWAN = Path('/System/Library/Fonts/Supplemental/Iowan Old Style.ttc')


def card_font(size, face):
    # Iowan Old Style is the site's serif; faces: 0 Roman, 1 Bold, 2 Italic.
    if IOWAN.is_file(): return ImageFont.truetype(str(IOWAN), size, index=face)
    return ImageFont.truetype('/System/Library/Fonts/Supplemental/Georgia Bold.ttf' if face == 1 else '/System/Library/Fonts/Supplemental/Georgia.ttf', size)


def fit_text(draw, text, face, size, width):
    while size > 20 and draw.textlength(text, font=card_font(size, face)) > width: size -= 2
    return card_font(size, face)


def brand_card(sources, dest, title, line, small):
    """1200x630 card: chapter art in vertical strips behind a parchment plate.
    The plate sits inside the centre 630 px so square crops (WhatsApp, iMessage small) keep the words."""
    card = Image.new('RGB', (1200, 630), '#f8f3e8')
    edges = [round(i * 1200 / len(sources)) for i in range(len(sources) + 1)]
    for n, source in enumerate(sources):
        with Image.open(source) as image:
            w = edges[n + 1] - edges[n]
            card.paste(ImageOps.fit(image.convert('RGB'), (w, 630), method=Image.Resampling.LANCZOS), (edges[n], 0))
    draw = ImageDraw.Draw(card)
    for x in edges[1:-1]: draw.rectangle((x - 2, 0, x + 1, 630), fill='#f8f3e8')
    x0, x1 = 300, 900
    inner = x1 - x0 - 100
    # Long book names wrap onto two lines rather than shrinking below a phone-thumbnail size.
    lines, title_font = [title], fit_text(draw, title, 1, 76, inner)
    if title_font.size < 60:
        title_font = card_font(76, 1)
        words = title.split()
        splits = [(' '.join(words[:i]), ' '.join(words[i:])) for i in range(1, len(words))]
        lines = list(min(splits, key=lambda pair: max(draw.textlength(t, font=title_font) for t in pair))) if splits else [title]
        title_font = fit_text(draw, max(lines, key=lambda t: draw.textlength(t, font=title_font)), 1, 64, inner)
    step = title_font.size * 1.1
    height = 330 + step * (len(lines) - 1)
    y0 = round((630 - height) / 2); y1 = round(y0 + height)
    shadow = Image.new('L', (1200, 630), 0)
    ImageDraw.Draw(shadow).rectangle((x0, y0 + 10, x1, y1 + 14), fill=150)
    from PIL import ImageFilter
    card.paste(Image.new('RGB', (1200, 630), '#2a1a0c'), (0, 0), shadow.filter(ImageFilter.GaussianBlur(16)))
    card.paste(Image.new('RGB', (x1 - x0, y1 - y0), '#f8f3e8'), (x0, y0))
    draw.rectangle((x0 + 12, y0 + 12, x1 - 12, y1 - 12), outline='#8c2f1f', width=3)
    draw.rectangle((x0 + 19, y0 + 19, x1 - 19, y1 - 19), outline='#a97c1f', width=1)
    centre = (x0 + x1) / 2
    draw.text((centre, y0 + 70), small.upper(), font=card_font(25, 1), fill='#835f15', anchor='mm')
    y = y0 + 150
    for text in lines:
        draw.text((centre, y), text, font=title_font, fill='#8c2f1f', anchor='mm'); y += step
    y += -step + 58
    draw.line((centre - 44, y, centre + 44, y), fill='#a97c1f', width=2)
    draw.text((centre, y + 50), line, font=fit_text(draw, line, 2, 36, inner), fill='#2a2520', anchor='mm')
    save_card(card, dest)


def favicons(out):
    # The existing brand is a serif wordmark; use its initials at icon sizes.
    (out / 'favicon.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="#f8f3e8"/><text x="32" y="44" text-anchor="middle" font-family="Georgia,serif" font-size="39" font-weight="bold" fill="#8c2f1f">PS</text></svg>\n')
    icon = Image.new('RGB', (180, 180), '#f8f3e8')
    font_path = Path('/System/Library/Fonts/Supplemental/Georgia Bold.ttf')
    font = ImageFont.truetype(str(font_path), 110) if font_path.is_file() else ImageFont.load_default(size=100)
    draw = ImageDraw.Draw(icon)
    draw.text((90, 90), 'PS', fill='#8c2f1f', font=font, anchor='mm')
    icon.save(out / 'apple-touch-icon.png')
    icon.save(out / 'favicon.ico', sizes=[(16, 16), (32, 32)])


def lastmod(root, *paths):
    result = subprocess.run(['git', '-C', str(root), 'log', '-1', '--format=%cs', '--', *paths], capture_output=True, text=True)
    if result.returncode == 0 and result.stdout.strip():
        return result.stdout.strip()
    # Temporary/untracked fixtures have no git history; tracked production pages do.
    return datetime.fromtimestamp(max((root / p).stat().st_mtime for p in paths), timezone.utc).date().isoformat()


def build(root, out, cache):
    units, problems = collect_ready_units(root)
    landing = root / 'landing'
    required = [name for name, _, _ in LANDING_PAGES] + ['site.json', 'gate.js', 'gate.css', 'landing.css', 'landing.js']
    problems += ['landing/' + name + ': missing required input' for name in required if not (landing / name).is_file()]
    problems += [u['_rel'] + '/index.html: missing unit page' for u in units if not (Path(u['_dir']) / 'index.html').is_file()]
    if not units: problems.append('no ready chapters found')
    if problems:
        raise ValueError('nothing written:\n - ' + '\n - '.join(problems))
    config = json.loads((landing / 'site.json').read_text())
    for key in ('site_url', 'coffee_url', 'ga_id'):
        if not isinstance(config.get(key), str) or not config[key].strip():
            raise ValueError('landing/site.json: missing ' + key)
    for key in ('site_url', 'coffee_url'):
        if urlsplit(config[key]).scheme != 'https' or not urlsplit(config[key]).netloc:
            raise ValueError('landing/site.json: ' + key + ' must be an https URL')
    encoder = shutil.which('cwebp') or ('/opt/homebrew/bin/cwebp' if Path('/opt/homebrew/bin/cwebp').is_file() else None)
    if not encoder: raise ValueError('cwebp is required')
    pages, sitemap_paths, sitemap_images = {}, {}, {}
    base = config['site_url'].rstrip('/')
    grades = grade_label(units)
    home_image = base + '/social.jpg'
    cards, home_covers = [], []
    site_ld = [{'@context': 'https://schema.org', '@type': 'Organization', '@id': base + '/#organization', 'name': 'Picture Scholars',
                'description': f'Free comic lessons for {grades}.',
                'url': base + '/', 'logo': base + '/apple-touch-icon.png', 'sameAs': [config['coffee_url'], GITHUB]},
               {'@context': 'https://schema.org', '@type': 'WebSite', '@id': base + '/#website', 'name': 'Picture Scholars',
                'url': base + '/', 'inLanguage': 'en', 'publisher': {'@id': base + '/#organization'}}]
    for name, route, label in LANDING_PAGES:
        text = (landing / name).read_text()
        text = library(text, units) if name == 'library.html' else counts(text, units)
        text = text.replace('<!-- UNIT_CREDITS -->', source_credits(units))
        text = relocate(text, 'landing/' + name)
        if name != 'thanks.html':
            sitemap_paths[route] = lastmod(root, 'landing/' + name, *[u['_rel'] + '/unit.json' for u in units])
            extra = {'@type': 'CollectionPage'} if route == '/chapters/' else {}
            if route != '/':
                parents = [('Make your own', '/make-your-own/')] if route.startswith('/make-your-own/') and route != '/make-your-own/' else []
                extra['breadcrumb'] = crumbs(base, [('Home', '/'), *parents, (label, route)])
            text = page_head(text, route, config, home_image, sitemap_paths[route], extra)
            if route == '/':
                text = text.replace('</head>', ''.join(json_ld(d) for d in site_ld) + '</head>', 1)
        pages[route.lstrip('/') + 'index.html'] = common(text, route, config, name == 'thanks.html')
    images, social_images = [], []
    for unit in units:
        unit_source = unit['_rel'] + '/index.html'
        text = (root / unit_source).read_text()
        text = re.sub(r'<h2\b[^>]*>For the grown-up</h2>\s*<div class="unit"><div class="grownup">.*?</div></div>', '', text, flags=re.S)
        text = relocate(text, unit_source, unit['_book']).replace('>My School</a>', '>All chapters</a>')
        unit_route = '/' + unit['_rel'] + '/'
        sitemap_paths[unit_route] = lastmod(root, unit['_rel'])
        count = len(unit['_ready'])
        unit_desc = trim(f'{unit["unit"]}, a {grade_label([unit])} {unit["subject"]} book, retold as {count} free comic lessons, one per chapter, with word cards and a quiz in each.')
        unit_image = base + unit_route + 'social.jpg'
        unit_covers = []
        unit_ld = {'@type': 'CollectionPage', 'breadcrumb': crumbs(base, [('Home', '/'), ('All chapters', '/chapters/'), (unit['unit'], unit_route)])}
        text = page_head(text, unit_route, config, unit_image, sitemap_paths[unit_route], unit_ld, unit_desc)
        pages[unit_source] = common(text, unit_route, config)
        for chapter in unit['_ready']:
            folder = Path(unit['_dir']) / chapter['slug']
            rel = unit['_rel'] + '/' + chapter['slug']
            data = read_lesson(folder / 'data.js')
            sitemap_paths['/' + rel + '/'] = lastmod(root, rel, unit['_rel'] + '/unit.json')
            pages[rel + '/index.html'] = chapter_page(unit, chapter, data, config, sitemap_paths['/' + rel + '/'])
            pages[rel + '/data.js'] = 'window.LESSON = ' + json.dumps(rewrite_data(data), ensure_ascii=False, indent=1) + ';\n'
            for source in sorted(folder.iterdir()):
                if source.is_file() and not source.name.startswith('.') and source.suffix.lower() in IMAGE_EXTS:
                    images.append((source, Path(rel) / (source.stem + '.webp' if source.suffix.lower() == '.png' else source.name)))
            cover = folder / chapter['cover']
            if cover.suffix.lower() == '.svg':
                cover = next((folder / p['img'] for p in data['panels'] if Path(p.get('img', '')).suffix.lower() in {'.png', '.webp'}), None)
            if cover is None: raise ValueError(rel + ': no PNG or WebP panel for SVG social cover')
            social_images.append((cover, Path(rel) / 'social.jpg'))
            unit_covers.append(cover)
            shown = chapter['cover'][:-4] + '.webp' if chapter['cover'].lower().endswith('.png') else chapter['cover']
            sitemap_images['/' + rel + '/'] = base + '/' + rel + '/' + quote(shown)
        picks = sorted({0, len(unit_covers) // 2, len(unit_covers) - 1})
        cards.append(([unit_covers[i] for i in picks], Path(unit['_rel']) / 'social.jpg', unit['unit'],
                      f'{len(unit_covers)} free comic lessons', f'{grade_label([unit])} {unit["subject"]}'))
        home_covers.append(unit_covers[0])
    # All input parsing is complete before any previous output is removed.
    resolved_out = out.resolve()
    protected = [root, landing, *[Path(u['_dir']).resolve() for u in units]]
    if out.is_symlink() or any(p == resolved_out or p.is_relative_to(resolved_out) for p in protected):
        raise ValueError('refusing to wipe source or symlink output: ' + str(out))
    if cache.resolve() == resolved_out or cache.resolve().is_relative_to(resolved_out):
        raise ValueError('cache must be outside the output directory')
    if out.exists():
        if not out.is_dir() or (any(out.iterdir()) and (not (out / MARKER).is_file() or (out / MARKER).is_symlink())):
            raise ValueError('refusing to wipe ' + str(out) + ': not a previous web build (no ' + MARKER + ')')
        shutil.rmtree(out)
    out.mkdir(parents=True)
    cache.mkdir(parents=True, exist_ok=True)
    (out / MARKER).write_text('web build\n')
    for rel, text in pages.items():
        dest = out / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(text)
    for source in sorted(landing.rglob('*')):
        if not source.is_file() or any(p.startswith('.') for p in source.relative_to(landing).parts): continue
        rel = source.relative_to(landing)
        if source.suffix.lower() == '.html' or source.name in {'site.json', 'test-gate.cjs'}: continue
        dest = out / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        if source.suffix.lower() == '.png':
            images.append((source, rel.with_suffix('.webp')))
        elif source.suffix.lower() == '.css':
            dest.write_text(rewrite_css(source.read_text(), 'landing/' + rel.as_posix()))
        else:
            shutil.copyfile(source, dest)
    pngs = []
    for source, rel in images:
        if source.suffix.lower() == '.png':
            # Landing covers display at most 252px; 2x is enough for crisp plates.
            width = 504 if source.parent == landing / 'assets/plates' and source.name.startswith('book-') else None
            pngs.append((source, out / rel, width))
        else:
            (out / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, out / rel)
    print(f'Converting/copying {len(pngs)} PNGs with cwebp -q {QUALITY} -m {METHOD}…', flush=True)
    hits = 0
    with ThreadPoolExecutor(max_workers=min(8, os.cpu_count() or 2)) as pool:
        for n, hit in enumerate(pool.map(lambda pair: convert_webp(pair[0], pair[1], cache, encoder, pair[2]), pngs), 1):
            hits += hit
            if n % 100 == 0 or n == len(pngs): print(f'  {n}/{len(pngs)} images ({hits} cached)', flush=True)
    for source, rel in social_images: social(source, out / rel)
    brand_card(home_covers, out / 'social.jpg', 'Picture Scholars', f'{grades} school books as comics', 'Free to read')
    for sources, rel, title, line, small in cards: brand_card(sources, out / rel, title, line, small)
    favicons(out)
    page404 = '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Page not found · Picture Scholars</title><link rel="stylesheet" href="/landing.css"></head><body><main class="wrap narrow"><h1>That page is not here</h1><p>Find your next story in <a href="/chapters/">all chapters</a>, or <a href="/">go home</a>.</p></main></body></html>'
    (out / '404.html').write_text(common(page404, '/404.html', config, True))
    ns = 'http://www.sitemaps.org/schemas/sitemap/0.9'
    image_ns = 'http://www.google.com/schemas/sitemap-image/1.1'
    ET.register_namespace('', ns)
    ET.register_namespace('image', image_ns)
    sitemap = ET.Element('{' + ns + '}urlset')
    for route, date in sorted(sitemap_paths.items()):
        node = ET.SubElement(sitemap, '{' + ns + '}url')
        ET.SubElement(node, '{' + ns + '}loc').text = config['site_url'].rstrip('/') + route
        ET.SubElement(node, '{' + ns + '}lastmod').text = date
        if route in sitemap_images:
            ET.SubElement(ET.SubElement(node, '{' + image_ns + '}image'), '{' + image_ns + '}loc').text = sitemap_images[route]
    ET.ElementTree(sitemap).write(out / 'sitemap.xml', encoding='utf-8', xml_declaration=True)
    llms = ['# Picture Scholars', '',
            f'> Free comic lessons for {grades}. Each lesson retells one chapter of a school book as illustrated panels, '
            'with word cards for new words and a quiz. No account is needed.', '',
            '## Main pages', '', f'- [Home]({base}/): what the lessons are and how to use them',
            f'- [All chapters]({base}/chapters/): every chapter of every book',
            f'- [Make your own]({base}/make-your-own/): setup, your first chapter, and contributing', '', '## Books', '']
    for unit in units:
        llms.append(f'- [{unit["unit"]}]({base}/{unit["_rel"]}/): {grade_label([unit])} {unit["subject"]}, {len(unit["_ready"])} chapters')
        for chapter in unit['_ready']:
            llms.append(f'  - [Chapter {chapter["n"]}: {chapter["title"]}]({base}/{unit["_rel"]}/{chapter["slug"]}/)')
    llms += ['', '## About', '', f'- [Privacy]({base}/privacy/)', f'- [Report a concern]({base}/takedown/)', f'- [GitHub]({GITHUB})', '', '## Sources and licenses', '']
    for unit in units:
        license = unit.get('license', {})
        llms.append(f'- {unit["unit"]}' + (f' — {unit["publisher"]}' if unit.get('publisher') else '') +
                    (f': {license["name"]}' if license.get('name') else '') +
                    (f' ({license["url"]})' if license.get('url') else ''))
        llms.extend('  ' + plain(license[key]) for key in ('noticeHtml', 'extraHtml') if license.get(key))
    (out / 'llms.txt').write_text('\n'.join(llms) + '\n')
    (out / 'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: ' + config['site_url'].rstrip('/') + '/sitemap.xml\n')
    (out / '_headers').write_text('/*\n  Cache-Control: public, max-age=3600, must-revalidate\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: SAMEORIGIN\n  Permissions-Policy: camera=(), microphone=(), geolocation=()\n  Strict-Transport-Security: max-age=31536000; includeSubDomains\n\n/assets/fonts/*.woff2\n  ! Cache-Control\n  Cache-Control: public, max-age=31536000, immutable\n')
    (out / '_redirects').write_text('/landing/* / 301\n/index.html / 301\n/*/index.html /:splat/ 301\n')
    files = [p for p in out.rglob('*') if p.is_file()]
    print(f'built {sum(len(u["_ready"]) for u in units)} chapters; {len(files)} files; {sum(p.stat().st_size for p in files) / 1024**2:.2f} MiB -> {out}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=HERE.parent)
    parser.add_argument('--out', type=Path, default=HERE / 'web')
    parser.add_argument('--cache', type=Path, default=HERE / '.webcache')
    args = parser.parse_args()
    try:
        build(args.root.resolve(), args.out.absolute(), args.cache.absolute())
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as error:
        print('WEB BUILD FAILED:', error, file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
