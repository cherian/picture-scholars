# Authoring brief: Treasure Island, Chapters 1–34

This is the approved setup for one Grade 4 Core Classics unit. Use this worktree's unit manifest and extracted files. Chapter 1 is the pilot. Its accepted art establishes the frozen continuity described below; later lanes must use the shared profiles and references.

Model chapters: `grade-4/reading/robin-hood/ch01-became-an-outlaw/data.js` for a Core Classics novel and `grade-4/history/medieval-europe/ch05-charlemagne/data.js` for the established lesson shape. Read `~/.claude/skills/lesson-comic/references/standard-v2.md` and `references/gotchas.md` (“Teaching content”) before chapter authoring. Copy structure, not either model's story facts, colors or era.

## Sources

- Book: *Treasure Island*, Robert Louis Stevenson, abridged for young readers by Rebecca Beall Barns; series editor Michael J. Marshall; Core Knowledge Core Classics, copyright 2000 Core Knowledge Foundation. Use `Reader/CC_TreasureIsland_Reader_W1.pdf` from this unit's source zip. The Reader's PDF page 2 grants CC BY-NC-SA 4.0 and requires the publisher's non-endorsement wording; preserve the credits in `unit.json`. PDF page = printed page + 16.
- Teacher's Guide: *Teacher's Guide to the Core Classics Edition of Robert Louis Stevenson's Treasure Island*, Alice R. Marshall, copyright 2003 Core Knowledge Foundation; installed from `Teacher/Core-Classics-Treasure-Island-Teacher-Guide.pdf`. The guide has study questions for all 34 chapters, mostly with inline official answers, plus vocabulary and other activities. Its front page permits use as a free resource for Core Knowledge teachers and others using this edition and prohibits resale. Its material is not covered by the Reader's Creative Commons grant. Keep the guide's distinct attribution and license exclusion.
- The chosen guide was installed by hand under the approved plan. Do not run a fresh guide search or substitute another edition. `sources.json` records the installed source; `work/readme-sources.md` is the detailed guide-coverage and provenance table.
- The book's body text controls facts, names and event order. The guide's old edition page references can be inaccurate for the current PDF. Cite the actual printed pages associated with this chapter's `readerPages`, not a copied guide page reference.
- Use `work/chNN/read.txt` and `sr.txt` after setup extraction, `tg.txt` for the mapped guide section, and `keys.json` only for answers that are actually printed in the official guide. The source-audit layout text remains available for checking against the PDF.

## Repeating the verified text extraction

`readText` uses `bbox` mode with body font range `[10.3, 11.0]`, sidebar range `[8.3, 8.7]`, drop-cap threshold `50` and printed-page offset `16`; the manifest records the complete settings. Narrator headings are excluded from the body text but preserved in chapter notes. Illustration captions remain in the source-audit layout text rather than the narrative extract.

After any `read-text.py` regeneration, run the unit-local repair script. It restores only four verified spaces: Chapter 4 `Ilost` → `I lost` (PDF 39); Chapter 14 `Iwas` → `I was` (PDF 110); Chapter 25 `Ihad` → `I had` (PDF 191); Chapter 30 `We w e r e wa k e n e d` → `We were wakened` (PDF 233). It updates both `sr.txt` and `read.txt`, is safe to repeat, and checks that each expected opening exists. No wording is rewritten.

```sh
python3 ~/.claude/skills/lesson-comic/tools/read-text.py grade-4/reading/treasure-island
python3 grade-4/reading/treasure-island/work/repair-reader-text.py
```

Run these commands from the active lane’s worktree root. The first command follows chapter `extract.py` runs; `tg-text.py` follows the Reader extraction to install this novel's guide sections. If the coordinator copies `work/` to another checkout, use that checkout's unit path and its copied repair script; never regenerate this lane's material against a different school root.

## Chapter and part structure

Keep the Reader's 34 chapter numbers and the six part names. `unit.json` holds verified inclusive PDF ranges; the part name also belongs in each chapter's notes. Do not split, merge or renumber chapters while authoring.

