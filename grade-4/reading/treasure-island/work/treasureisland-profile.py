#!/usr/bin/env python3
"""Alice R. Marshall's Treasure Island guide (2003), run by tg-text.py.

Adapted from robinhood.py's zip/layout extraction and crusoe.py's sourced
chapter/answer mapping. Run AFTER extract.py and read-text.py. The 133-page
guide has inline study responses, but no keyed MC/TF unit assessment and no
answer key for its vocabulary exercises. Do not infer scoring keys.

The complete printed section is retained for combined chapter groups. A scope
notice gives the original questions assigned to the current Reader chapter.
Adjacent punctuation, imagery, sound, theme and editing activities are retained.
Whole-book supplementary materials are preserved in work/guide-shared.txt.
"""
import hashlib
import json
import re
import subprocess
import sys
import zipfile
from pathlib import Path


# chapters, inclusive section pages (including adjacent activities), question
# pages, number of physical question lines per item, chapter -> original items.
GROUPS = [
    ([1], (8, 10), (10, 10), [1, 1, 1, 3], {1: [1, 2, 3, 4]}),
    ([2], (11, 13), (11, 11), [1, 1, 1], {2: [1, 2, 3]}),
    ([3], (14, 15), (15, 15), [1, 1, 1, 1, 1], {3: [1, 2, 3, 4, 5]}),
    ([4], (16, 18), (17, 17), [1, 1, 2, 1, 1], {4: [1, 2, 3, 4, 5]}),
    ([5], (19, 20), (20, 20), [1, 1, 1, 1], {5: [1, 2, 3, 4]}),
    ([6], (21, 22), (22, 22), [2, 1, 1, 1], {6: [1, 2, 3, 4]}),
    ([7], (23, 24), (24, 24), [2, 1, 1], {7: [1, 2, 3]}),
    ([8], (25, 26), (26, 26), [1, 1, 2], {8: [1, 2, 3]}),
    ([9], (27, 28), (28, 28), [1, 1, 1, 1], {9: [1, 2, 3, 4]}),
    ([10], (29, 30), (30, 30), [2, 1, 1], {10: [1, 2, 3]}),
    ([11], (31, 33), (33, 33), [1, 1, 1, 1, 1, 1, 1], {11: list(range(1, 8))}),
    ([12, 13], (34, 35), (35, 35), [2, 2, 2, 1], {12: [1], 13: [2, 3, 4]}),
    ([14], (36, 45), (37, 37), [1, 1, 1], {14: [1, 2, 3]}),
    ([15], (46, 47), (47, 47), [1, 1, 1, 1], {15: [1, 2, 3, 4]}),
    ([16, 17, 18], (48, 50), (50, 50), [2, 1, 1, 1, 2, 1],
     {16: [1, 2], 17: [3, 4], 18: [5, 6]}),
    ([19, 20], (51, 53), (53, 53), [1, 2, 1, 1, 1, 1, 1],
     {19: [1, 2, 3], 20: [4, 5, 6, 7]}),
    ([21], (54, 55), (55, 55), [1, 1, 1, 1, 1], {21: [1, 2, 3, 4, 5]}),
    ([22], (56, 57), (57, 57), [1, 2, 1, 1], {22: [1, 2, 3, 4]}),
    ([23, 24, 25, 26, 27], (58, 63), (62, 63), [1, 1, 1, 1, 1, 1, 1, 1],
     {23: [1], 24: [2], 25: [3], 26: [4, 5, 6], 27: [7, 8]}),
    ([28], (64, 66), (66, 66), [1, 1, 1, 1], {28: [1, 2, 3, 4]}),
    ([29], (67, 69), (69, 69), [1, 1, 2], {29: [1, 2, 3]}),
    ([30], (70, 72), (72, 72), [1, 2, 1], {30: [1, 2, 3]}),
    ([31], (73, 74), (74, 74), [1, 1, 1], {31: [1, 2, 3]}),
    ([32], (75, 76), (76, 76), [1, 1, 1], {32: [1, 2, 3]}),
    ([33], (77, 79), (79, 79), [2, 1, 1, 1, 1, 1], {33: [1, 2, 3, 4, 5, 6]}),
    ([34], (80, 85), (81, 81), [1, 1, 1, 1, 2], {34: [1, 2, 3, 4, 5]}),
]

