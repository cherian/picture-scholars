# Chapter 16 content source review

Agent source review completed before image generation. No human is available during this run.

- Reader: printed pp. 116–123, PDF pp. 122–129. `read.txt` was built by splitting the heading-trimmed `sr.txt` into the exact physical-page blocks; text identity asserted after whitespace normalization.
- Teacher Guide native CKHG extraction: heading check OK. No activity page. Seven core Reader vocabulary entries, including hold court; TG derivatives duke/duchy/annulment are not separate Reader cards.
- Unit Assessment Q20: exact question and options on TG printed p. 194/PDF 200, official answer b on printed p. 214/PDF 220. Both source-page renders inspected. Timeline Image Card supplies 1154 and is appended to tg.txt.
- Panel plan: Queen of France 9; End of a Royal Marriage 4; Queen of England 10; Royal Rivals 4; King Richard I 9 = 36 pictures. No maps are used.
- Study plan: 20 Boss questions, 12 Fact or Fib, 3 questions in each of 5 checkpoints, 10 fill-ins (longest option 5 letters), 7 vocabulary cards and matching, 3 cause/effect pairs, 8 Q&A of which 4 core, 4 deep levels, badge.
- Read the complete review.txt and checked all 20 marked quiz answers, 12 Fact/Fib answers, fill-ins, Q&A samples, cause/effect links, and deep premises against the Reader. The unit-test answer is b. No unresolved content finding remains from this agent review.
- One exact Reader quotation spans pp. 121–122 after “one”; the image caption/page furniture interrupts raw extraction before “problem.” Inspected PDF pp. 127–128 and recorded the precise book exception without changing words.
- Reader p. 122 map caption says these wars began in 638; TG gives the later period of papal campaigns. The chapter does not teach or quiz that disputed start-date caption. It uses the Reader's crusade definition and account of Richard.
- The TG infers that Eleanor found Louis dull; the Reader says he was less bold and dashing. The authored samples keep the Reader wording and say Henry might have influenced the annulment, preserving uncertainty about whether she sought a new husband.
- Reused named shared tokens ELEANOR, HENRYII, LOUIS, RICHARD, JOHN with explicit age/crown overrides. Scenes specify period architecture, no active violence, and exact family count in panel 16 (two parents plus eight children, five boys and three girls).

Validation: extract.py exit 0; align.py exit 0 (one verified page-break exception); qa-check.py exit 0 (8 Q&A, 25 source sentences). Content review, pictures, page layout, study.js, qa.js, ready.py, and commits await root integration.

## Content-review fixes

- F1 (likelihood 5, impact 3): replaced unsupported drum ability fib with an age claim contradicted directly by Reader p. 117. New id `tf-marriage-age`: sixteen is false; source says fifteen.
- F3 (likelihood 5, impact 2): panel 6 citation is now pp. 117–118, covering both the marriage caption and land-rather-than-love bubble.
- F2 (likelihood 5, impact 2 as reported): timeline remains unchanged pending root resolution; official Timeline Image Card contains 1154.
- Rebuilt and reran align.py and qa-check.py: both passed. Checkpoints remain exactly three questions per section. No pictures generated.

- F2 final root decision: removed the displayed timeline and timelineYears; retained exact official 1154 card in keys.json officialTimelineCards, displayed:false, reason date absent from this Reader chapter. Existing tg.txt/report source evidence retained. All three review findings now addressed. Rebuilt and reran align.py/qa-check.py: both passed; content frozen for review.

- Second review F1 (likelihood 4, impact 3): completed qa-england with the explicit result that Henry became king and Eleanor became queen. Added its checklist point with pp. 119–120 and the exact p. 120 sentence about their rule to qa-evidence.json. Rebuilt; align.py and qa-check.py passed (8 Q&A, 26 evidence sentences). Reread the final model/checklist in review.txt and checked against pp. 119–120; content frozen again.