| Part | Chapters |
|---|---|
| Part I — The Old Buccaneer | 1–6 |
| Part II — The Sea-Cook | 7–12 |
| Part III — My Shore Adventure | 13–15 |
| Part IV — The Stockade | 16–21 |
| Part V — My Sea Adventure | 22–27 |
| Part VI — Captain Silver | 28–34 |

Chapter 34 ends at printed page 255 (PDF 271). The Biography starts at printed page 256 (PDF 272) and is outside the chapter. The printed narrative changes speaker: Jim narrates Chapters 1–15, Dr. Livesey narrates Chapters 16–18, and Jim resumes in Chapter 19. Do not put Jim into events only the doctor witnesses while Jim is elsewhere ashore.

## Guide coverage and answer provenance

All 34 chapters have guide study questions: 113 questions, with 111 printed responses. Of those responses, 110 are substantive; Chapter 20's shared-section question 7 says only “Answers will vary.” **Chapters with no guide study questions: none.** Several guide headings group chapters: 12–13, 16–18, 19–20 and 23–27. Their questions and evidence must be assigned to the actual events of each Reader chapter; the profile and coverage table provide that mapping. A grouped guide heading does not authorize reusing facts from another chapter's page range.

Use `tgq: true` only when the displayed question is word for word from the guide. Use `modelSrc: "tg"` only for a model answer actually printed in the guide. If an answer is written for the comic, use `modelSrc: "sample"` and provide the required verbatim Reader sentences in `qa-evidence.json`. A new Reader-based question is `src: "Practice"` and must be labeled as written for this comic from the book; guide attribution elsewhere on the page does not make that question a guide quotation.

Known exceptions to carry into chapter authoring:

- **Chapter 1, study question 4:** no printed guide answer. An answer written for the comic requires `modelSrc: "sample"` and Reader evidence.
- **Chapter 6, study question 4:** no printed guide answer. Use the same sample-answer treatment.
- **Chapter 8, study question 3:** the guide asks why Jim decides Silver is the same feared man, but the Reader says Jim initially decides he is different from the pirates he has known (printed p. 53 / PDF 69). Preserve the Reader. Do not silently “correct” a question while keeping `tgq: true`; use a clearly labeled Practice replacement with verbatim evidence if a suitable question is needed, and record the discrepancy in the chapter README notes.
- **Chapter 12, shared-section question 1 (guide PDF 35):** the printed response attributes the emphasis on duty and discipline to the squire where the context means the captain. Follow the Reader; a repaired response is a labeled sample with Reader evidence, not a word-for-word guide model answer.
- **Chapter 14, study question 2 (guide PDF 37):** the guide states that Tom's back is broken; the Reader qualifies this with “To judge from the sound” (printed p. 97 / PDF 113). Preserve Jim's uncertainty instead of asserting a confirmed diagnosis.
- **Chapter 15, study question 3 (guide PDF 47):** “Besides digging up the treasure” reveals an event explained explicitly only in Chapter 33. Reserve the original question for later review or write an evidenced Practice replacement confined to Chapter 15. Do not invent Chapter 15 evidence for the late revelation.
- **Chapter 20, shared-section question 6 (guide PDF 53):** the guide says “Ben Gunn apparently” killed a pirate; Jim says only “I began to suppose” (printed p. 142 / PDF 158). Preserve the inference rather than making it an established fact. Shared-section question 7 has only the printed response “Answers will vary”; use an evidenced sample model if one is needed, without inventing an official scoring key.
- There are zero official multiple-choice/true-false scoring keys and zero official vocabulary exercise keys in this guide. Study-answer availability does not make newly written Boss questions or Fact-or-Fib items official test items. Match each keyed item to the actual records in `keys.json`; do not infer an official key from a plausible answer or a word list.

Consult `work/readme-sources.md` for exact guide PDF pages, vocabulary coverage, item counts and any further source discrepancies found during setup. The coverage table and extracted guide text control over a loose summary here.

## Content per chapter

Use Standard 2: 30 or more panels, generally 4–6 sections, with a Quick path of 8–16 `core` panels; 15 or more Boss quiz items; at least 8 Fact-or-Fib items; four Think deep prompts (`why`, `compare`, `whatif`, `judge`); order, cause and `bookQuotes` games; at least 8 fill-ins; vocabulary cards; and Q&A with four `core` questions where the chapter supplies enough material. Every panel needs its own verbatim book sentence and printed-page citation.

