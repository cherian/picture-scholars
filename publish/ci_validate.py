#!/usr/bin/env python3
"""Validate chapter data and SVGs without evaluating any contributed JavaScript."""
import argparse
import html
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

HTML_TAGS = {'b', 'i', 'em', 'strong', 'br', 'span', 'a', 'sup', 'sub', 'small', 'p', 'ol', 'ul', 'li'}
SVG_NS = 'http://www.w3.org/2000/svg'
XLINK_NS = 'http://www.w3.org/1999/xlink'
# style is emitted by the existing diagram and map generators; its CSS is checked below.
SVG_TAGS = set('svg g path rect circle ellipse line polyline polygon text tspan textPath defs linearGradient radialGradient stop clipPath mask marker symbol use image title desc style'.split())
SVG_ATTRS = set('id class style x y x1 x2 y1 y2 cx cy r rx ry width height viewBox preserveAspectRatio d points transform fill fill-opacity fill-rule stroke stroke-width stroke-opacity stroke-linecap stroke-linejoin stroke-dasharray stroke-dashoffset stroke-miterlimit opacity offset stop-color stop-opacity gradientUnits gradientTransform spreadMethod fx fy fr clip-path clip-rule clipPathUnits mask maskUnits maskContentUnits marker-start marker-mid marker-end markerWidth markerHeight markerUnits refX refY orient font-family font-size font-weight font-style text-anchor dominant-baseline alignment-baseline dx dy rotate textLength lengthAdjust letter-spacing word-spacing paint-order vector-effect overflow'.split())
CSS_PROPERTIES = set('font font-family font-size font-style font-weight fill fill-opacity fill-rule stroke stroke-width stroke-opacity stroke-linecap stroke-linejoin stroke-dasharray stroke-dashoffset stroke-miterlimit opacity stop-color stop-opacity text-anchor dominant-baseline alignment-baseline letter-spacing word-spacing paint-order transform transform-box transform-origin animation animation-name animation-duration animation-timing-function animation-delay animation-iteration-count animation-direction animation-fill-mode animation-play-state clip-path mask marker-start marker-mid marker-end vector-effect overflow display visibility prefers-reduced-motion'.split())
CSS_PROPERTIES.update({'offset-path', 'offset-distance', '--l'})
CHAPTER_SLUG = re.compile(r'ch\d{2,}-[a-z0-9][a-z0-9-]*\Z')


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f'duplicate JSON key: {key}')
        result[key] = value
    return result


def strict_json(text):
    def bad_constant(value):
        raise ValueError(f'non-JSON constant: {value}')
    return json.loads(text, object_pairs_hook=unique_object, parse_constant=bad_constant)


def lesson_data(text):
    match = re.fullmatch(r'\s*window\.LESSON\s*=\s*([\s\S]+);\s*', text)
    if not match:
        raise ValueError('data.js must be exactly window.LESSON = <strict JSON>;')
    try:
        lesson = strict_json(match.group(1))
    except ValueError as exc:
        raise ValueError(f'data.js must contain strict JSON: {exc}') from exc
    if not isinstance(lesson, dict):
        raise ValueError('lesson must be a JSON object')
    if not isinstance(lesson.get('panels'), list):
        raise ValueError('lesson.panels must be an array')
    for panel in lesson['panels']:
        if not isinstance(panel, dict) or not isinstance(panel.get('img'), str):
            raise ValueError('each panel must be an object with an image filename')
        image = Path(panel['img'])
        if image.is_absolute() or '..' in image.parts or '\\' in panel['img']:
            raise ValueError('panel image must stay inside the chapter')
    return lesson


def safe_href(value):
    value = html.unescape(value)
    if not value or re.search(r'[\x00-\x20\x7f\\]', value) or value.startswith('//'):
        return False
    scheme = re.match(r'^([^/?#]*):', value)
    return not scheme or scheme.group(1).lower() in {'https', 'mailto'}


class FragmentParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.output = []
        self.stack = []

    def start(self, tag, attrs, closed):
        if tag not in HTML_TAGS:
            raise ValueError(f'HTML tag is not allowed: {tag}')
        seen = set()
        rendered = []
        for key, value in attrs:
            if key in seen or key not in {'class', 'href'} or value is None:
                raise ValueError(f'HTML attribute is not allowed: {tag}.{key}')
            seen.add(key)
            if key == 'href' and (tag != 'a' or not safe_href(value)):
                raise ValueError('HTML href URL must use https:, mailto:, or a relative URL')
            rendered.append(f' {key}="{html.escape(value, quote=True)}"')
        if closed and tag != 'br':
            raise ValueError(f'HTML self-closing tag is not allowed: {tag}')
        self.output.append('<' + tag + ''.join(rendered) + ('/>' if closed else '>'))
        if tag != 'br':
            self.stack.append(tag)

    def handle_starttag(self, tag, attrs):
        self.start(tag, attrs, False)

    def handle_startendtag(self, tag, attrs):
        self.start(tag, attrs, True)

    def handle_endtag(self, tag):
        if not self.stack or self.stack.pop() != tag:
            raise ValueError(f'HTML tags are unbalanced at </{tag}>')
        self.output.append(f'</{tag}>')

    def handle_data(self, data):
        if re.search(r'<[!/?a-zA-Z]', data):
            raise ValueError('unfinished or unparsed HTML tag')
        self.output.append(html.escape(data, quote=False))

    def handle_comment(self, _data):
        raise ValueError('HTML comments are not allowed in content')

    def handle_decl(self, _decl):
        raise ValueError('HTML declarations are not allowed in content')

    def handle_pi(self, _data):
        raise ValueError('HTML processing instructions are not allowed in content')

    def unknown_decl(self, _data):
        raise ValueError('HTML declarations are not allowed in content')


def check_fragment(value):
    decoded = html.unescape(value)
    parser = FragmentParser()
    parser.feed(decoded)
    # HTMLParser.close() treats an unfinished tag as plain data. Reject its
    # buffered token before close, then also verify close consumed everything.
    if parser.rawdata:
        raise ValueError('unfinished HTML tag or entity')
    parser.close()
    if parser.rawdata or parser.stack:
        raise ValueError('unfinished HTML fragment')
    if html.unescape(''.join(parser.output)) != html.unescape(decoded):
        raise ValueError('HTML sanitized re-serialization differs from the input')


def check_strings(value, location='$'):
    if isinstance(value, str):
        try:
            check_fragment(value)
        except ValueError as exc:
            raise ValueError(f'{location}: {exc}') from exc
    elif isinstance(value, list):
        for i, item in enumerate(value):
            check_strings(item, f'{location}[{i}]')
    elif isinstance(value, dict):
        for key, item in value.items():
            check_fragment(key)
            check_strings(item, f'{location}.{key}')


def check_css(value):
    # Escapes and comments can disguise url(), @import, and property names.
    # The checked-in generators do not emit either construct.
    if '\\' in value or '/*' in value or re.search(r'expression\s*\(', value, re.I):
        raise ValueError('SVG CSS escapes, comments, and expressions are not allowed')
    if any(rule.lower() not in {'media', 'keyframes'} for rule in re.findall(r'@([\w-]+)', value)):
        raise ValueError('SVG CSS at-rule is not allowed')
    for prop in re.findall(r'([\w-]+)\s*:', value):
        if prop.lower() not in CSS_PROPERTIES:
            raise ValueError(f'SVG CSS property is not allowed: {prop}')
    for match in re.finditer(r'url\s*\(([^)]*)\)', value, re.I):
        target = match.group(1).strip().strip('"\'')
        if not re.fullmatch(r'#[\w.-]+', target):
            raise ValueError('SVG CSS URLs must be local #fragments')
    without_urls = re.sub(r'url\s*\([^)]*\)', '', value, flags=re.I)
    if re.search(r'url\s*\(', without_urls, re.I):
        raise ValueError('SVG CSS has an unfinished URL')


def split_name(name):
    if name.startswith('{'):
        namespace, local = name[1:].split('}', 1)
        return namespace, local
    return '', name