# Each count is numbered items, not blanks: Part III exercise B item 2 has two.
PARTS = [
    ('I', 'The Old Buccaneer', 1, 6, (103, 103), (106, 110), (15, 13, 13)),
    ('II', 'The Sea-Cook', 7, 12, (103, 104), (111, 116), (16, 14, 16)),
    ('III', 'My Shore Adventure', 13, 15, (104, 104), (117, 119), (6, 6, 5)),
    ('IV', 'The Stockade', 16, 21, (104, 104), (120, 122), (5, 5, 5)),
    ('V', 'My Sea Adventure', 22, 27, (105, 105), (123, 126), (9, 8, 8)),
    ('VI', 'Captain Silver', 28, 34, (105, 105), (127, 129), (7, 7, 7)),
]

ITEM_NOTES = {
    (1, 4): 'No printed answer. Any model must be a Reader-evidenced sample.',
    (3, 3): 'The guide says answers will vary. An authored model is a sample, not a fixed official answer.',
    (6, 4): 'No printed answer. Any model must be a Reader-evidenced sample.',
    (7, 2): 'Keep the question\'s attribution to the squire\'s letter; the purported patriotic cause is not an independently established fact.',
    (8, 3): 'Defective premise: the guide says "is the same man"; Reader printed p.53 shows Jim deciding this pleasant landlord differs from the feared buccaneer. Retain source verbatim here, but omit or replace with explicitly labeled Reader-based Practice; do not call a repaired question verbatim TG.',
    (9, 4): 'The guide says answers will vary. Any chosen position is a Reader-evidenced sample.',
    (11, 7): 'The printed response begins "Apparently"; preserve that inference about Silver supplying Arrow\'s rum.',
    (12, 1): 'The response says "squire\'s emphasis on duty and discipline" although its context describes the captain. Follow the Reader, documenting any model edit.',
    (13, 3): 'The answer proposes a motive with "Apparently"; the Reader describes an impulse. Do not turn an interpretation into an explicit fact.',
    (14, 2): 'Guide states that the crutch broke Tom\'s back; Reader printed p.97 qualifies this with "To judge from the sound". Preserve the Reader\'s uncertainty and omit gore.',
    (15, 3): 'The question presupposes that Ben Gunn dug up the treasure, revealed explicitly in Chapter 33. Treat as a later-review question or use Reader-based Practice without that spoiler. The answer\'s hunting and oyster-catching are marked "presumably".',
    (17, 3): 'Assigned here because Chapter 17 opens "On this fifth trip" (Reader printed p.118); the preparation in Chapter 16 provides context.',
    (20, 6): 'Guide says "apparently"; Reader printed p.142 says Jim "began to suppose" Ben Gunn attacked. Preserve inference, not certainty.',
    (20, 7): 'The only printed response is "Answers will vary." No substantive official model; write a Reader-evidenced sample if used.',
    (26, 4): 'The guide frames Hands as "not very smart". Any reworded respectful analytical question must be labeled Practice rather than verbatim TG.',
    (26, 6): 'The guide says answers will vary; Reader printed p.190 explicitly reports "without a conscious aim". Preserve that wording and support any sample with evidence.',
    (33, 1): 'The guide allows either George Merry or Long John Silver as an interpretation of "chieftain"; do not force one as an exclusive scored answer.',
}