Guide study questions remain word for word when `tgq` is true. Use the guide's printed model answers where they agree with the Reader and identify them as `modelSrc: "tg"`; use labeled, evidenced sample answers for the two unanswered questions and any new Practice items. Do not invent new official keys to satisfy a minimum. If a short chapter cannot support a minimum without repetition or invented material, use the standard's written count-exception mechanism and explain the concrete limitation.

Follow the Reader's section and event order. Separate things that happen from things Jim imagines, Silver claims, a character fears, or the narrator infers. Keep the story's uncertainty: the opening year is `17______`, the island's bearings are withheld, Silver says the parrot is “maybe” two hundred years old, Arrow's disappearance is not witnessed, and Jim only guesses Silver's later fate. The story is fictional; a drawn map or costume detail is not extra historical evidence.

## Known alignment traps

- Fact-or-Fib explanations begin with “True.” or “Fib.”, not “Fact.”
- Each child-friendly vocabulary definition not printed in the book needs a `vocab|word|reason` entry in `align-exceptions.txt`. A Teacher Guide vocabulary list alone is not a printed definition or an answer key.
- Wrong-year distractors need `num|YEAR|deliberate distractor` entries. Do not turn the book's unspecified eighteenth-century year into a fixed date.
- Evidence containing “no,” “not” or “never” for a positive answer needs a `neg|id|reason` entry; prefer a positive supporting sentence when possible.
- The right option must share more words with its evidence than any wrong option. Avoid wrong options made entirely from the evidence's words.
- Real “who said it” quotations must be one contiguous run of Reader text, with an attribution that identifies the speaker; do not splice around “said X.” Keep Jim/Hawkins, Silver/Long John/Barbecue, and the two Captain Flints unambiguous.
- A sentence crossing a page break cites both pages, such as `101–102`; its evidence must start on the first cited page. Remove running heads, printer production lines, captions and side vocabulary only through the verified text path, without losing narrative words.
- Some supplied pages print production placeholders such as “CHAPTER TITLE GOES HERE.” These are not narrative headings or facts and must not appear in the lesson.
- With `alignCommonWords: true`, allowed plain words can support natural Grade 4 explanations; unfamiliar content words still need evidence or a justified exception.
- The doctor's Chapters 16–18 are a return to events occurring during Jim's separate shore adventure. Page order is not a license to make every chapter's events happen strictly after the preceding chapter.
- Preserve counts and roles in boats, watches, fights and the final survivors. In Chapter 17's fifth boat trip, the five adults are Livesey, Trelawney, Redruth, Smollett and Gray; Jim is not an extra passenger.

## Hard parts

The story includes threats, murder, battle, fatal illness, alcohol misuse, corpses, a skeleton, and fear of torture or hanging. Retell the Reader's events plainly at Grade 4 level; keep pictures free of gore, exposed wounds and sensational violence. Use reactions, distance, a before/after moment or the surrounding scene when a literal close-up would be graphic. Do not erase a consequential death or turn violence into a joke. Historical treatment such as bloodletting is part of the story, not an instruction or current medical recommendation.

Jim's imagined island “savages,” his initial fear of cannibals, and his first animal-like impression of Ben Gunn are a narrator's assumptions, not facts about real inhabitants or Ben. A brief aside may identify that limitation without inventing a resident population. Keep Silver's wife a person in the story, without adding an unstated nationality or culture. Disability is not a visual shorthand for villainy: Silver's agility and Pew's actual actions matter; neither a peg leg nor a monstrous deformity may replace the Reader's description. Superstitions about Flint's ghost belong to the characters; the later explanation is Ben Gunn's voice, not a real ghost.

## Pictures and continuity

Use `work/characters.json` for recurring people and places, with `{JIM}`, `{LONG_JOHN_SILVER}`, `{HISPANIOLA}`, `{STOCKADE}` and the other exact keys. `work/character-evidence.md` gives page evidence, limits and costume/injury timing. The Reader does not prescribe many characters' hair, eyes or ages; pilot art can establish a consistent treatment without presenting it as a book fact.

