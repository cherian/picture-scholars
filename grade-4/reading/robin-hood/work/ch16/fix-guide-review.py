#!/usr/bin/env python3
"""Correct align.py's unscoped duplicate-number TG display, without changing checks."""
import json,re
from pathlib import Path
W=Path(__file__).resolve().parent
chapter=W.parent.parent/'ch16-another-shooting-match'
data=json.loads((chapter/'data.js').read_text().removeprefix('window.LESSON = ').strip().rstrip(';'))
tg=(W/'tg.txt').read_text()
study,discussion=tg.split('QUESTIONS FOR FURTHER DISCUSSION',1)
discussion=discussion.split('=== VOCABULARY',1)[0]
sections={'STUDY QUESTIONS FOR CHAPTER 16':study,'QUESTIONS FOR FURTHER DISCUSSION':discussion}
norm=lambda s:re.sub(r'[^a-z0-9]','',s.lower())
review=(W/'review.txt').read_text()
for q in data['qa']['items']:
    body=sections[q['tgSection']]
    questions=dict((int(n),' '.join(t.split())) for n,t in re.findall(r'(?ms)^\s*(\d+)\.\s*(.*?)(?=^\s*\d+\.\s|\Z)',body))
    original=questions[q['tgq']]
    assert norm(original)==norm(q['q']),q['id']
    pattern=rf'(?ms)(^\[{re.escape(q["id"])}\].*?^   TEACHER GUIDE ORIGINAL: )[^\n]*'
    review,count=re.subn(pattern,lambda m:m.group(1)+f'{q["tgq"]}. '+original,review,count=1)
    assert count==1,q['id']
(W/'review.txt').write_text(review)
print('TG review references verified against section-qualified Guide questions: 10/10.')