def check_svg(text):
    # ElementTree resolves namespaces but intentionally discards processing
    # instructions; reject external declarations before giving it the XML.
    without_decl = re.sub(r'^\s*<\?xml\s+[^?]*\?>', '', text)
    if re.search(r'<!\s*(?:DOCTYPE|ENTITY)|<\?', without_decl, re.I):
        raise ValueError('SVG XML declaration or processing instruction is not allowed')
    root = ET.fromstring(text)
    if root.tag != f'{{{SVG_NS}}}svg':
        raise ValueError('SVG root must use the SVG namespace')
    for node in root.iter():
        namespace, tag = split_name(node.tag)
        if namespace != SVG_NS or tag not in SVG_TAGS:
            raise ValueError(f'SVG element is not allowed: {node.tag}')
        for key, value in node.attrib.items():
            ns, name = split_name(key)
            if name.lower().startswith('on'):
                raise ValueError(f'SVG event attribute is not allowed: {key}')
            if name == 'href' and ns in {'', XLINK_NS}:
                if re.fullmatch(r'#[\w.-]+', value):
                    continue
                if tag == 'image' and re.fullmatch(r'data:image/(?:png|webp);base64,[A-Za-z0-9+/=\s]+', value):
                    continue
                raise ValueError('SVG link must be a #fragment or an embedded PNG/WebP image')
            if ns or name not in SVG_ATTRS:
                raise ValueError(f'SVG attribute is not allowed: {key}')
            check_css(value)
        if tag == 'style':
            check_css(node.text or '')


def check_manifest(manifest):
    if not isinstance(manifest, dict):
        raise ValueError('unit.json must be an object')
    if type(manifest.get('grade')) is not int or manifest['grade'] < 1:
        raise ValueError('unit.grade must be a positive integer')
    if not isinstance(manifest.get('chapters'), list):
        raise ValueError('unit.chapters must be an array')
    seen_n, seen_slug = set(), set()
    for chapter in manifest['chapters']:
        if not isinstance(chapter, dict) or type(chapter.get('n')) is not int:
            raise ValueError('each chapter needs an integer n')
        slug = chapter.get('slug', '')
        if not isinstance(slug, str) or not CHAPTER_SLUG.fullmatch(slug):
            raise ValueError('chapter slug must be a local chNN-name directory')
        if chapter['n'] < 1 or int(slug[2:].split('-')[0]) != chapter['n']:
            raise ValueError('chapter n must match its slug')
        if chapter['n'] in seen_n or slug in seen_slug:
            raise ValueError('duplicate chapter number or slug')
        seen_n.add(chapter['n'])
        seen_slug.add(slug)
    check_strings(manifest)


def validate_tree(root):
    errors = []
    count = {'units': 0, 'chapters': 0, 'maps': 0, 'svgs': 0}

    def check_file(path, callback):
        try:
            if path.is_symlink() or any(parent.is_symlink() for parent in path.parents if parent != root.parent):
                raise ValueError('symlinked content is not allowed')
            callback(path.read_text(encoding='utf-8'))
        except (ValueError, OSError, ET.ParseError) as exc:
            errors.append(f'{path.relative_to(root)}: {exc}')

    for manifest in sorted(root.glob('grade-*/*/*/unit.json')):
        count['units'] += 1
        check_file(manifest, lambda text: check_manifest(strict_json(text)))
    for data in sorted(root.glob('grade-*/*/*/ch*/data.js')):
        count['chapters'] += 1
        check_file(data, lambda text: check_strings(lesson_data(text)))
    for pins in sorted(root.glob('grade-*/*/*/work/**/maps.pins.json')):
        count['maps'] += 1
        check_file(pins, lambda text: check_strings(strict_json(text)))
    for svg in sorted(root.glob('grade-*/*/*/**/*')):
        if svg.suffix.lower() != '.svg' or not svg.is_file():
            continue
        if svg.relative_to(root).parts[3] == 'work':
            continue
        count['svgs'] += 1
        check_file(svg, check_svg)
    return errors, count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root', nargs='?', type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    errors, count = validate_tree(args.root.resolve())
    for error in errors:
        print('FAIL', error, file=sys.stderr)
    print(f'Validated {count["units"]} units, {count["chapters"]} chapters, {count["maps"]} maps, {count["svgs"]} SVGs; {len(errors)} failure(s).')
    return bool(errors)


if __name__ == '__main__':
    sys.exit(main())
