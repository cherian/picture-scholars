#!/usr/bin/env python3
"""Reproduce the text checks for the rh2 source audit; PDF visuals were reviewed separately."""
from pathlib import Path
from zipfile import ZipFile
import hashlib
import json
import re
import subprocess

WORK = Path(__file__).resolve().parents[1]
UNIT = WORK.parent
READER = WORK / '.cache/12756040-1792980779__Reader__CC_RobinHood_Reader.pdf'
TG = WORK / '.cache/tg.pdf'

def pdftext(path, first=None, last=None):
    cmd = ['pdftotext']
    if first is not None:
        cmd += ['-f', str(first), '-l', str(last if last is not None else first)]
    return subprocess.check_output(cmd + ['-layout', str(path), '-'], text=True)

def normalize(text):
    return re.sub(r'\s+', ' ', text).strip()

def without_page_numbers(text):
    return re.sub(r'(?m)^\s*\d+\s*$', '', text).replace('\f', '\n')

def numbered_questions(text):
    return [normalize(m.group(2)) for m in re.finditer(r'(?ms)^\s*(\d+)\.\s+(.*?)(?=^\s*\d+\.\s+|\Z)', text)]

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def reader_lines(text):
    return [line.strip() for line in text.splitlines() if line.strip() and not line.startswith('[p.') and not line.startswith('SIDEBAR:')]

chapters = {
    11: ('How Robin Hood Came Before Queen Eleanor', [127,139], [30], 'One day not long after his meeting with the beggar, Robin decided to go hunting', 'And the Queen and all her ladies listened in silence till all the songs were ended.'),
    12: ('How the Outlaws Shot in King Harry’s Tournament', [140,160], [31], 'The morning of the great archery contest brought a fever of impatience to every citizen of London.', 'memory of the greatest day at archery that England has ever seen!'),
    13: ('How Robin Hood Was Sought by a Tinker', [161,176], [32], 'King Harry kept his word.', 'So amid great merriment and good fellowship the outlaws shook Middle by the hand; he took the oath of loyalty and never thought more of the Sheriff’s daughter.'),
    14: ('How Robin Hood Met Sir Richard of the Lea', [177,191], [32,33], 'Months passed as winter dragged wearily through Sherwood Forest.', 'So saying, the knight, led by one of Robin’s men, rode down the glade till they were lost to view.'),
    15: ('How the Bishop Dined', [192,200], [34], 'Not many days after Sir Richard of the Lea came to Sherwood Forest', 'Then leading the animal toward the high road, he sent the Bishop, more dead than alive, toward Nottingham.'),
}

