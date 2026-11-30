from pathlib import Path
import re

W = Path(__file__).resolve().parent
blocks = []
for pdf_page in range(78, 84):
    text = (W / f'page-{pdf_page}.txt').read_text().replace('\f', '').strip()
    text = re.sub(r'(?m)^\d+\s*$', '', text).strip()
    # Sidebars are retained, but explicitly identified so page-spanning prose
    # remains contiguous to qa-check.py's documented source reader.
    if 'Vocabulary\n' in text:
        body, sidebar = text.split('Vocabulary\n', 1)
        if pdf_page == 78:
            text = body.rstrip() + '\nSIDEBAR: Vocabulary ' + ' '.join(sidebar.split())
        else:
            text = body.rstrip() + '\nSIDEBAR: Vocabulary ' + ' '.join(sidebar.split())
    if pdf_page == 82:
        caption = 'Serfs lived on a very simple diet that included\nbread and vegetables.'
        text = text.replace(caption, 'SIDEBAR: ' + caption.replace('\n', ' '))
    if pdf_page == 83:
        caption = 'The life of a serf wasn’t all work; there was time for fun and games on holy days.'
        text = text.replace(caption, 'SIDEBAR: ' + caption)
    blocks.append(f'[p. {pdf_page - 6}]\n{text}')

read = '\n\n'.join(blocks) + '\n'
assert read.startswith('[p. 72]\nChapter 10\nA Serf and His Turf')
assert 'Chapter 11' not in read
assert read.rstrip().endswith('lightened the load of serfdom.')
(W / 'read.txt').write_text(read)

tg = (W / 'tg.txt').read_text()
marker = '\n\nVERIFIED UNIT ASSESSMENT SOURCE RECORD'
tg = tg.split(marker)[0]
assessment = (W / 'assessment-full.txt').read_text()
q9 = assessment.split('9. Why were serfs')[1].split('10. What was')[0].strip()
q9 = '9. Why were serfs ' + q9
tg += marker + '\nTeacher Guide printed p. 192 / PDF p. 198:\n' + q9
tg += '\nOfficial answer key, printed p. 214 / PDF p. 220: 9. d\n'
tg += '\nVocabulary matching, printed p. 195 / PDF p. 201: 27. peasant\nh) a person of low social rank, usually a farmer or unskilled worker\nOfficial answer key, printed p. 214 / PDF p. 220: 27. h\n'
(W / 'tg.txt').write_text(tg)
print('read.txt: six printed-page blocks, own heading through final Ch10 sentence; TG official source records appended.')
