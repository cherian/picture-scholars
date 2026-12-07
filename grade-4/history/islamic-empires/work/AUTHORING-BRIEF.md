# Authoring brief: Medieval Islamic Empires, Chapters 1–5

Model chapter structure: `grade-4/history/medieval-europe/ch05-charlemagne/data.js`. That chapter predates standard 2; use its CKHG source handling, not its old content minimums. Read `~/.claude/skills/lesson-comic/references/standard-v2.md` and the “Teaching content” section of `gotchas.md` before authoring. The standard 2 shape is in `references/example-v2-data.js`; copy structure only.

This setup covers only `grade-4/history/islamic-empires/`. The setup produces source files and references, with every chapter still `todo`. Chapter authoring, content review, and image generation belong to later work. The coordinator merges shared-file updates and freezes `characters.json` after the pilot; chapter lanes treat it as read-only.

## Sources (installed from the coordinator’s approved zip)

- **Student Reader:** Core Knowledge Foundation, *Early Islamic Civilization and African Kingdoms*, Core Knowledge History and Geography, Grade 4 (2017), the first part titled *Medieval Islamic Empires*. CC BY-NC-SA 4.0; copyright and license are on Reader PDF page 3. This is the whole combined 120-page Reader. This unit uses only PDF pages 5–46, printed pages 2–43; PDF page = printed page + 3. PDF page 47 starts the Islamic glossary; the later African chapters are a different unit.
- **Teacher Guide:** Core Knowledge Foundation, *Early Islamic Civilization and African Kingdoms — Teacher Guide* (2017), the *Medieval Islamic Empires* part. `Teacher/IslamicEmpires_TG.pdf` retains combined-book front matter and only the Islamic guide, PDF pages 1–75. CC BY-NC-SA 4.0; copyright and license are on PDF page 3. It covers all five matching chapters with objectives, vocabulary, lesson discussion questions and responses, activity pages, and a 20-question Unit Assessment with an official answer key.
- **Timeline Cards:** Core Knowledge Foundation, *Early Islamic Civilization and African Kingdoms — Timeline Cards* (2017), the *Medieval Islamic Empires* cards in `Teacher/IslamicEmpires_TL.pdf`. CC BY-NC-SA 4.0; copyright and license are on PDF page 2. Use only checked cards assigned to this unit and chapter. A guide card may include background chronology outside the Reader’s current chapter; its presence does not make that fact Reader evidence.
- **License:** [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/). These three sources are covered by the stated license. Retain the publisher’s notice in the manifest and built credits: “This does not in any way imply that the Core Knowledge Foundation endorses this work.”
- **Source authority:** The Reader controls the taught account. Use local `sr.txt`, `read.txt`, `tg.txt`, `assessment.txt`, `report.txt`, and `keys.json`, checked against their PDFs. Preserve source hedges and attribution. Do not add facts from general knowledge or the neighboring African part.

| Chapter and matching guide section | Reader printed pages | Inclusive Reader PDF pages | Guide PDF pages | Guided-reading Q&A | Big Question key, guide PDF |
|---|---:|---:|---:|---:|---:|
| 1 · The Pillars of Islam | 2–11 | 5–14 | 20–26 | 9 | 26 |
| 2 · Muhammad | 12–17 | 15–20 | 27–31 | 6 | 31 |
| 3 · Islamic Expansion | 18–25 | 21–28 | 32–38 | 6 | 36 |
| 4 · Islamic Culture | 26–33 | 29–36 | 39–46 | 7 | 43 |
| 5 · The Crusades | 34–43 | 37–46 | 47–53 | 10 | 52 |

All five chapters have official guided-reading questions and responses and a Big Question response. There are no study-question coverage gaps. The table counts guided-reading Q&A separately from the Big Question. `work/readme-sources.md` and each chapter’s `report.txt` / `assessment.txt` / `keys.json` hold the checked activity-page assignments, assessment allocations, and key counts. Do not infer those details from a chapter heading match.

### Question and answer provenance

Use Teacher Guide discussion questions word for word with `tgq`, identifying their guide source. Use an official guide response only where the guide actually supplies it. Where a sample answer must be written from the Reader, use `modelSrc: "sample"` and the required `qa-evidence.json`; do not present it as the publisher’s answer.

Use `src: "Unit test"` for an actual Unit Assessment item and preserve its official question, option order, and key. Additional questions written from the Reader use `src: "Practice"`, with verbatim Reader evidence. A guide citation at unit level does not turn a Practice item into a guide question. Do not copy a key from a guessed answer or infer one from the Reader. Official keys belong in `work/chNN/keys.json` with their source, supplied by the coverage task.

The assessment extractor is known to miss this guide’s tightly spaced heading. There are 20 official Unit Assessment questions; rely on the hand-checked transcription and allocation, not an extractor result of zero. Activity pages and timeline cards may be absent, shared, or repeated across chapters. Include only what the checked mapping assigns, and keep original item numbers in stable IDs.

## Content per chapter (minimums)