FINDINGS = [
    {'id': 'TG-01', 'likelihood': 5, 'impact': 3, 'chapters': [8], 'sourcePdfPages': [26],
     'finding': 'Ch8 Q3 contradicts the Reader\'s account of Jim\'s belief (Reader printed53).',
     'handling': 'Preserve source; flag defective question; use an explicitly labeled Practice replacement if needed.'},
    {'id': 'TG-02', 'likelihood': 5, 'impact': 3, 'chapters': [14, 20, 26], 'sourcePdfPages': [37, 53, 63],
     'finding': 'Guide language can obscure Reader hedges about Tom\'s broken back, Ben Gunn\'s attack, and Jim\'s conscious aim.',
     'handling': 'Reader uncertainty controls; notes are attached to the affected study items.'},
    {'id': 'TG-03', 'likelihood': 5, 'impact': 3, 'chapters': [15], 'sourcePdfPages': [47],
     'finding': 'Ch15 Q3 reveals Ben Gunn\'s excavation of the treasure before the Reader reveals it in Ch33.',
     'handling': 'Reserve original question for later review or substitute Reader-based Practice.'},
    {'id': 'TG-04', 'likelihood': 5, 'impact': 3, 'chapters': list(range(1, 35)), 'sourcePdfPages': [2, 58, 60, 103, 129],
     'finding': 'The guide cites a 2000 Reader and has internally inconsistent page references, particularly Ch24–27 and vocabulary quotations.',
     'handling': 'Use manifest ranges and current Reader printed pages; guide page citations mean the guide PDF itself.'},
    {'id': 'TG-05', 'likelihood': 5, 'impact': 2, 'chapters': [1, 12, 13, 14, 15, 22], 'sourcePdfPages': [7, 35, 92, 93, 111, 118],
     'finding': 'Source editing errors: Title Search Q5 omits possessive apostrophes; shared12–13 Q1 says squire where context means captain; the Duty essay conflates Jim\'s first shore trip with his later stockade departure; PartIII exercise A is mislabeled Sea Cook/7–12; PartII matching misspells superintend.',
     'handling': 'Retain printed text and document errors. Do not import conflicting title, chronology or attribution into the comic.'},
    {'id': 'TG-06', 'likelihood': 5, 'impact': 3, 'chapters': list(range(1, 35)), 'sourcePdfPages': [8, 9, 14, 36, 60, 88, 93],
     'finding': 'Some teacher commentary treats disability as a sign of evil and makes broad gender claims. These are guide interpretations, not Reader facts.',
     'handling': 'Use concrete Reader descriptions and actions; do not teach disability or gender as moral character.'},
    {'id': 'TG-07', 'likelihood': 5, 'impact': 2, 'chapters': list(range(7, 13)) + list(range(22, 28)), 'sourcePdfPages': [103, 104, 111, 114, 123, 126],
     'finding': 'Vocabulary counts are uneven in the printed guide: Part II lists wily without exercising it, exercise A has 14 items, and exercise B asks corruption although its bank omits it; Part V has 9 words but 8 items in each fill exercise.',
     'handling': 'Preserve the worksheets and counts, without inventing missing items or answers.'},
]


def cleaned(text):
    return re.sub(r'(?m)^\s*\d+\s*$', '', text).strip()


