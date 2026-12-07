#!/usr/bin/env python3
"""Restore this unit's verified assessment, keys metadata and report after extract.py.

The canonical transcripts were checked by hand against the rendered supplied PDF.
No shared tool or original PDF is changed.
"""
import json
from pathlib import Path
import re

UNIT = Path(__file__).resolve().parent.parent
WORK = UNIT / 'work'
MANIFEST = json.loads((UNIT / 'unit.json').read_text())
GUIDE = json.loads((WORK / 'setup/guide-audit.json').read_text())
ASSESSMENT = json.loads((WORK / 'setup/assessment-transcript.json').read_text())
assert len(ASSESSMENT['items']) == 20
assert sorted(q['number'] for q in ASSESSMENT['items']) == list(range(1, 21))

MISSING_VOCAB = {
    'pilgrimage': 'pilgrimage (hajj in Arabic) (n.): a journey undertaken for a religious purpose',
    'heretic': 'heretic (n.): a person who does not accept or follow the ideas of a particular religion',
    'infidel': 'infidel (n.): someone who does not believe in a certain religion or rejects its teachings',
}
CH5_OBJECTIVES = (
    'Identify the events that resulted in the Crusades and the outcome of the Crusades. (RI.4.3); '
    'Identify the key historical figures in the Crusades, including Richard the Lionhearted and Saladin. (RI.4.2); '
    'Describe Islam’s capture of Constantinople under the leadership of the Ottoman Turks. (RI.4.3); '
    'Understand the meaning of the following domain-specific vocabulary: cause, crusader, heretic, and infidel. (RI.4.4)'
)

