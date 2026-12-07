# Treasure Island source coverage and setup audit

Book: Robert Louis Stevenson, *Treasure Island*, abridged Core Classics Reader, `Reader/CC_TreasureIsland_Reader_W1.pdf`. Current Reader PDF page = printed page + 16. The chapter narrative ends at printed p.255; the Biography begins on printed p.256 and is excluded. `unit.json` controls the whole-page chapter ranges.

Guide: Alice R. Marshall, *Teacher’s Guide to The Core Classics Edition of Robert Louis Stevenson’s Treasure Island* (Core Knowledge Foundation, copyright **2003**, 133 PDF pages, 246,426 bytes). The copyright year is printed on PDF p.1; it is not the 2017 URL-folder year or the PDF creation year. Source: https://www.coreknowledge.org/wp-content/uploads/2017/01/Core-Classics-Treasure-Island-Teacher-Guide.pdf. This is the only guide in this unit’s zip. It is a free online teaching resource with resale prohibited; it does **not** state a Creative Commons grant and is excluded from the Reader’s CC license.

The guide identifies the 2000 Core Classics edition on PDF p.2. Its references to Reader page numbers are inconsistent, especially around Chapters 24–27 and the vocabulary quotations. All guide page numbers below mean **guide PDF pages**; current Reader citations must be checked against this Reader.

## Chapter coverage

Every chapter has guide study questions. **Chapters with no guide study questions: none.** The 113 questions have 111 printed responses; one response (shared Chapters 19–20 Q7, assigned to Chapter 20) says only “Answers will vary,” so 110 responses contain substantive guidance. Chapters 1 Q4 and 6 Q4 have no printed answer. There are **0 official machine-scoring keys in every chapter**: no numbered MC/TF Unit Assessment and no vocabulary worksheet answer key is printed.

`keys.json` stores unmodified printed open responses under `studyResponses`, with original question numbers and guide PDF provenance. `answers` remains `{}`. Printed discussion guidance is not an exclusive scoring key. Any added MC, Fact or Fib or fill-in uses Reader-based `src:"Practice"` and verbatim Reader evidence; do not infer an official answer key from a worksheet. Questions with no substantive answer, and chosen answers to open discussion questions, require `modelSrc:"sample"` and `qa-evidence.json`.

Original question numbers are kept within each guide chapter group. Each `tg.txt` contains the complete original section for context, a notice specifying this chapter’s assigned questions, its part’s vocabulary list and exercises, and the common glossaries. The rest of the shared chapter group is context, not extra questions assigned to this chapter. Where guide questions are too few for the authored page’s requirements, add labeled Reader-based Practice rather than borrowing another chapter’s questions.

