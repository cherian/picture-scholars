#!/usr/bin/env python3
"""Restore four verified opening-word spaces after read-text.py.
Three standalone I drop caps are joined to whole words by the generic extractor;
PDF 233 splits 'were wakened' into individual word boxes. No wording is changed.
Run from any directory after every read-text.py regeneration.
"""
from pathlib import Path

work = Path(__file__).resolve().parent
repairs = [
    (4, 39, 'Ilost no time telling my mother all that I knew,', 'I lost no time telling my mother all that I knew,'),
    (14, 110, 'Iwas so pleased at having given the slip to Long', 'I was so pleased at having given the slip to Long'),
    (25, 191, 'Ihad scarce gained a position on the bowsprit,', 'I had scarce gained a position on the bowsprit,'),
    (30, 233, 'We w e r e wa k e n e d by a clear, hearty', 'We were wakened by a clear, hearty'),
]
for n, pdf_page, broken, correct in repairs:
    for name in ('sr.txt', 'read.txt'):
        path = work / f'ch{n:02d}' / name
        text = path.read_text()
        if broken in text:
            assert text.count(broken) == 1, f'Unexpected repeated opening in {path}'
            path.write_text(text.replace(broken, correct, 1))
            print(f'{path.parent.name}/{name}: restored word spacing from PDF {pdf_page}')
        else:
            assert correct in text, f'Expected opening absent from {path}'
            print(f'{path.parent.name}/{name}: already correct')