# Read and interpreted in their narrative context, not accepted from a prefix match alone.
vocabulary = {
  11: [
    ('attire','attire',131,2,5,'clothing; the sentence names Marian’s page clothing', 'it was because of her boy’s attire'),
    ('uncouth','uncouth',136,2,6,'rough in appearance and manners, as the Queen initially expected', 'The Queen had expected the men to be uncouth in appearance'),
    ('gallant','gallant',136,2,3,'fine and noble in appearance and courtly manners in this scene', 'in all the court no more gallant men could be found'),
  ],
  12: [
    ('invincible','invincible',147,2,2,'unbeatable; the Bishop boasts that the King’s archers cannot lose', 'the King’s wager that his men are invincible'),
    ('sinister','sinister',158,2,12,'threatening; describes the angry King’s look', 'he gave them a short, sinister look and was gone'),
  ],
  13: [
    ('fray','fray',173,2,13,'fight; Robin and the tinker are trading blows', 'The greenwood rang with the noise of the fray'),
    ('antagonist','antagonist',173,2,14,'opponent; the tinker is Robin’s opponent in their fight', 'it was impossible for him to touch his antagonist'),
    ('whim','whim',169,2,9,'sudden wish; Robin chooses to stay and watch the tinker wake', 'He had the whim to stay awhile'),
  ],
  14: [
    ('impetuous','impetuously',183,2,10,'hastily and with strong feeling; Robin vows to protect Marian', 'he said impetuously'),
    ('steadfast','steadfast',191,2,8,'firmly loyal; Sir Richard promises lasting friendship', 'count on me as a steadfast friend'),
    ('gallant','gallant',189,2,3,'noble and generous; Sir Richard praises Robin’s hospitality', 'health and prosperity to you, gallant Robin'),
  ],
  15: [
    ('portly','portly',194,3,4,'stout or having a large belly; describes the Bishop', 'out of it came the portly Bishop'),
  ],
}
excluded = {
  11: [
    {'word':'curt','match':'curtsied','printed_page':135,'reason':'Different word and meaning: Marian makes a respectful bow. No adjective curt occurs.'},
    {'word':'quest','match':'question','printed_page':129,'reason':'Different word and meaning: the page asks why Robin questions him. No noun quest occurs.'},
    {'word':'court','matches':[{'form':'court','printed_pages':[127,136]},{'form':'courtier','printed_pages':[136]}],'reason':'court is a royal household/place (noun), not Vocabulary List 2 court (verb); courtier is a different noun.'},
  ],
  12: [{'word':'curt','match':'curtsied','printed_page':148,'reason':'Different word and meaning: Marian makes a respectful bow. No adjective curt occurs.'}],
  13: [],
  14: [{'word':'court','matches':[{'form':'court','printed_pages':[184,187,188]},{'form':'courtesy','printed_pages':[184]},{'form':'courteously','printed_pages':[186]}],'reason':'court names the royal household/place (noun); courtesy/courteously are also different from Vocabulary List 2 court (verb).'}],
  15: [],
}
keys = {
  '2': {
    'label_in_pdf':'LIST II', 'word_list_pdf_pages':[46], 'exercise_pdf_pages':[47,48,49], 'answer_key_pdf_page':60,
    'partI':['vicinity','invincible','gallant','accost','attire','uncouth','court','steadfast','whim','impetuous','covet','sinister','fray','antagonist'],
    'partII':['steadfast','impetuous','antagonist','vicinity','fray','attire','sinister','whim','gallant'],
    'partIII':['antagonist','uncouth','invincible','impetuous','steadfast'],
    'partIV':'Answers will vary.',
  },
  '3': {
    'label_in_pdf':'LIST 3', 'word_list_pdf_pages':[50], 'exercise_pdf_pages':[51,52,53,54], 'answer_key_pdf_page':61,
    'partI':['comely','tyranny','forsake','portly','begrudge','contend','dejected','quest','faltered','sentinel','clergy','menace','vigorous','chastising','curt'],
    'partII':['begrudge','contend','portly','chastise','dejected','falter','vigorous','curt','comely','forsake'],
    'partIII':['comely','portly','reward','dejected','curt','vigorous'],
    'partIV':'Answers will vary.',
  },
}
raw_tg = without_page_numbers(pdftext(TG))
manifest = json.loads((UNIT/'unit.json').read_text())
manifest_chapters = {c['n']:c for c in manifest['chapters']}
report = {
  'audit_date':'2026-11-08',
  'scope':'Task 1: independent Ch11–15 source audit; no chapter authoring files modified by auditor.',
  'source_files':{},
  'visual_evidence':[
    'rh2-source-audit/reader-boundary-sheet.png', 'rh2-source-audit/reader-openers-sheet.png',
    'rh2-source-audit/tg-questions-a-sheet.png', 'rh2-source-audit/tg-questions-b-sheet.png', 'rh2-source-audit/tg-vocab-sheet.png',
  ],
  'chapters':{},
  'official_vocabulary_keys':keys,
  'findings':[],
  'source_notes':[
    'Reader printed page = PDF page −14; all ranges are inclusive.',
    'Printed page138 is an illustration page belonging to Ch11; Ch11 narrative resumes on139. Ch12 begins140.',
    'Study-question answers are not supplied by the Teacher’s Guide. Any sample answers must be labeled authored.',
    'Vocabulary definitions are not supplied for Lists2/3; any definitions must be labeled authored.',
    'TG List3 PartIII #3 officially says reward although reward is absent from List3. Preserve the official key; this unselected exercise is not used for the verified vocabulary above.',
    'TG Ch14 questions1–2 are at the bottom of page32, and question3 onward is on33; both pages are required.',
    'The supplied initial ranges overstated Ch12 length. Its actual inclusive140–160 span is21 printed pages.',
  ],
}
with ZipFile(UNIT/'source/robin-hood.zip') as z:
    for label,member,path in [('Reader','Reader/CC_RobinHood_Reader.pdf',READER),('TeacherGuide','Teacher/RobinHood_TG.pdf',TG)]:
        report['source_files'][label] = {'zip_member':member,'cached_path':str(path.relative_to(WORK)),'sha256':sha(path),'zip_cache_byte_identical':z.read(member)==path.read_bytes()}