for chapter, guide in zip(MANIFEST['chapters'], GUIDE['chapters']):
    n = chapter['n']
    assert n == guide['n']
    work = WORK / f'ch{n:02d}'
    keys = json.loads((work / 'keys.json').read_text())
    items = [q for q in ASSESSMENT['items'] if q['chapter'] == n]
    assert keys['answers'] == {q['id']: q['officialAnswer']['index'] for q in items}
    assert len(keys['officialActivityKeys']) == guide['activityKeyEntryCount']
    keys['vocab'] = [v.lower() for v in guide['vocab']]
    keys['vocabSource'] = {'guide': MANIFEST['teacherGuide']['citation'],
                           'pdfPages': guide['vocabPages'],
                           'printedWords': guide['vocab']}
    cards = [c for c in GUIDE['timelineCards'] if c['chapter'] == n and not c['introduction']]
    keys['officialTimelineCards'] = cards
    keys['timelineYears'] = [year for card in cards if card['printedDate']
                            for year in re.findall(r'\d{3,4}', card['printedDate'])]
    keys['timelineSource'] = 'Official event captions, Teacher/IslamicEmpires_TL.pdf; per-card PDF pages and TG placement references are in officialTimelineCards. No exact date inferred for undated cards.'
    if n == 1:
        keys['introductoryTimelineCards'] = [c for c in GUIDE['timelineCards'] if c['introduction']]
    keys['bigQuestionSource'] = {'guidePdfPage': guide['bigQuestionAnswerPage'],
                                 'note': 'Official prose response, not a numbered point key; no bqPoints inferred.'}
    (work / 'keys.json').write_text(json.dumps(keys, ensure_ascii=False, indent=2) + '\n')

    text = [f'Medieval Islamic Empires — Chapter {n}: {chapter["title"]}',
            'Verified chapter allocation from all 20 Unit Assessment items. Questions: TG PDF55–57 / printed50–52; official key: PDF74 / printed69.',
            'All stems, choices, and key letters checked against the rendered PDF. Full canonical unit: work/setup/assessment-all.txt and assessment-transcript.json.',
            'Matching Q12–20 retain the original a–i definition bank and zero-based option indexes.\n']
    for q in items:
        answer = q['officialAnswer']
        text.append(f'Q{q["number"]} ({q["id"]}; TG PDF{q["questionSource"]["pdfPage"]}) [{q["type"]}]')
        text.append(q['question'])
        text.extend(f'  {choice["letter"]}. {choice["text"]}' for choice in q['choices'])
        text.extend([f'OFFICIAL ANSWER: {answer["letter"]} — {answer["text"]} (index {answer["index"]}; TG PDF74)',
                     'Chapter assignment: ' + q['mappingReason'], ''])
    (work / 'assessment.txt').write_text('\n'.join(text))

    original = (WORK / f'setup/extract-ch{n:02d}.log').read_text()
    prefix = original.split('\nCORE VOCABULARY')[0]
    if n == 5:
        prefix = prefix.replace('OBJECTIVES: (none found)', 'OBJECTIVES (verified TG PDF47): ' + CH5_OBJECTIVES)
    report = [prefix, '\nVERIFIED SETUP REPAIRS (supersede original parser counts):',
              'Original extraction report retained in work/setup/extract-chNN.log. These notes use the hand-checked guide and assessment audits.',
              f'Reader: read-text.py layout, offset3, followed by work/repair-reader-order.py; all {chapter["readerPages"][1] - chapter["readerPages"][0] + 1} pages preserve the PDF character inventory.',
              f'GUIDE STUDY QUESTIONS: {sum(guide["studyQuestionCounts"].values())} labeled blocks with official responses on TG PDF{guide["studyQuestionPages"]}; Big Question response PDF{guide["bigQuestionAnswerPage"]}.',
              f'Optional art question blocks: {guide["additionalArtQuestionCount"]}; see work/setup/guide-audit.md. No chapter lacks study questions.',
              '\nCORE VOCABULARY (complete verified list; TG PDF' + str(guide['vocabPages']) + '):']
    definitions = {}
    for line in original.splitlines():
        match = re.match(r'  ([A-Za-z][A-Za-z -]*) \((?:n|v|adj|adv)\.\):', line)
        if match:
            definitions[match[1]] = line.strip()
    definitions.update(MISSING_VOCAB)
    for word in guide['vocab']:
        report.append('  ' + definitions[word])
    report.append(f'  Verified {len(guide["vocab"])} entries; parser omissions repaired: ' +
                  ('pilgrimage' if n == 1 else 'heretic, infidel; Chapter5 objectives' if n == 5 else 'none'))
    report.append('\nACTIVITY PAGES AND OFFICIAL ANSWERS (all key entries: TG PDF74 / printed69):')
    if n in (1, 2, 5):
        report.append('  AP1.1 World Map, TG PDF62: shared reference map, no numbered question key.')
    if n == 2:
        report.append('  No AP2.x; Ch2 vocabulary is revisited in cumulative AP3.2 under Ch3.')
    for key, item in keys['officialActivityKeys'].items():
        report.append(f'  {key}: {item["title"]}; question PDF{item["questionSource"]["pdfPage"]}; OFFICIAL ANSWER: {item["officialAnswer"]}')
    if n == 5:
        report.append('  AP5.2 map tasks1–3 and5–6 have no prose official key. No keys invented. AP4.1 is also referenced in Ch5 materials.')
    report.append('\nTIMELINE CARDS (clean event captions; no map labels, Big Question, or unit footer):')
    for card in ([c for c in GUIDE['timelineCards'] if c['introduction']] if n == 1 else []) + cards:
        label = 'INTRODUCTORY BACKGROUND' if card['introduction'] else 'CHAPTER CARD'
        report.append(f'  TL PDF{card["pdfPage"]} [{label}; printed date: {card["printedDate"] or "none"}; TG placement: {card["placement"]}, {card["placementSource"]}]: {card["text"]}')
    report.extend(['\nUNIT ASSESSMENT: 20 verified items across the unit; ' + str(len(items)) + ' assigned to this chapter.',
                   'Chapter items: ' + ', '.join(f'Q{q["number"]} [official {q["officialAnswer"]["letter"]}]' for q in items),
                   'All options and chapter-mapping reasons are in assessment.txt; scored indexes and per-item sources are in keys.json.',
                   f'KEY COUNTS: {len(items)} scored Unit Assessment keys; {len(keys["officialActivityKeys"])} numbered activity-key entries.',
                   '\nSOURCE CAUTIONS: read work/readme-sources.md and work/AUTHORING-BRIEF.md before authoring. Preserve source errors in transcripts; do not turn them into new facts.'])
    (work / 'report.txt').write_text('\n'.join(report) + '\n')
    print(f'ch{n:02d}: {len(items)} assessment keys, {len(keys["officialActivityKeys"])} activity entries, {len(guide["vocab"])} vocabulary words, {len(cards)} chapter timeline cards')