| Reader chapter | Guide section (PDF) | Assigned study questions (PDF) | Part vocabulary exercises (PDF) | Printed study responses / questions; scoring keys |
|---|---|---|---|---|
| 1. The Old Sea Dog at the “Admiral Benbow” | 8–10 | Q1, 2, 3, 4 (p. 10) | I: 106–110 | 3/4; **0**; no answer Q4 |
| 2. Black Dog Appears and Disappears | 11–13 | Q1, 2, 3 (p. 11) | I: 106–110 | 3/3; **0** |
| 3. The Black Spot | 14–15 | Q1, 2, 3, 4, 5 (p. 15) | I: 106–110 | 5/5; **0** |
| 4. The Sea Chest | 16–18 | Q1, 2, 3, 4, 5 (p. 17) | I: 106–110 | 5/5; **0** |
| 5. The Last of the Blind Man | 19–20 | Q1, 2, 3, 4 (p. 20) | I: 106–110 | 4/4; **0** |
| 6. The Captain’s Papers | 21–22 | Q1, 2, 3, 4 (p. 22) | I: 106–110 | 3/4; **0**; no answer Q4 |
| 7. I Go to Bristol | 23–24 | Q1, 2, 3 (p. 24) | II: 111–116 | 3/3; **0** |
| 8. At the Sign of the “Spyglass” | 25–26 | Q1, 2, 3 (p. 26) | II: 111–116 | 3/3; **0** |
| 9. Powder and Arms | 27–28 | Q1, 2, 3, 4 (p. 28) | II: 111–116 | 4/4; **0** |
| 10. The Voyage | 29–30 | Q1, 2, 3 (p. 30) | II: 111–116 | 3/3; **0** |
| 11. What I Heard in the Apple Barrel | 31–33 | Q1, 2, 3, 4, 5, 6, 7 (p. 33) | II: 111–116 | 7/7; **0** |
| 12. Council of War | 34–35 | Q1 (p. 35) | II: 111–116 | 1/1; **0** |
| 13. How I Began My Shore Adventure | 34–35 | Q2, 3, 4 (p. 35) | III: 117–119 | 3/3; **0** |
| 14. The First Blow | 36–45 | Q1, 2, 3 (p. 37) | III: 117–119 | 3/3; **0** |
| 15. The Man of the Island | 46–47 | Q1, 2, 3, 4 (p. 47) | III: 117–119 | 4/4; **0** |
| 16. How the Ship Was Abandoned | 48–50 | Q1, 2 (p. 50) | IV: 120–122 | 2/2; **0** |
| 17. The Jolly Boat’s Last Trip | 48–50 | Q3, 4 (p. 50) | IV: 120–122 | 2/2; **0** |
| 18. End of the First Day’s Fighting | 48–50 | Q5, 6 (p. 50) | IV: 120–122 | 2/2; **0** |
| 19. The Garrison in the Stockade | 51–53 | Q1, 2, 3 (p. 53) | IV: 120–122 | 3/3; **0** |
| 20. Silver’s Embassy | 51–53 | Q4, 5, 6, 7 (p. 53) | IV: 120–122 | 4/4; **0**; Q7 says only “Answers will vary” |
| 21. The Attack | 54–55 | Q1, 2, 3, 4, 5 (p. 55) | IV: 120–122 | 5/5; **0** |
| 22. How I Began My Sea Adventure | 56–57 | Q1, 2, 3, 4 (p. 57) | V: 123–126 | 4/4; **0** |
| 23. The Ebb-Tide Runs | 58–63 | Q1 (p. 62–63) | V: 123–126 | 1/1; **0** |
| 24. The Cruise of the Coracle | 58–63 | Q2 (p. 62–63) | V: 123–126 | 1/1; **0** |
| 25. I Strike the Jolly Roger | 58–63 | Q3 (p. 62–63) | V: 123–126 | 1/1; **0** |
| 26. Israel Hands | 58–63 | Q4, 5, 6 (p. 62–63) | V: 123–126 | 3/3; **0** |
| 27. Pieces of Eight | 58–63 | Q7, 8 (p. 62–63) | V: 123–126 | 2/2; **0** |
| 28. In the Enemy’s Camp | 64–66 | Q1, 2, 3, 4 (p. 66) | VI: 127–129 | 4/4; **0** |
| 29. The Black Spot Again | 67–69 | Q1, 2, 3 (p. 69) | VI: 127–129 | 3/3; **0** |
| 30. On Parole | 70–72 | Q1, 2, 3 (p. 72) | VI: 127–129 | 3/3; **0** |
| 31. Flint’s Pointer | 73–74 | Q1, 2, 3 (p. 74) | VI: 127–129 | 3/3; **0** |
| 32. The Voice Among the Trees | 75–76 | Q1, 2, 3 (p. 76) | VI: 127–129 | 3/3; **0** |
| 33. The Fall of a Chieftain | 77–79 | Q1, 2, 3, 4, 5, 6 (p. 79) | VI: 127–129 | 6/6; **0** |
| 34. And Last | 80–85 | Q1, 2, 3, 4, 5 (p. 81) | VI: 127–129 | 5/5; **0** |

The shared groups are assigned by the Reader events: Ch12 Q1 / Ch13 Q2–4; Ch16 Q1–2 / Ch17 Q3–4 / Ch18 Q5–6; Ch19 Q1–3 / Ch20 Q4–7; Ch23 Q1 / Ch24 Q2 / Ch25 Q3 / Ch26 Q4–6 / Ch27 Q7–8. The jolly boat’s fifth trip is assigned to Ch17 because that chapter opens with that statement (Reader printed p.118).

## Vocabulary and assessment material

The guide groups vocabulary by the Reader’s six parts, not by individual chapters. The whole relevant part is available in each chapter’s `tg.txt`; inclusion does not require teaching every part word in every chapter. Use the current chapter’s Reader words and evidence when choosing cards or Practice items. Guide PDF p.102 describes the third exercise as a possible quiz, but supplies no answer key. The three worksheet types are matching, fill A (new example sentences), and fill B (Reader quotations with blanks).