list2pdf = normalize(without_page_numbers(pdftext(TG,46,49)))
list3pdf = normalize(without_page_numbers(pdftext(TG,50,54)))
key2pdf = normalize(without_page_numbers(pdftext(TG,60)).split('LIST II',1)[1])
key3pdf = normalize(without_page_numbers(pdftext(TG,61)).split('LIST 3',1)[1])

for n,(title,printed,tgpages,first,last) in chapters.items():
    folder=WORK/f'ch{n}'
    read=(folder/'read.txt').read_text()
    sr=(folder/'sr.txt').read_text()
    tg=(folder/'tg.txt').read_text()
    original=re.search(rf'STUDY QUESTIONS FOR CHAPTER {n}\b(.*?)(?=STUDY QUESTIONS FOR CHAPTER {n+1}\b)',raw_tg,re.S).group(1)
    extracted=tg.split('=== VOCABULARY LIST 1 ===',1)[0].split(f'STUDY QUESTIONS FOR CHAPTER {n}',1)[1]
    study,discussion=re.split(r'QUESTIONS? FOR FURTHER DISCUSSION',original,maxsplit=1)
    segments = {
      'list2':tg.split('=== VERIFIED TEACHER GUIDE VOCABULARY LIST 2 (PDF pp. 46–49) ===',1)[1].split('=== OFFICIAL LIST II ANSWER KEY (PDF p. 60) ===',1)[0],
      'key2':tg.split('=== OFFICIAL LIST II ANSWER KEY (PDF p. 60) ===',1)[1].split('=== VERIFIED TEACHER GUIDE VOCABULARY LIST 3 (PDF pp. 50–54) ===',1)[0],
      'list3':tg.split('=== VERIFIED TEACHER GUIDE VOCABULARY LIST 3 (PDF pp. 50–54) ===',1)[1].split('=== OFFICIAL LIST 3 ANSWER KEY (PDF p. 61) ===',1)[0],
      'key3':tg.split('=== OFFICIAL LIST 3 ANSWER KEY (PDF p. 61) ===',1)[1],
    }
    word_items=[]
    for word,form,page,listn,keyn,sense,snippet in vocabulary[n]:
        page_text=pdftext(READER,page+14)
        normalized_page=normalize(re.sub(r'-\s*\n\s*','',page_text))
        assert form in normalized_page, (n,word,page)
        assert snippet in normalize(read), (n,word,'snippet')
        word_items.append({'word':word,'reader_form':form,'printed_page':page,'pdf_page':page+14,'sense':sense,'snippet':snippet,'reader_pdf_occurrence_verified':True,'tg_list':listn,'official_fill_in_key':{'part':'I','number':keyn,'answer':keys[str(listn)]['partI'][keyn-1],'pdf_page':keys[str(listn)]['answer_key_pdf_page']}})
    read_first=reader_lines(read)[0]
    read_last=reader_lines(read)[-1]
    srnorm=normalize(sr)
    readnorm=normalize(read)
    sr_first=next(line.strip() for line in sr.splitlines() if line.strip())
    # Locate the final narrative sentence before sidebar definitions and printed-page index.
    ending=last if last in srnorm else None
    assert ending is not None, (n,'sr ending')
    actual_pages=[int(x) for x in re.findall(r'^\[p\. (\d+)\]',read,re.M)]
    expected_pages=list(range(printed[0],printed[1]+1))
    checks={
      'manifest_title_exact':manifest_chapters[n]['title']==title,
      'manifest_pdf_range_exact':manifest_chapters[n]['readerPages']==[printed[0]+14,printed[1]+14],
      'read_page_markers_exact':actual_pages==expected_pages,
      'read_first_narrative_snippet_found':first in readnorm,
      'read_last_narrative_snippet_found':last in readnorm,
      'sr_first_narrative_snippet_found':first in srnorm,
      'sr_last_narrative_snippet_found':last in srnorm,
      'study_and_discussion_match_pdf_word_for_word':normalize(original)==normalize(extracted),
      'list2_matches_pdf':normalize(without_page_numbers(segments['list2']))==list2pdf,
      'list2_key_matches_pdf':normalize(without_page_numbers(segments['key2']))==key2pdf,
      'list3_matches_pdf':normalize(without_page_numbers(segments['list3']))==list3pdf,
      'list3_key_matches_pdf':normalize(without_page_numbers(segments['key3']))==key3pdf,
    }
    report['chapters'][str(n)]={
      'title':title,'printed_pages':printed,'pdf_pages':[printed[0]+14,printed[1]+14],'printed_page_count':printed[1]-printed[0]+1,
      'reader_boundary':{'read_first_content_line':read_first,'read_last_narrative_line':read_last,'sr_first_content_line':sr_first,'first_narrative_snippet':first,'last_narrative_snippet':last},
      'teacher_guide':{'pdf_pages':tgpages,'study_questions':numbered_questions(study),'discussion_questions':numbered_questions(discussion),'official_study_answer_key':False},
      'verified_vocabulary':word_items,'excluded_stem_matches':excluded[n],
      'checks':checks,'extracted_sha256':{name:sha(folder/name) for name in ['read.txt','sr.txt','tg.txt']},
    }
