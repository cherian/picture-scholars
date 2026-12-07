#!/usr/bin/env python3
"""After read-text.py, restore this Reader's body/sidebar order without losing words.

The shared layout extractor interleaves the Big Question and vocabulary with body
sentences. Its bbox mode cannot retain this book's captions and mixed-size words.
Poppler's raw bbox output retains PDF content order AND word boundaries. This
unit-only repair uses that output, drops only the printed footer, and checks every
page's character inventory against independent pdftotext -layout output.
"""
import collections
import json
from pathlib import Path
import re
import subprocess
import xml.etree.ElementTree as ET
import zipfile

UNIT = Path(__file__).resolve().parent.parent
MANIFEST = json.loads((UNIT / 'unit.json').read_text())
PDF = UNIT / 'work/setup/reader-order-source.pdf'
with zipfile.ZipFile(UNIT / MANIFEST['zip']) as archive:
    PDF.write_bytes(archive.read(MANIFEST['pdfs']['reader']))


def inventory(text):
    return collections.Counter(c for c in text if not c.isspace())


def page_text(page):
    printed = page - MANIFEST['readText']['offset']
    args = ['pdftotext', '-f', str(page), '-l', str(page)]
    bbox = subprocess.check_output(args + ['-raw', '-bbox', str(PDF), '-'], text=True)
    words = []
    dropped = 0
    for node in ET.fromstring(bbox).iter():
        if not node.tag.endswith('}word'):
            continue
        x, y, endx, endy = (float(node.attrib[a]) for a in ('xMin', 'yMin', 'xMax', 'yMax'))
        if node.text == str(printed) and y > 660:
            dropped += 1
            continue
        words.append((x, y, endx, endy, node.text))
    assert dropped == 1, (page, 'expected one printed footer', dropped)
    layout = subprocess.check_output(args + ['-layout', str(PDF), '-'], text=True)
    layout = '\n'.join(line for line in layout.splitlines() if line.strip() != str(printed))
    raw_words = ' '.join(w[4] for w in words)
    assert inventory(raw_words) == inventory(layout), (page, 'source characters differ',
        inventory(raw_words) - inventory(layout), inventory(layout) - inventory(raw_words))

    lines, current, previous = [], [], None
    for word in words:
        if previous and (abs(word[1] - previous[1]) > 3 or word[0] < previous[2] - 1):
            lines.append(' '.join(current))
            current = []
            if word[1] < previous[1] or word[1] - previous[1] > 1.6 * (previous[3] - previous[1]):
                lines.append('')
        current.append(word[4])
        previous = word
    if current:
        lines.append(' '.join(current))
    text = '\n'.join(lines)
    # Three inspected pages store an illustration/sidebar before the body in
    # the PDF content stream. Move those intact blocks to their reading position.
    if page == 28:
        caption, rest = text.split('\n\n', 1)
        map_text, body = rest.split('This took hundreds of years.', 1)
        text = 'This took hundreds of years.' + body + '\n\n' + map_text.strip() + '\n\n' + caption
    elif page == 34:
        caption, body = text.split('\n\n', 1)
        assert caption.startswith('La Mezquita'), caption
        text = body + '\n\n' + caption
    elif page == 37:
        question, body = text.split('\n\n', 1)
        assert question.startswith('The Big Question') and body.startswith('Chapter 5')
        text = body + '\n\n' + question
    assert inventory(text) == inventory(raw_words), (page, 'reading-order repair lost characters')
    # Match read-text.py's joining of a word divided at a printed line break.
    text = re.sub(r'(\w)-\n(\w)', r'\1\2', text)
    return text.strip(), len(words)


checks = []
for chapter in MANIFEST['chapters']:
    work = UNIT / 'work' / f'ch{chapter["n"]:02d}'
    for name in ('sr', 'read'):
        original = work / f'{name}.layout.txt'
        if not original.exists():
            original.write_text((work / f'{name}.txt').read_text())
    first, last = chapter['readerPages']
    read, sr = [], []
    for page in range(first, last + 1):
        text, count = page_text(page)
        printed = page - MANIFEST['readText']['offset']
        read.append(f'[p. {printed}]\n\n{text}')
        sr.append(text)
        checks.append({'pdfPage': page, 'printedPage': printed, 'words': count,
                       'layoutCharacterInventory': 'PASS', 'footerRemoved': 1})
    (work / 'read.txt').write_text('\n\n'.join(read) + '\n')
    printed = ' '.join(str(p - MANIFEST['readText']['offset']) for p in range(first, last + 1))
    (work / 'sr.txt').write_text('\n\n'.join(sr) + '\nPrinted pages: ' + printed + '\n')
    print(f'ch{chapter["n"]:02d}: restored body/sidebar order, {last - first + 1} pages checked')
(UNIT / 'work/setup/reader-order-checks.json').write_text(json.dumps(checks, indent=2) + '\n')