| Part / Reader chapters | Word-list PDF pages | Listed words | Exercise PDF pages | Matching / fill A / fill B numbered items | Official worksheet keys |
|---|---|---|---|---|---|
| I. The Old Buccaneer / 1–6 | 103 | 15 | 106–110 | 15 / 13 / 13 | 0 |
| II. The Sea-Cook / 7–12 | 103–104 | 17 | 111–116 | 16 / 14 / 16 | 0 |
| III. My Shore Adventure / 13–15 | 104 | 6 | 117–119 | 6 / 6 / 5 | 0 |
| IV. The Stockade / 16–21 | 104 | 5 | 120–122 | 5 / 5 / 5 | 0 |
| V. My Sea Adventure / 22–27 | 105 | 9 | 123–126 | 9 / 8 / 8 | 0 |
| VI. Captain Silver / 28–34 | 105 | 7 | 127–129 | 7 / 7 / 7 | 0 |

Part III fill B has five numbered items and six blanks: item 2 has two blanks. Uneven printed counts are preserved. Part II lists **wily** but does not exercise it; its fill B includes **corruption** despite omitting that word from its bank. Part V lists nine words but supplies eight items in each fill exercise. These are not missing extraction output, and no replacement item or answer was invented.

## Other guide material retained

| Location / chapter relationship | Guide PDF pages | Content and key status |
|---|---|---|
| Ch1 opening supplement; also `guide-shared.txt` | 5–7 | Writing style, catchy titles, Title Search, Title Check. Title Search has five printed parenthetical responses; these are preserved as source context, not machine-scoring keys. Its Q5 is defective (see source cautions). |
| Adjacent to Ch2, retained in its section | 12–13 | Pesky Punctuation; explanations/examples, no separate exercise key. |
| Adjacent to Ch4, retained in its section | 18 | Courage and the Golden Mean; open discussion, no fixed scoring key. |
| Adjacent to Ch14, retained in its section | 38–45 | Visual imagery, comparisons, similes/metaphors, sound imagery, four onomatopoeia activity sections. Includes examples from later chapters; use at the appropriate point, not as early plot facts. No separate scoring key. |
| Adjacent to Ch34, retained in its section | 82–85 | Weeding Out Unnecessary Words, two exercises of ten items each; a worked example but no item answer keys. |
| Shared, relevant background for Ch1 | 86–87 | Who Was Admiral Benbow? Background and song; source context, not additional Reader facts. |
| Shared whole-book discussion | 88–95 | Gender, father figures, money, duty; discussion and interpretive teacher commentary, no fixed keys. |
| Shared and included in all `tg.txt` | 96–98 | Nautical glossary (23 entries), warfare/weapons glossary (10 entries). |
| Shared activities | 99–101 | Acting suggestions explicitly name Ch14/26/29; pirate-rules activity highlights Ch29. Drawing, related literature, research, reading/viewing; no scoring keys. |
| Shared vocabulary introduction | 102 | Instructions for the six parts’ worksheets; also included in all `tg.txt`. |
| Shared literature and bibliography | 130–133 | Stevenson poems and bibliography; source context, no chapter assessment keys. |

`guide-shared.txt` preserves PDF pp.1–7, 86–102 and 130–133. Along with the original chapter sections (pp.8–85), part lists (103–105) and worksheets (106–129), the profile retains all 133 guide pages’ substantive text. It strips only isolated printed page-number lines and adds clearly marked scope/source headings.

## Source cautions and Reader priority

Guide text and stored responses remain verbatim apart from whitespace normalization. Do not silently repair a question while labeling it verbatim `tgq`; a changed question is Reader-based Practice. Any edit to a guide model answer must be recorded in `tg-edits.md`, and the current Reader controls disputed facts.