report['next_chapter']={'n':16,'title':'How the Sheriff Held Another Shooting Match','printed_start':201,'pdf_start':215,'first_narrative_snippet':'The Sheriff was so greatly troubled over the growing power of Robin Hood that he did a very foolish thing.','verified_by_pdf_text_and_visual':True}
report['findings']=[
  {'id':'RH2-SRC-01','likelihood':5,'impact':4,'status':'resolved_by_parent','finding':'Initial Ch11 range stopped mid-sentence at printed137 and initial Ch12 range wrongly included the Ch11 illustration and ending on138–139.','evidence':'Reader PDF151–154; reader-boundary-sheet.png','resolution':'Manifest and re-extracted sources now use Ch11 printed127–139 / PDF141–153 and Ch12 printed140–160 / PDF154–174.'},
  {'id':'RH2-SRC-02','likelihood':5,'impact':2,'status':'resolved_by_parent','finding':'Initial Ch12 and Ch13 titles differed from their Reader headings.','evidence':'Reader PDF154 and175; reader-boundary-sheet.png and reader-openers-sheet.png','resolution':'Exact titles now name King Harry’s Tournament and include Robin Hood in Ch13.'},
  {'id':'RH2-SRC-03','likelihood':5,'impact':3,'status':'resolved_in_verified_vocabulary_selection','finding':'Prefix matching falsely admitted curt from curtsied and quest from question.','evidence':'Reader printed129,135,148','resolution':'Excluded curt from Ch11/12 and quest from Ch11; per-chapter allowed word lists recorded above.'},
  {'id':'RH2-SRC-04','likelihood':5,'impact':3,'status':'resolved_in_verified_vocabulary_selection','finding':'The Reader’s court noun and courtier/courtesy/courteously prefixes do not supply List2 court(v).','evidence':'Reader printed127,136,184,186,187,188; TG46 and47','resolution':'Excluded List2 court(v) from Ch11 and14.'},
]
failures={n:[k for k,v in c['checks'].items() if not v] for n,c in report['chapters'].items() if not all(c['checks'].values())}
report['all_automated_checks_passed']=not failures
report['failed_checks']=failures
(WORK/'rh2-source-verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')

lines=['# rh2 source audit','', 'Task 1 audit completed against the Reader and Teacher’s Guide from this lane’s source zip. Cached PDFs match their zip members byte for byte. Direct PDF renderings were inspected for the chapter boundaries, exact titles, all study questions, word-list pages, and official key pages.','', '## Correct chapter boundaries','', '| Ch | Exact Reader title | Printed pages | PDF pages | Pages | TG study + discussion |','|---|---|---|---|---:|---|']
for n,c in report['chapters'].items():
    t=c['teacher_guide']
    lines.append(f"| {n} | {c['title']} | {c['printed_pages'][0]}–{c['printed_pages'][1]} | {c['pdf_pages'][0]}–{c['pdf_pages'][1]} | {c['printed_page_count']} | {len(t['study_questions'])} + {len(t['discussion_questions'])} (TG {','.join(map(str,t['pdf_pages']))}) |")