The era is eighteenth-century England (Admiral Benbow at Black Hill Cove and the Bristol docks), the sailing voyage aboard the schooner Hispaniola, and the tropical treasure island. Follow the unit's Codex illustration style. The pilot sets `style.refs` to `ch01-old-sea-dog/01-jim-begins.png` and `ch01-old-sea-dog/04-sea-song.png`. Use these as style and continuity references, taking each scene’s objects and setting only from its own prompt.

State who stands, kneels, rows, holds each object and speaks; state the exact people present. Use the recurring profiles only for named scene elements. Restate that only named people, animals, vessels and buildings appear. Do not use a global `character.txt` that would insert someone into every image. The scene is one continuous illustration with calm space above the main action, matching the unit's composition text; no generated letters, captions, map labels, borders or empty bands.

Preserve the high-risk visual facts: Silver's missing LEFT leg is close to the hip and he uses a LEFT crutch, not a peg; Pew's green shade covers both eyes and nose; Billy Bones's scar is on his RIGHT cheek; Black Dog is missing two LEFT fingers; Captain Flint is a GREEN female parrot without an asserted species; the stockade fence has no gate; the coracle is tiny goatskin over a lopsided wood frame, hair inward. The ship's flags, each person's injuries, Silver's special truce coat and the cave's treasure appear only when that chapter places them there.

Maps and diagrams must be SVGs grounded in the book's named features; no AI map and no invented real-world island location. A picture-choice question may ask only about its panel's quoted book sentence, never a pilot's incidental hair color, costume, ship paint or background feature.

Later fixes belong in `picfix.json` for one picture or in the shared character file for a recurring description. After the pilot, the coordinator owns shared continuity changes; a character-file change invalidates every reviewed chapter that fingerprints it. Report any needed change rather than silently altering the shared canon from a chapter lane.

## Frozen pilot treatment

The Chapter 1 pilot uses fine warm-brown pen contours and transparent watercolor: ochre plaster and timber, muted navy clothing and sea greens, natural human faces, clear silhouettes and full-bleed scenes. Keep the upper area quiet for bubbles; aim to keep faces below 30 percent of the image height, then verify actual bubble composites at 1280 and 740 pixels. A picture is not accepted merely because its prompt requested enough room.

`characters.json` records these art choices separately from Reader facts: Jim is a small, slim child with chestnut-brown hair, cream shirt, rust-brown waistcoat and dark teal breeches; his father has short brown hair and beard with a tan waistcoat; the captain has a broad clean-shaven face, short iron-grey hair, a worn navy coat, brown waistcoat and cream neckcloth; Livesey has neatly tied dark hair, a clean-shaven oval face, charcoal coat, teal waistcoat and white cravat. The Admiral Benbow is modest cream plaster and weathered stone, brown roof tiles, an unlettered sign, timber beams and simple tables. These choices never become quiz facts.

The captain’s single healed scar belongs on his anatomical RIGHT cheek. In a front view, that is viewer-left. In profile, nose pointing screen-right exposes the right cheek; nose pointing screen-left exposes the left cheek, which has no scar. Do not mirror this fact. Keep him bareheaded except when the current Reader passage names his hat. Old hand scars are healed, and his black broken nails remain visible in the detail scene.

Keep close crops literal: a hands-only prompt shows hands and cuffs, not a full portrait. Do not import a chest, ship, tropical island, skull flag, pirate costume or other prop merely from the era paragraph or reference picture. Jim’s nightmares remain troubled sleep without a depicted one-legged pursuer. The father’s death is not staged ahead of the narrative; Jim’s claim about terror hastening it remains his belief. The captain’s name is withheld from child-facing Chapter 1 text. No map is needed in this chapter.

Chapter 1 guide models for questions 1–3 retain their printed wording, including typographical errors. Question 2’s hiding motive is not yet revealed by the Reader; an explicit separate note preserves that uncertainty. Question 4 uses a labeled sample answer with verbatim Reader evidence. See `ch01/readme-rows.md` for all panel pages and source decisions. Later lanes should preserve those provenance distinctions.

After pilot completion, `characters.json` and this brief are frozen. Submit any proposed shared change to the coordinator instead of editing them from a later chapter lane.