- **TG-01 — likelihood 5/5, impact 3/5.** Guide PDF pp. 26: Ch8 Q3 contradicts the Reader's account of Jim's belief (Reader printed53). Preserve source; flag defective question; use an explicitly labeled Practice replacement if needed.
- **TG-02 — likelihood 5/5, impact 3/5.** Guide PDF pp. 37, 53, 63: Guide language can obscure Reader hedges about Tom's broken back, Ben Gunn's attack, and Jim's conscious aim. Reader uncertainty controls; notes are attached to the affected study items.
- **TG-03 — likelihood 5/5, impact 3/5.** Guide PDF pp. 47: Ch15 Q3 reveals Ben Gunn's excavation of the treasure before the Reader reveals it in Ch33. Reserve original question for later review or substitute Reader-based Practice.
- **TG-04 — likelihood 5/5, impact 3/5.** Guide PDF pp. 2, 58, 60, 103, 129: The guide cites a 2000 Reader and has internally inconsistent page references, particularly Ch24–27 and vocabulary quotations. Use manifest ranges and current Reader printed pages; guide page citations mean the guide PDF itself.
- **TG-05 — likelihood 5/5, impact 2/5.** Guide PDF pp. 7, 35, 92, 93, 111, 118: Source editing errors: Title Search Q5 omits possessive apostrophes; shared12–13 Q1 says squire where context means captain; the Duty essay conflates Jim's first shore trip with his later stockade departure; PartIII exercise A is mislabeled Sea Cook/7–12; PartII matching misspells superintend. Retain printed text and document errors. Do not import conflicting title, chronology or attribution into the comic.
- **TG-06 — likelihood 5/5, impact 3/5.** Guide PDF pp. 8, 9, 14, 36, 60, 88, 93: Some teacher commentary treats disability as a sign of evil and makes broad gender claims. These are guide interpretations, not Reader facts. Use concrete Reader descriptions and actions; do not teach disability or gender as moral character.
- **TG-07 — likelihood 5/5, impact 2/5.** Guide PDF pp. 103, 104, 111, 114, 123, 126: Vocabulary counts are uneven in the printed guide: Part II lists wily without exercising it, exercise A has 14 items, and exercise B asks corruption although its bank omits it; Part V has 9 words but 8 items in each fill exercise. Preserve the worksheets and counts, without inventing missing items or answers.

Source-only typography is retained: the shared Chapters 16–18 question 2 is printed “2 What…”, shared Chapters 23–27 question 3 is printed “3.What…”, the Ch33 question heading spells “Chieftan”, and Ch11 Q1’s response contains “prceeds” and an incomplete phrase. Original line breaks can also split a hyphenated word. Question parsing handles those forms without silently editing the source; any later displayed model cleanup must be documented.

Item-specific cautions are also recorded in `guide-audit.json` and `keys.json`: retain “according to the squire’s letter” for Ch7 Q2; retain the inferential wording for Ch11 Q7 and Ch13 Q3; use sample evidence for “answers will vary” in Ch3 Q3, Ch9 Q4, Ch20 Q7 and Ch26 Q6; and allow the guide’s multiple interpretations for Ch33 Q1. Ch15 Q3 should be deferred to later review or replaced with Practice because it presupposes the treasure discovery. No guide question was discarded from the extracted source.

No low-likelihood speculative repair was implemented. Findings concern observed source wording; no guide source PDF was edited.

## Extraction and validation

Profile: `~/.claude/skills/lesson-comic/tools/tg_profiles/treasureisland.py`, adapted from the Robin Hood zip/layout profile with the Crusoe profile’s per-chapter answer mapping. `tg-text.py` uses the guide in this unit’s zip, validates author/year/page count, writes the source audit and all 34 `tg.txt`, `keys.json`, `assessment.txt` and guide report sections. The PDF cache is named by its SHA-256 digest. No network guide search was run.

The chapter mapping, every question and every stored response were checked against the guide’s PDF layout text. Chapter 1 and grouped Chapters 16–18 and 23–27 were additionally checked for section/answer boundaries, including the nonstandard printed “2 What…” and “3.What…” numbering and the question-page break at PDF62–63. The four adjacent non-question activity sections remain present. Validation details and deterministic rerun hashes are recorded in `guide-validation.json`.

`assessment.txt` and `report.txt` explicitly distinguish a present Core Classics guide from an absent CKLA-style Unit Assessment; the generic extractor’s misleading “No Teacher’s Guide” message was replaced. This setup does not author chapter pages, score questions, run content review, or generate pictures.

Judgment calls: retain whole combined guide blocks but scope their original numbered questions per Reader chapter; include nearby activities with their preceding guide section; preserve all remaining teacher material separately; share vocabulary by part while requiring chapter-specific Reader evidence for authored Practice; keep unsupported/defective/spoiling source text available and flag its limits; store open responses separately from the empty scoring-key dictionary.