def main():
    unit = Path(sys.argv[1]).resolve()
    manifest = json.loads((unit / 'unit.json').read_text())
    work = unit / 'work'
    member = manifest['pdfs']['teacherGuide']
    with zipfile.ZipFile(unit / manifest['zip']) as archive:
        pdf_bytes = archive.read(member)
    digest = hashlib.sha256(pdf_bytes).hexdigest()
    cache = work / '.cache'
    cache.mkdir(parents=True, exist_ok=True)
    pdf = cache / ('treasureisland-tg-' + digest[:16] + '.pdf')
    if not pdf.exists():
        pdf.write_bytes(pdf_bytes)
    pages = subprocess.run(['pdftotext', '-layout', str(pdf), '-'], check=True,
                           capture_output=True, text=True).stdout.split('\f')
    if len([p for p in pages if p.strip()]) != 133:
        raise ValueError('Expected the 133-page Marshall guide')
    if not all(s in pages[0] for s in ['Alice R. Marshall', 'Copyright 2003', 'Treasure Island']):
        raise ValueError('Teacher Guide front matter does not match the approved source')

    def page_range(bounds):
        a, b = bounds
        return '\n\n'.join(cleaned(pages[p - 1]) for p in range(a, b + 1))

    def extract_questions(group):
        chapter_ids, section, question_pages, line_counts, mapping = group
        numbered = []
        for pg in range(question_pages[0], question_pages[1] + 1):
            txt = cleaned(pages[pg - 1])
            if pg == question_pages[0]:
                txt = txt[txt.index('Questions'):]
            numbered.extend((pg, line) for line in txt.splitlines())
        starts = []
        for pos, (pg, line) in enumerate(numbered):
            match = re.match(r'^\s*(\d+)(?:\.\s*|\s+)(\S.*)$', line)
            if match:
                starts.append((pos, int(match[1])))
        if [num for _, num in starts] != list(range(1, len(line_counts) + 1)):
            raise ValueError(f'Question numbering changed for guide chapters {chapter_ids}')
        result = {}
        for index, (start, num) in enumerate(starts):
            end = starts[index + 1][0] if index + 1 < len(starts) else len(numbered)
            lines = [(pg, line.strip()) for pg, line in numbered[start:end] if line.strip()]
            qlines = line_counts[index]
            question = ' '.join(line for _, line in lines[:qlines])
            question = re.sub(r'^\d+(?:\.\s*|\s+)', '', question)
            answer = ' '.join(line for _, line in lines[qlines:])
            owner = next(ch for ch, nums in mapping.items() if num in nums)
            item = {
                'id': f'tg-ch{owner:02d}-q{num}', 'originalQuestionNumber': num,
                'guideChapterGroup': chapter_ids, 'question': question,
                'sourcePdfPages': sorted(set(pg for pg, _ in lines)),
                'response': answer if answer else None,
                'responseStatus': 'printed-response' if answer else 'no-printed-answer',
            }
            if 'Answers will vary' in answer or (owner, num) in [(8, 3), (33, 1)]:
                item['responseStatus'] = 'printed-discussion-guidance'
            if (owner, num) in ITEM_NOTES:
                item['note'] = ITEM_NOTES[(owner, num)]
            result[num] = item
        return result

    vocab_text = page_range((103, 105))
    vocab_starts = {roman: re.search(r'(?m)^' + roman + r'\.\s', vocab_text).start()
                    for roman, *_ in PARTS}
    part_data = {}
    for i, (roman, name, first, last, list_pages, exercises, counts) in enumerate(PARTS):
        end = vocab_starts[PARTS[i + 1][0]] if i + 1 < len(PARTS) else len(vocab_text)
        txt = vocab_text[vocab_starts[roman]:end].strip()
        words = [line.split('(')[0].strip() for line in txt.splitlines()[1:] if line.strip()]
        part_data[roman] = {
            'part': roman, 'name': name, 'chapters': [first, last],
            'listPdfPages': list(list_pages), 'exercisePdfPages': list(exercises),
            'words': words, 'exerciseItemCounts': dict(zip(['matching', 'fillA', 'fillB'], counts)),
            'officialExerciseKeys': 0, 'text': txt,
        }

    audit = {
        'guide': {
            'title': 'Teacher’s Guide to The Core Classics Edition of Robert Louis Stevenson’s Treasure Island',
            'author': 'Alice R. Marshall', 'copyrightYear': 2003,
            'publisher': 'Core Knowledge Foundation', 'pdfPages': 133,
            'bytes': len(pdf_bytes), 'sha256': digest, 'zipMember': member,
            'url': 'https://www.coreknowledge.org/wp-content/uploads/2017/01/Core-Classics-Treasure-Island-Teacher-Guide.pdf',
            'license': 'Copyright 2003 Core Knowledge Foundation. Free online teaching resource; resale strictly prohibited. No Creative Commons grant stated.',
            'citedReaderEdition': 'Core Classics edition published in 2000 (guide PDF p.2)',
        },
        'numberedUnitAssessment': None,
        'officialMachineScoringKeys': 0,
        'missingStudyQuestionChapters': [],
        'unansweredStudyQuestions': ['tg-ch01-q4', 'tg-ch06-q4'],
        'vocabulary': [{k: v for k, v in item.items() if k != 'text'} for item in part_data.values()],
        'sharedSections': [
            {'pdfPages': [1, 7], 'contents': 'Credits, contents, writing introduction, Title Search (five printed parenthetical responses), Title Check'},
            {'pdfPages': [86, 95], 'contents': 'Admiral Benbow background, whole-book discussion and Duty essay'},
            {'pdfPages': [96, 98], 'contents': 'Nautical and weapons glossaries; also included in every tg.txt'},
            {'pdfPages': [99, 102], 'contents': 'Acting, pirate rules, drawing, related literature, research, reading/viewing, vocabulary instructions'},
            {'pdfPages': [130, 133], 'contents': 'Stevenson poems and bibliography'},
        ],
        'nearbyActivities': [
            {'chapter': 2, 'pdfPages': [12, 13], 'contents': 'Pesky Punctuation'},
            {'chapter': 4, 'pdfPages': [18, 18], 'contents': 'Courage and the Golden Mean'},
            {'chapter': 14, 'pdfPages': [38, 45], 'contents': 'Visual imagery, comparisons, similes/metaphors, sound imagery, onomatopoeia'},
            {'chapter': 34, 'pdfPages': [82, 85], 'contents': 'Weeding Out Unnecessary Words, exercises 1 and 2 (10 items each; no keys)'},
        ],
        'findings': FINDINGS,
        'chapters': [],
    }
    shared = ['Teacher Guide supplementary material; original wording retained.\n'
              'These whole-book teacher resources are not extra Reader facts or chapter scoring keys.']
    for section in audit['sharedSections']:
        bounds = section['pdfPages']
        shared.append(f'=== GUIDE PDF pp. {bounds[0]}–{bounds[1]}: {section["contents"]} ===\n' + page_range(bounds))
    (work / 'guide-shared.txt').write_text('\n\n'.join(shared) + '\n')

    for group in GROUPS:
        chapter_ids, section, qpages, _, mapping = group
        questions = extract_questions(group)
        for n in chapter_ids:
            chapter = next(c for c in manifest['chapters'] if c['n'] == n)
            selected = [questions[q] for q in mapping[n]]
            part = next(data for data in part_data.values() if data['chapters'][0] <= n <= data['chapters'][1])
            numtext = ', '.join(str(q) for q in mapping[n])
            printed = [item for item in selected if item['response'] is not None]
            substantive = [item for item in printed if item['response'] != 'Answers will vary.']
            out = work / f'ch{n:02d}'
            out.mkdir(parents=True, exist_ok=True)
            heading = (f'Treasure Island — Chapter {n}: {chapter["title"]}\n'
                       f'Part {part["part"]}: {part["name"]}\n'
                       'Teacher Guide: Alice R. Marshall, 2003 (not a Creative Commons guide).\n'
                       f'This chapter uses original study question number(s) {numtext} from guide chapter group '
                       + ', '.join(map(str, chapter_ids)) + '.\n'
                       'The whole original guide section follows for context; other chapters\' questions are not assigned here.\n'
                       'The guide has inline study responses but NO keyed MC/TF unit assessment and NO vocabulary exercise answer key.\n'
                       'Guide references to Reader page numbers may be inconsistent; the current Reader and manifest control.\n')
            notes = [f'Question {it["originalQuestionNumber"]}: {it["note"]}' for it in selected if it.get('note')]
            if notes:
                heading += '\nSOURCE CAUTIONS:\n' + '\n'.join(notes) + '\n'
            tg = heading + f'\n=== ORIGINAL GUIDE SECTION (PDF pp. {section[0]}–{section[1]}) ===\n' + page_range(section)
            if n == 1:
                tg += '\n\n=== OPTIONAL OPENING TITLE ACTIVITIES (PDF pp. 5–7) ===\n' + page_range((5, 7))
            tg += '\n\n=== VOCABULARY INSTRUCTIONS (PDF p. 102; exercises have no printed key) ===\n' + page_range((102, 102))
            tg += '\n\n=== VOCABULARY LIST FOR THIS PART ===\nVocabulary Words from Treasure Island\n\n' + part['text']
            exa, exb = part['exercisePdfPages']
            tg += f'\n\n=== ORIGINAL UNKEYED VOCABULARY EXERCISES (PDF pp. {exa}–{exb}) ===\n' + page_range((exa, exb))
            tg += '\n\n=== SHARED GUIDE GLOSSARIES (PDF pp. 96–98) ===\n' + page_range((96, 98))
            tg += '\n\nOther whole-book activities and commentary are preserved in work/guide-shared.txt; see work/readme-sources.md for scope.\n'
            (out / 'tg.txt').write_text(tg)

            keys = {
                'source': f'Alice R. Marshall (2003), Treasure Island Teacher Guide, PDF pp. {qpages[0]}–{qpages[1]}; original numbered questions {numtext}.',
                'answers': {},
                'scoringKeyNote': 'No official numbered MC/TF assessment or vocabulary exercise answer key is printed. Open responses below are verbatim guide text, not machine-scoring keys. Do not infer option indexes or fill answers.',
                'studyResponses': {it['id']: it for it in printed},
                'unansweredStudyQuestions': [it for it in selected if it['response'] is None],
                'studyQuestionCount': len(selected),
                'printedStudyResponseCount': len(printed),
                'substantivePrintedStudyResponseCount': len(substantive),
                'officialScoringKeyCount': 0,
            }
            (out / 'keys.json').write_text(json.dumps(keys, indent=2, ensure_ascii=False) + '\n')
            assessment = (
                'Teacher Guide verified: Alice R. Marshall, 2003, 133 PDF pages.\n'
                'This guide has no numbered multiple-choice/true-false Unit Assessment and no vocabulary exercise answer key.\n'
                f'Chapter {n} has {len(selected)} assigned study question(s) (original number(s) {numtext}) on guide PDF pp. {qpages[0]}–{qpages[1]}.\n'
                f'{len(printed)} printed study response(s), of which {len(substantive)} contain more than "Answers will vary."\n'
                'The unmodified source section is in tg.txt; verbatim sourced study responses and missing-answer flags are in keys.json.\n'
                'Any new MC, Fact or Fib, or filled vocabulary item must be Reader-based Practice with verbatim Reader evidence, not an invented official key.\n')
            (out / 'assessment.txt').write_text(assessment)
            report_path = out / 'report.txt'
            report = report_path.read_text()
            report = report.split("\nTeacher's Guide", 1)[0].rstrip()
            report += ("\n\nTeacher's Guide verified by treasureisland profile: Alice R. Marshall, 2003.\n"
                       f'Guide section PDF pp. {section[0]}–{section[1]}; assigned original question(s): {numtext}.\n'
                       f'Study questions: {len(selected)}; printed responses: {len(printed)}; official machine-scoring keys: 0.\n'
                       'No CKLA-style activity-page answer key, timeline cards, or numbered Unit Assessment occurs in this Core Classics guide.\n'
                       f'Part {part["part"]} vocabulary: unkeyed exercises PDF pp. {exa}–{exb}.\n'
                       'Full guide coverage and source cautions: work/readme-sources.md and work/guide-audit.json.\n')
            report_path.write_text(report)
            audit['chapters'].append({
                'n': n, 'title': chapter['title'], 'part': part['part'],
                'readerPages': chapter['readerPages'], 'guideChapterGroup': chapter_ids,
                'guideSectionPdfPages': list(section), 'studyQuestionPdfPages': list(qpages),
                'originalQuestionNumbers': mapping[n], 'studyQuestions': selected,
                'printedStudyResponseCount': len(printed),
                'substantivePrintedStudyResponseCount': len(substantive),
                'officialScoringKeyCount': 0,
                'vocabularyExercisePdfPages': part['exercisePdfPages'],
                'vocabularyExerciseItemCounts': part['exerciseItemCounts'],
            })
            print(f'ch{n:02d}: guide pp.{section[0]}–{section[1]}, Q{numtext}; '
                  f'{len(selected)} questions / {len(printed)} printed responses / 0 scoring keys')

    audit['studyQuestionCount'] = sum(len(c['studyQuestions']) for c in audit['chapters'])
    audit['printedStudyResponseCount'] = sum(c['printedStudyResponseCount'] for c in audit['chapters'])
    audit['substantivePrintedStudyResponseCount'] = sum(c['substantivePrintedStudyResponseCount'] for c in audit['chapters'])
    (work / 'guide-audit.json').write_text(json.dumps(audit, indent=2, ensure_ascii=False) + '\n')
    print(f'Wrote 34 tg.txt/keys.json/assessment.txt/report.txt files; {audit["studyQuestionCount"]} study questions, '
          f'{audit["printedStudyResponseCount"]} printed responses. Whole-book materials: guide-shared.txt.')


if __name__ == '__main__':
    main()
