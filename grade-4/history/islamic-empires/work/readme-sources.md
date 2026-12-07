# Medieval Islamic Empires — source setup and coverage

Setup completed for Grade 4 CKHG Unit 4 on 2026-11-29. All five chapters remain `todo`. The source PDFs are supplied by the coordinator; no source search, chapter authoring, content-review run, or illustration generation was performed. The coordinator must copy this unit's entire ignored `work/` directory back before removing the lane.

## Sources, responsibility, and license

The selected source is the [Core Knowledge combined B2 zip](https://www.coreknowledge.org/wp-content/uploads/2017/08/CKHG_G4_B2_IslamicCivilizationAfricanKingdoms.zip). The supplied unit zip contains these four PDFs, all validated by `%PDF`, `pdfinfo`, and front-matter inspection:

| File in zip | Pages | Bytes | Credit |
| --- | ---: | ---: | --- |
| `Reader/CKHG_G4_B2_IslamicCivilizationsAfricanKingdoms_SR_ONLINE.pdf` | 120 | 12,740,893 | *Early Islamic Civilization and African Kingdoms Reader*, Core Knowledge Foundation, 2017 |
| `Teacher/IslamicEmpires_TG.pdf` | 75 | 15,065,802 | *Early Islamic Civilization and African Kingdoms Teacher Guide*, Medieval Islamic Empires portion, Core Knowledge Foundation, 2017 |
| `Teacher/IslamicEmpires_TL.pdf` | 15 | 2,266,821 | *Early Islamic Civilization and African Kingdoms Timeline Cards*, Medieval Islamic Empires portion, Core Knowledge Foundation, 2017 |
| `Core-Knowledge-Curriculum-Series-CCL-Terms-of-Use.pdf` | 1 | 104,685 | Core Knowledge Curriculum Series Terms of Use; no separate year printed |

The Reader, guide, and timeline are CC BY-NC-SA 4.0. Their copyright/license pages are Reader PDF3, TG PDF3, and TL PDF2. No individual guide author is named on pages1–4, so the corporate author is used. Reader back matter separately credits series editor E. D. Hirsch, Jr. and subject expert Ahmed H. al-Rahim; those roles are not treated as guide authorship. The manifest retains the Reader's exact attribution and publisher non-endorsement paragraph. The Terms document confirms the same license but misspells “Knowledge”; the Reader's correct spelling is used. Every guide in the zip is named in `sources.json` and `license.extraHtml`; no non-CC guide requires exclusion.

`pdfs.teacher` is the CKHG extractor input. `pdfs.teacherGuide` names the same validated file to record the installed guide. `teacherGuide.profile` is `null`: no novel profile or `tg-text.py` pass is appropriate for this CKHG unit. The citation identifies the Foundation, combined guide, Islamic portion, and 2017.

## Page ranges and extraction

The approved lane override keeps the whole combined Reader. PDF page = printed page +3. Reader PDF47 begins the Islamic glossary; PDF48 begins the African part. Do not use `extract.py --index --write`: the African part repeats Chapter1–8. All ranges are inclusive with `trim:false`, and every next chapter begins on a fresh page. The TG is already limited to the Islamic part; TG PDF = printed +5. Its final PDF75 is blank.

| Chapter | Reader PDF | Reader printed | TG PDF | First content line in sr.txt/read.txt | Last content line in sr.txt/read.txt |
| --- | --- | --- | --- | --- | --- |
| 1 The Pillars of Islam | 5–14 | 2–11 | 20–26 | Chapter 1 | Egypt, Nigeria, India, France, and the United States. |
| 2 Muhammad | 15–20 | 12–17 | 27–31 | Chapter 2 | In the Hegira, Muhammad and his followers fled to the city of Medina. |
| 3 Islamic Expansion | 21–28 | 18–25 | 32–38 | Chapter 3 | This map shows how far Islam spread from the time of Muhammad’s death in 632 to 750 CE. |
| 4 Islamic Culture | 29–36 | 26–33 | 39–46 | Chapter 4 | of the old Byzantine Empire. |
| 5 The Crusades | 37–46 | 34–43 | 47–53 | Chapter 5 | mathematical advances. We still marvel at the riches of its art. |

The next line after each opening is the book's chapter title. The table omits `[p. N]` markers and the final `Printed pages:` machine metadata. Last lines include final illustration captions where present. First/last source text and adjacent headings were checked with `pdftotext -layout`; TG ends include each chapter's Additional Activities and exclude the next chapter/Teacher Resources.

`readText` settings: `mode:"layout"`, `offset:3`, `runningHeads:[]`; no footer regex is needed beyond the shared tool's number removal. This Reader's font heights range from 12-point captions through 46-point headings; the novel bbox defaults would discard body text and captions. Layout mode retains all text but interleaves Big Question/vocabulary boxes with body sentences. The unit-local `work/repair-reader-order.py` therefore runs immediately after `read-text.py`: raw bbox words retain PDF content order and word spaces; only the actual printed footer is removed. Three inspected PDF content-stream anomalies are reordered intact: PDF28 map/caption, PDF34 caption, and PDF37 Big Question. No shared tool is edited.

The repair compares every page's non-whitespace character inventory against independent `pdftotext -layout` output: **42/42 pass**. `work/setup/reader-order-checks.json` records every page. The entire bodies of sample PDF5 (Ch1), PDF24 (Ch3), and PDF46 (Ch5) were also compared with the rendered pages; PDF37's opening was checked visually. Sidebars remain separate blocks, and captions/map labels remain source text. Original shared outputs remain in `sr.layout.txt`/`read.layout.txt`; `sr.raw.txt` retains the original `extract.py` text. Map-label extraction is not a map specification; later map work must inspect the PDF.

## Chapter → guide coverage

All five chapters have official guided-reading questions **and** responses. **Chapters with NO guide study questions: none.** Additional Reader-based questions needed for later quiz counts use `src:"Practice"` and verbatim Reader evidence. No chapter's guide citation turns a new Practice question into a publisher question.

| Chapter → guide section | Study Q&A / Big Question key (TG PDF) | Vocabulary (TG PDF) | Unit Assessment allocation | Activities and available official keys |
| --- | --- | --- | --- | --- |
| 1 → Ch1, 20–26 | 9 Literal blocks, 23–25; BQ26 | 10: minaret, muezzin, mosque, prophet, pilgrimage, vision, verse, idol, shrine, Ramadan; 20–21 | Q1–4,12,13,16,19,20: **9** keys | AP1.1 World Map62: reference only, no numbered key. AP1.2 The Five Pillars of Islam63–64: **5** response keys. |
| 2 → Ch2, 27–31 | 4 Literal +2 Evaluative, 29–30; BQ31 | 3: sacred, clan, meditate;27 | Q5–7,14,18: **5** keys | Reuses AP1.1. No AP2.x, **0** chapter activity keys. Ch2 vocabulary is reviewed in AP3.2. |
| 3 → Ch3, 32–38 | 5 Literal +1 Evaluative,34–35; BQ36; 7 optional art questions37–38 | 3: convert, revelation, caliph;32–33 | Q8,17: **2** keys | AP3.1 Islamic Expansion65–66: **6** map keys (answer-key title: “The Spread of Islam”). AP3.2 Domain Vocabulary: Chapters1–3,67: **10** fill-in keys. |
| 4 → Ch4, 39–46 | 6 Literal +1 Inferential,41–42; BQ43; 14 optional art question blocks44–46 | 5: scribe, navigation, algebra, stucco, calligraphy;39–40 | Q9: **1** key | AP4.1 Islamic Art and Architecture68–69: **3** numbered pairs /6 photograph labels. |
| 5 → Ch5, 47–53 | 8 Literal +2 Evaluative,49–51; BQ52 | 4: cause, crusader, heretic, infidel;47–48 | Q10–11,15: **3** keys | AP5.1 Domain Vocabulary: Chapters4–5,70: **12** matching keys. AP5.2 The Crusades71–73: official entries only for4,7,8 (**3**); other numbered tasks mark maps. Reuses AP1.1 and mentions AP4.1. |

There are **38** guided-reading question blocks, five Big Question responses, and21 optional art question blocks. One labeled question block is counted once even if it contains multiple question marks. Every official activity answer is on TG PDF74/printed69. The unit assessment occupies TG PDF55–57/printed50–52, not PDF54 (resources contents). All20 items and full option banks were visually checked against those pages; all20 official answers were checked against PDF74.

`keys.json` has **9/5/2/1/3** scored assessment answers and **5/0/16/3/15** `officialActivityKeys`, respectively:20 assessment plus39 numbered activity responses. AP4.1's three entries contain six picture labels. Activity prose/picture answers remain metadata until an appropriate scored item is authored; no unsupported answer type or invented true/false key is introduced. Official vocabulary and dated timeline captions are also recorded with provenance. Big Question responses are prose, so no artificial `bqPoints` count is imposed.

The full checked assessment and mappings are in `work/setup/assessment-transcript.json`, `assessment-all.txt`, and `assessment-audit.md`; all activity keys are in `activity-key-audit.json`. Matching Q12–20 preserve the original nine-option a–i bank and corresponding zero-based indexes. Q6 is allocated to the biography in Ch2 although Ch1 introduces Muhammad; Q11 goes to Ch5's Ottoman account although Ch3 foreshadows1453. Other matching terms follow their first explicit Reader definition. Each assessment item belongs to one primary chapter. Cumulative AP3.2/AP5.1 stay in their printed Ch3/Ch5 assignments.

The Performance Task has directions and sample evidence on TG PDF58, rubric59, and student prompt/table60–61. This is writing guidance, not extra letter-keyed assessment items.

## Timeline coverage

All12 content cards were visually verified. TL PDF1–3 are front matter. The3 introduction cards at4–6 are medieval-Europe background assigned to the Ch1 introduction; they are recorded separately from Reader-based events. Chapter-specific cards total **1/1/1/2/4**:

| Chapter | TL PDF | Printed caption date(s) | Official TG placement |
| --- | --- | --- | --- |
| Ch1 introduction | 4–6 | undated papal-power card;500s CE Hagia Sophia;1054 CE church split | TG22:500s/500s/1000s |
| 1 | 7 | 610 CE, first vision | TG26:600s |
| 2 | 8 | 622 CE, Hegira | TG31:600s |
| 3 | 9 | 632–750 CE, expansion | TG36:700s |
| 4 | 10–11 | 750–1200 CE, knowledge; undated art/architecture | TG43:both under1000s |
| 5 | 12–15 | 1096–1099 CE;1187 CE;1192 CE;1453 CE | TG52:1000s/1100s/1100s/1400s |

Exact cleaned captions and source pages are in `guide-audit.md`/`.json` and each repaired `report.txt`. Undated cards keep `printedDate:null`; no precise year is invented. The extractor's Big Questions, map labels, and repeated unit footers are removed from the report's event captions only; original PDF/text evidence remains.

## Decisions, source defects, and limits

| Finding / decision | Likelihood | Impact | Handling |
| --- | ---: | ---: | --- |
| Combined Reader repeats Chapter1–8 in the African part | 5 | 4 | Honor the lane override: whole Reader, manual inclusive ranges, `trim:false`, no automatic index. |
| Layout interleaves sidebars and body; bbox defaults lose fonts | 5 | 3 | Unit-local repair plus all-page character checks and sampled full-body visual checks. Re-run repair after shared extraction. |
| Assessment parser finds0 questions; vocab parser misses pilgrimage/heretic/infidel and Ch5 objectives | 5 | 3 | Repair from visually checked official sources; keep originals and reproducible repair script. |
| TL extraction includes map labels, Big Questions, and unit footers; three intro cards are separate | 5 | 3 | Clean report captions from verified cards; keep introduction separate. |
| Ch4 art card has no printed date | 5 | 3 | Record TG1000s placement explicitly; do not manufacture a year. |
| Reader printed21 says “Thirty years” between610 and632; printed24's expansion paragraph jumps to1453 | 5 | 3 | Preserve quotations, use explicit dates, avoid calculated-duration questions and combining those periods. |
| TG AP5.2 PDF72 says Third Crusade1189–1991 | 5 | 3 | Preserve typo in audit; later teaching follows Reader printed38/PDF41:1189–1192. |
| TG AP5.1 PDF70 item10 duplicates definition wording | 5 | 2 | Keep transcription; use Reader's clean crusader definition in instruction. |
| TG AP3.1 answer6 says6000 miles is “almost twice”2700 | 5 | 2 | Keep official response; avoid teaching the inaccurate arithmetic comparison. |
| TG Ch2 BQ PDF31 ends “or that his clan should be itself” | 5 | 2 | Preserve source; use its clearly listed qualities, without inventing a verbatim correction. |
| Optional Taj Mahal activity is explicitly from the1600s; linked art is not all bundled | 5 | 3 | Keep optional enrichment separate from this Reader/era; external art/background resources were not fetched or verified. |
| Reader biography starts570 and final chapter ends with1529/1571, outside the main600s–1400s era | 5 | 3 | Permit only passage-specific dates; do not delete the Reader's final events. |
| Source artwork may contain Muhammad or writing | 5 | 4 | The user's ban governs all later generated scenes: no Muhammad face/figure/body/silhouette/back/shadow/reflection or attributed hands; no text, numerals, calligraphy, or pseudo-writing. |
| Shared build-index.py writes paths owned by other lanes | 5 | 3 | Run its unchanged code with this real worktree root through `work/build-index-owned.py`; redirect all non-owned index outputs to `work/setup/index-build/`. Coordinator builds shared indexes. |

No finding met the defer rule (likelihood≤2 and impact≤3). The28 character/place entries use only Reader facts; unspecified appearances are identified as visual interpretation to be fixed by the pilot. The main style era is Arabia and the Islamic world,600s–1400s, with the source-specific extensions above. The exact Robin Hood composition text is retained; Codex is the provider and references stay empty until the pilot. The setup brief preserves respectful religious attribution and the full depiction/text bans.

## Reproduction and validation

Use this checkout as the school root. Tools are always absolute paths under `~/.claude/skills/lesson-comic/tools/`. No novel profile is created, no skill repository is modified, and no `find-sources.py` search is run.

1. `check-prereqs.sh --provider codex`: all prerequisites pass.
2. `extract.py <unit> N`, N=1..5: all heading checks pass; manual assessment/vocab/timeline repair follows.
3. `read-text.py <unit>`: all5 chapters pass. Then `python3 <unit>/work/repair-reader-order.py`: all42 page inventories pass and source sentences retain uninterrupted body order.
4. `python3 <unit>/work/apply-guide-repairs.py`: restores chapter assessment/report notes from verified transcripts; adds verified vocab/timeline provenance to existing official keys. All20 answers are assigned exactly once;39 activity responses preserved.
5. `python3 <unit>/work/build-index-owned.py`: executes the unchanged `build-index.py` with the actual lane root; owned unit page has0/5 ready and all5 chapters coming. All other outputs are captured inside the owned ignored audit folder.
6. JSON/source/file checks, `git diff --check`, and owned-path review pass. Only `unit.json`, `sources.json`, and the unit `index.html` are staged. `work/` and `source/` stay ignored for coordinator transfer.

Unverified: optional external art/background links and all future chapter implementations/images. No setup gate is waived. Shared home/shelf publishing belongs to the coordinator. No push or main-branch operation is authorized or performed. Shared-tool improvements are out of lane scope; the reproducible unit-local repairs and audit evidence are the maintenance handoff.