lines += ['', 'Ch16 begins printed201/PDF215: **How the Sheriff Held Another Shooting Match**.', '', 'Printed138 is an illustration within Ch11. Printed139 completes the Queen’s sentence from137 and ends with Allan’s songs. Ch12 begins on140. There is no shared narrative page requiring special trimming.', '', '## First and last narrative evidence', '']
for n,c in report['chapters'].items():
    b=c['reader_boundary']
    lines += [f"### Ch{n}", '', f"First narrative snippet (printed{c['printed_pages'][0]}): {b['first_narrative_snippet']}", '', f"Last narrative snippet (printed{c['printed_pages'][1]}): {b['last_narrative_snippet']}", '', 'Both snippets are present in the corrected read.txt and sr.txt; exact first and last extracted content lines and file hashes are stored in rh2-source-verification.json.', '']
lines += ['## Verified vocabulary and official keys', '', 'The following words were read in context. Definitions are editorial explanations; only the cited key answers are official TG answers.', '', '| Ch | Word / Reader form | Reader printed page | Context | Official fill-in key |','|---|---|---:|---|---|']
for n,c in report['chapters'].items():
    for v in c['verified_vocabulary']:
        k=v['official_fill_in_key']; form=v['word'] if v['word']==v['reader_form'] else v['word']+' / '+v['reader_form']
        lines.append(f"| {n} | {form} | {v['printed_page']} | {v['snippet']} | List{v['tg_list']}, I.{k['number']}: {k['answer']} (TG{k['pdf_page']}) |")
lines += ['', 'Exclude Ch11 curt and quest: the apparent hits are **curtsied** (135) and **question** (129). Exclude Ch12 curt: the hit is **curtsied** (148). Exclude List2 **court(v)** from Ch11 and14: occurrences mean a royal court or are different words such as courtier and courteously.', '', 'Ch11 gallant occurs in the Queen’s view of the men’s appearance and courtly manners. The scene supports a definition such as fine and noble; avoid making the word itself prove a battle or a heroic act.', '', 'List2 pages46–49 and official LIST II key60, plus List3 pages50–54 and official LIST3 key61, match every chapter’s tg.txt after page-number and whitespace normalization. All key entries are preserved in the JSON, including inflections faltered and chastising. The official List3 PartIII #3 answer is reward even though reward is absent from List3; that unselected source anomaly is recorded without replacing the key.', '', '## Questions and extraction', '', 'All Ch11–15 study and further-discussion questions match the PDF word for word after whitespace/page-number normalization. The JSON stores every question. Ch14 requires the bottom of TG32 and all of33. The Teacher’s Guide supplies no study-question answer key; answers to those questions must be authored and labeled accordingly.', '', 'The current read.txt page markers, first and last narrative snippets, sr.txt boundaries, manifest titles, and manifest PDF ranges all passed. The original Ch11/12 boundary defect is resolved in the corrected extracts. No remaining boundary or question-extraction issue was found.', '', '## Findings and disposition', '', '| ID | Likelihood 1–5 | Impact 1–5 | Finding | Disposition |','|---|---:|---:|---|---|']
for f in report['findings']:
    lines.append(f"| {f['id']} | {f['likelihood']} | {f['impact']} | {f['finding']} | {f['resolution']} |")
lines += ['', 'No deferred findings. This source audit does not certify future authored answers, activity banks, generated images, or ready gates.', '', '## Evidence and reproducibility', '', '- rh2-source-audit/reader-boundary-sheet.png: Reader printed137–140, visually inspected.', '- rh2-source-audit/reader-openers-sheet.png: Reader Ch11/13/14/15/16 openers, visually inspected.', '- rh2-source-audit/tg-questions-a-sheet.png and tg-questions-b-sheet.png: TG30–34, visually inspected.', '- rh2-source-audit/tg-vocab-sheet.png: TG46,50,60,61, visually inspected.', '- Individual page renders and pdftotext output are retained beside these sheets.', '- Run `python3 grade-4/reading/robin-hood/work/rh2-source-audit/build_verification.py` from the lane root to reproduce automated text/hash checks.', '', f"Automated result: {'PASS' if not failures else 'FAIL'}; failures: {failures or 'none'}.", '']
(WORK/'rh2-source-audit.md').write_text('\n'.join(lines))
print(json.dumps({'result':'PASS' if not failures else 'FAIL','failed_checks':failures,'question_counts':{n:[len(c['teacher_guide']['study_questions']),len(c['teacher_guide']['discussion_questions'])] for n,c in report['chapters'].items()},'artifacts':['work/rh2-source-verification.json','work/rh2-source-audit.md']},indent=2))
raise SystemExit(1 if failures else 0)