Use standard 2: 30+ panels in 4–6 sections; a Quick path of 8–16 `core` panels with at least one per section; 2–3 checkpoints after each section; 15+ Boss quiz items; 8+ Fact or Fib items; 4 Think deep questions covering `why`, `compare`, `whatif`, and `judge`; order, cause, and bookQuotes games; 8+ fill-ins; vocabulary cards; and guide Q&A with 4 `core` items. Every panel needs a verbatim `book` passage and printed Reader page. Plan and present the panel count before any later image generation.

Do not manufacture official activities, quotations, causes, or dates to fill a count. If a source cannot support a prescribed game or minimum, record the precise source constraint for the coordinator rather than inventing content. Dialogue written for the comic is dramatization. Only actual contiguous words printed in the Reader may become a “real words from the book” quotation.

Write original explanations for Grade 4 with short, clear sentences, while retaining the Reader’s exact longer quotations. Explain new words at first use. The book’s sidebar vocabulary is the first source for definitions. The combined Reader’s glossary is outside this unit’s chapter ranges; do not silently expand a chapter to include it.

## Known align traps (write it right the first time)

- Fact-or-Fib explanations start with “True.” or “Fib.”, and cite a Reader page.
- Every kid-written vocabulary definition needs a `vocab|word|reason` line in `align-exceptions.txt`; the Reader’s own sidebar definitions do not.
- Wrong-year distractors need `num|YEAR|deliberate distractor` lines. Never use an invented year as a correct answer.
- Evidence with “no,” “not,” or “never” for a positive answer needs a `neg|id|reason` line; prefer evidence without that trap.
- The right option must share more words with its evidence than any wrong option. Avoid distractors assembled from evidence words.
- “Who said it” quotes must be one contiguous run of Reader text. Do not stitch around a narrator’s “said” clause.
- A sentence crossing a page break cites both printed pages. Evidence must start on the first cited page. In Chapter 3, the final conversion sentence crosses printed pages 24–25; in Chapter 5, Saladin’s protection of inhabitants crosses pages 39–40.
- `alignCommonWords: true` permits plain connecting words; it does not permit new historical facts.
- Use printed pages in lesson evidence and PDF pages only for extraction ranges. Keep `trim: false` and the explicit whole-page ranges. Never index the combined Reader blindly: the African part starts its own Chapter 1.
- Plain PDF text can join words, and layout extraction can interleave vocabulary, captions, and map labels. Setup repairs these with `python3 <unit>/work/repair-reader-order.py` after `read-text.py`; re-run it whenever regenerating Reader text. Re-run `work/apply-guide-repairs.py` after `extract.py` to restore the verified assessment/report notes. The repair scripts and audit files are part of the shared `work/` transfer. Verify a doubtful sentence in the PDF before using it as verbatim evidence.
- Keep the Chapter 1 schoolboy Ali (`ALI_STUDENT`) separate from Muhammad’s cousin Ali (`ALI_SUCCESSION`). Muhammad al-Khwarizmi (`AL_KHWARIZMI`) is a different person from the Prophet Muhammad. Ibn Sina and Avicenna are one person; Richard I and Richard the Lionhearted are one person.

### Chronology and attribution that need care

- The usual visual era is Arabia and the Islamic world in the 600s–1400s CE. The Reader explicitly begins Muhammad’s biography in about 570 (p. 12) and ends with Ottoman events in 1529 and 1571 (p. 43). Permit only those passage-specific extensions; do not change the source to fit a narrower style date. Chapter 1’s narrative is Cairo in 1082, while its captions and conclusion compare with today. Do not turn a modern reference photo into an early-period skyline.
- Reader p. 15 dates the first vision to 610 and p. 21 dates Muhammad’s death to 632, but p. 21 also says “Thirty years passed between Muhammad’s first vision and his death.” Preserve the source text and flag this mismatch. Do not create a computed-years question or chronology game from the conflicting duration; use the explicit event dates without silently rewriting the passage.
- Reader p. 24 moves from expansion within a hundred years of 632 to the conquest of Constantinople in 1453. Keep these as separate periods; do not place 1453 inside the earlier hundred years.
- The Reader’s printed order is not chronological order: Chapter 5 discusses 1189–1192 and then learning in 1140, followed by 1453 and the 1500s. Order games require explicit dates or source-stated before/after relations.
- Preserve “Muslims believe,” “he believed,” “It is said,” “appears to,” and similar wording. The vision, revelation, and Koran passages describe belief; do not turn them into an unattributed universal claim. Keep the schoolroom dialogue’s wording and the later biography’s wording distinct rather than blending their accounts.
- Activity Page 5.2 (guide PDF 72, printed 67) prints the Third Crusade as 1189–1991, while the Reader p. 38 / PDF 41 gives 1189–1192. Preserve the source transcription but use the Reader’s date in taught content; do not reproduce the guide’s apparent typo as history.
- Activity Page 5.1 (guide PDF 70, printed 65), item 10, repeats the end of its definition. The repeated tail is a source defect, not an extra definition or item.
- The official answer for Activity Page 3.1, item 6 (guide PDF 74, printed 69), calls 6,000 miles “almost twice” 2,700 miles. Preserve the raw official key and record the conflict; do not teach or quiz that erroneous comparison. An authored answer must not silently claim to be a corrected official key.
- The guide’s optional “Art of the Koran” activity (PDF 37–38) and Chapter 4 Dome of the Rock, Court of the Lions, and Taj Mahal activities (PDF 43–46) rely on externally linked artwork. The zip supplies their guide questions and answers, not those external artworks. Do not add visual facts from an unseen linked image. The guide explicitly dates the Taj Mahal to the 1600s (PDF 46), outside this unit’s medieval setting; it must not appear as a medieval building.
- The Chapter 4 art/architecture timeline card (timeline PDF 11) prints no date, although the guide PDF 43 groups both Chapter 4 cards under the 1000s. Do not call 1000s a date printed on that card or apply it to every named building.
- The guide or timeline may supply information outside a chapter’s Reader pages. Record that provenance and do not use it as if it were a verbatim Reader sentence. Escalate a substantive source conflict to the coordinator.

## Hard parts

Teach the Reader’s account respectfully. The Chapter 1 question about worshipping Muhammad is deliberately corrected by Yusuf: Muslims worship God alone and honor Muhammad as a messenger (p. 6). Keep that distinction clear. Explain religious ideas through the Reader’s attributed descriptions; neither caricature worshippers nor imply that all members of a religion act alike.

Chapter 3 describes the expulsion, killing, and enslavement of Jewish people in Medina (pp. 20–21), warfare, and a later policy for “People of the Book” (p. 25). Chapter 5 describes crusaders attacking Muslims, Jews, and eastern Christians (p. 37), followed by both continuing distrust and exchange of knowledge (p. 41). Keep the named time, actors, and context. Do not erase these passages or generalize their actions to present-day people. Explain “heretic” and “infidel” as labels used by people in that history, never labels for the child to apply to neighbors.

Pictures show the non-graphic setting, departure, defense, aftermath without victims, or discussion that the passage supports. No blood, wounds, executions, corpses, or graphic suffering. No invented humiliating costumes or villainous physical features. Saladin’s restraint in Jerusalem and the unarmed pilgrimage agreement remain explicit where taught (pp. 39–41). Do not invent a meeting, friendship, or handshake between Richard and Saladin: the Reader describes mutual respect and an agreement, not a face-to-face encounter.

## Pictures

Recurring references live in `work/characters.json`. Scenes use tokens such as `{KHALID}`, `{YUSUF}`, `{CAIRO_MOSQUE}`, `{KAABA}`, `{SALADIN}`, and `{RICHARD_I}`. Each entry identifies Reader facts and separates any visual interpretation from historical evidence. The Reader rarely describes appearance: do not add unsupported hair colors, eye colors, scars, heraldry, ages, or signature clothing as facts. The accepted pilot establishes consistent incidental appearance.

**Never depict the Prophet Muhammad’s face or figure at any age.** This includes his back, silhouette, shadow, reflection, and isolated hands attributed to him. `{PROPHET_MUHAMMAD}` expands to a prohibition, not a request for a portrait. Show only a source-supported setting, objects, other people, or light with no human outline. In the holy-stone story, the cloak and stone and other clan leaders’ hands can carry the event; do not show Muhammad placing or sliding the stone. In the vision passages, an empty setting or non-figurative light can accompany the attributed text without inventing a divine or human appearance. Do not copy a source illustration that violates this ban.

**Absolutely no text in generated pictures:** no letters, numbers, captions, signs, scripture, equations, calligraphy, or pseudo-writing. This applies especially to the Kaaba covering, mosque decoration, manuscripts, coins, and the Chapter 4 calligraphy and mathematics passages. Teach calligraphy, numerals, and manuscript titles in HTML text outside the image. Show the act of writing through a blank or concealed surface, or use the Reader’s non-letter geometric patterns; never substitute fake Arabic. Generated architecture must remain free of calligraphy.

Use `imageProvider: "codex"`. Style references remain empty until the coordinator chooses accepted pilot images. One continuous illustration fills the image edge to edge, with the main action and faces below the upper quarter and more of the same setting above. No border, inset, white margin, empty band, or paper edge. Use warm ink-and-watercolor historical illustration consistently with the manifest. The scene must specify who stands, kneels, holds, carries, or faces what, and include only the named people, animals, buildings, and objects.

Maps, geographical outlines, exact number displays, and diagrams are deliberate SVG/HTML work, never generated raster fact carriers. A picture question may test only what its panel’s Reader sentence establishes, never an incidental artist choice. Do not turn the Reader’s counts of steps, mosques, or libraries into a picture that pretends to display every item.

After the pilot, a correction for one picture belongs in that chapter’s `picfix.json`; a recurring reference change goes through the coordinator because changing `characters.json` invalidates existing content-review fingerprints. This setup creates no chapter script, scene list, generated image, or content-review result.
