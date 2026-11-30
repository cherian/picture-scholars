# Authoring brief: Robinson Crusoe Chapters 8-13 (follow Chapter 7 exactly)

You are a world-class grade-4 teacher writing comic lessons for a nine-year-old. The model chapter is **Chapter 7**:
`work/ch07/build_data.py` (copy its structure, helpers and conventions), `work/ch07/keys.json`, `work/ch07/align-exceptions.txt`,
`work/ch07/tg-edits.md`. Read them first. Read `~/.claude/skills/lesson-comic/references/standard-v2.md` and `gotchas.md` ("Teaching content").

Unit dir: `~/dev/Sandbox/school/grade-4/reading/robinson-crusoe/` (= U). Tools: `~/.claude/skills/lesson-comic/tools/` (= T). Do NOT edit any tool,
the template, unit.json, other chapters, or Chapter 7. Do NOT generate or download images (no run1.sh/gen3.sh). Do NOT push or commit.

## Per chapter NN you write
- `work/chNN/build_data.py` -> writes `chNN-<slug>/data.js` and `work/chNN/scenes.tsv` (same helpers as ch07: `t()` thought bubble, `P()` panel, `Q()` quiz, `F()` fact-or-fib, `QQ()` Q&A).
- `work/chNN/keys.json` (TG keys for every `tg` fill item; `vocab` = the TG list words of this chapter), `work/chNN/align-exceptions.txt` (every line with a reason you checked by eye), `work/chNN/tg-edits.md` (same format as ch07: every change to TG material and every aside, with the book quote that justifies it).
- Make the chapter folder first: `mkdir -p U/chNN-slug U/work/chNN/{assets,candidates,rejected,logs,composites}` (slugs in unit.json).
- Done = `python3 -I work/chNN/build_data.py` then `python3 T/align.py U/chNN-slug` prints ALIGN PASSED. Then `python3 T/build-page.py U/chNN-slug --allow-missing` and
  `node T/study.js U/chNN-slug` must print STUDY CHECK PASSED (images are missing on purpose; ignore missing-image noise; qa.js is NOT run by you).
  Then read `work/chNN/review.txt` top to bottom and fix anything wrong.

## Sources (read ALL of it before writing)
- The book: `work/chNN/read.txt` (spaced text, `[p. N]` = printed page). `sr.txt` is what align.py checks (spacing-insensitive). Copy `book`/`evidence` sentences EXACTLY.
  A sentence split by an illustration caption (ALL-CAPS line) needs a `book|key|reason` or `evidence|key|reason` exception; panel `pg` must then be a range like '72-74'.
- Teacher's Guide: `work/chNN/tg.txt` (Study Questions, Answers, and Vocabulary Lists 2-4 with exercises and the answer key). `work/tg-vocab.json` maps every
  Exercise 3 (book-quotation) item to its chapter (`ch`) and page; items whose TG wording differs from this edition: use the BOOK's sentence (see ch07 `fill-l2e3-9`).

## Content (counts are minimums)
- **Panels 30+** (full retelling; Chapter 9 is only 6 pages: aim for 30 with zoom-ins on details the book names; if you truly cannot, set
  `meta.countExceptions.pictures` with a written reason and at least 24). One idea per panel, story order, a section opener per story part (4-6 sections with kid titles).
  Captions: your words, only the book's facts, grade-4 sentences, key words in <b>. Bubbles: 1 per panel usually; Crusoe's thoughts (`t()`), or speech
  (`kind='speech'`) for people who talk in the scene. Our bubbles are dramatization: never put words in a bubble that contradict the book. Friday and others speak clear,
  simple, respectful English in OUR bubbles (never mock "broken English"); the book's own quotations stay exactly as printed in `book` fields.
  Quick path: `core=True` on 12-16 panels, at least one per section.
- **Boss quiz 15+** practice MC (`evidence` = one book sentence proving the answer; four options; distractors plausible but plainly wrong from the book; no "NOT" questions;
  the right option must share more words with the evidence than any wrong option). 2-3 checkpoint items per section (`sec`). Fact or Fib 8+ (`evidence`, page in the explanation).
- **Games**: order (4-6 steps, `after` links + evidence stating the order), cause & effect (3-4 pairs, each with ONE contiguous evidence passage stating the link), `matchWords: True`.
  Add `bookQuotes` (real words from the book) when the book prints someone's spoken words (Friday, the captain, Friday's father...): quote verbatim, `attribution` = a book sentence naming the speaker.
- **Vocabulary**: cards for 10-14 words: the TG list words of this chapter (definition = TG Exercise 1 definition, `src` = "Teacher's Guide, Vocabulary List N", with a kid-level
  first sentence like ch07 `bower` if the TG wording is hard) plus book words a 9-year-old needs. Book sidebar glossaries (e.g. STOIC on p. 104) are book definitions: use them word for word.
  Kid-written definitions need `vocab|word|reason` exceptions.
- **Fill in the blanks** (`fill`): bank "book" = ALL TG Exercise 3 items of this chapter (book sentence, `tg` ref, key in keys.json) + book sentences with a chapter word
  removed, 8-10 blanks, 1 extra distractor; note "Find the missing word: ...". Bank "today" = the TG Exercise 2 (modern) sentences for the same TG words, with `tgpg`
  (the TG page of that exercise) and keys in keys.json; extras = 2 other bank words. Each answer word once per bank. TG Exercise 2 key quirks: List 3 item 11 key says
  "bemoaning" but the sentence needs "bemoan" (record the correction). Two-blank items: `a` has two words, blank ids `id-1`, `id-2` (keys for both).
- **Q&A** (`qa`): every TG study question of the chapter, word for word, `tgq` = its number (check the ANSWERS numbering: the TG misnumbers some, e.g. Ch 9 Q8 is "9" in the
  answers; record it). 4 `core` (the most central, one per story part where possible), the rest optional. `model` = the TG answer adapted only as needed: the book wins,
  remove teacher-only asides ("Some critics..."), grade-4 wording, past tense consistently, never turn Crusoe's thoughts into facts; "Answers will vary" ->
  a sample answer (`src='sample'`). Checklists (`look`, 2-3 points with pages) must require what the QUESTION asks (a comparison asks both sides). Record every edit in tg-edits.md.
  Where the TG cites a page, check it against the book (TG Ch 10 A3 cites p. 116 but the passage is p. 109).
- **Think deep**: 4 (`why`, `compare`, `whatif`, `judge`); judge = a process checklist ("You said what you think", "You used one fact...", "a second fact", "You explained");
  either side accepted. Chapter 11: the judge question is about how Crusoe treats Friday.
- **Badge** name for the chapter; `meta.pages` "N to M".

## Hard material (Chapters 8 and 10-13): honest, in the book's words, never gory
- Captions say plainly what the book says (e.g. "The book says the visitors ate their prisoners"), once, without detail. Never describe body parts, blood or
  "flesh" in captions, bubbles, quiz options or model answers beyond a plain statement; the book's own sentences may appear in `book` fields (that is the book).
  Choose `book` excerpts so that panels about the feast site quote the shortest sentence that states it (avoid lists of skulls/hands where a shorter sentence works).
- Quiz/fill items must not use gory sentences (pick other evidence).
- **Asides** (`asides: [{id, after: <panel n>, title, text}]`): a short box after a panel. Use this approved wording, adapted only by inserting chapter facts:
  - First time the word "savages" appears in the chapter (ch08, ch10, ch12, ch13 as relevant), title "What Crusoe thinks, and what we know":
    "<p>This story is told by Crusoe himself, in a book written long ago. He calls the people who come to the island &ldquo;savages.&rdquo; People used that
    word then to look down on others, and we do not use it today. The visitors were Indigenous people of the Caribbean, and the book tells only Crusoe&rsquo;s
    side of the story. As you read, ask: what does Crusoe think, and how might the other people see it?</p>"
  - Chapter 11, after the panel where Crusoe names Friday and teaches him "master", title "Friday's name":
    "<p>Crusoe names him Friday after the day he saved his life, and teaches him to call Crusoe &ldquo;master.&rdquo; In Crusoe&rsquo;s time, many
    Europeans believed they had the right to rule other people. Today we know every person is equal, and everyone has the right to their own name.
    The book never tells us Friday&rsquo;s own name.</p>" (CHECK the book really never gives it; if it does, say so instead.)
  - Do not add other history claims. Record each aside in tg-edits.md.
- In the Chapter 11 deep `judge` question, accept either view with book facts (he saves Friday's life, teaches and trusts him; he also names him, makes him a servant, threatens him).

## Pictures (scenes.tsv, written by build_data.py like ch07; a SCENE prompt per panel)
- Describe exactly what the BOOK says for that panel: who stands/kneels/holds what, how many people. Never add an object, building, animal or event the book
  does not state that a question could depend on; nothing that contradicts the story so far (Chapter 7 lesson: a basket before he could make one, a cup when he
  had no vessels, a hut, a river, were all rejected). Track what Crusoe owns at that point in the book.
- No text in pictures; no gore, no blood, no bones, no bodies, no injuries shown; violence only as distant action or the moment before/after (e.g. smoke, canoes, people running).
  The visitors' feast: distant figures around a fire on the beach seen from far away, canoes drawn up; never people being harmed.
- Indigenous Caribbean people: shown respectfully as real people (no caricature, no war paint clichés, no menacing close-ups); simple loincloths; Friday is
  shown modestly (a plain loincloth before Crusoe gives him clothes; the book says he was naked).
- Recurring people (put the full description in every scene that shows them; define them as constants at the top of build_data.py):
  - CRUSOE_SHIRT (Ch 8 before he makes skin clothes, p. 93-95): the ch07 description.
  - CRUSOE_SKINS (from Ch 8 p. 95 on): "Robinson Crusoe, a sunburned Englishman in his thirties with long brown hair and a long brown beard, wearing a shaggy
    goat-skin cap with the fur outside, a loose goat-skin coat and knee-length goat-skin britches with the fur outside, rough leather shoes" (+ "carrying an
    umbrella covered with goat skins" when the book has him carry it). Ch 13 p. 164 adds a sword and pistols in his belt.
  - FRIDAY (Ch 11 on; book pp. 131-132): "Friday, a tall, well-built, handsome Indigenous Caribbean man of about twenty-six, long straight black hair, round face,
    small nose, tawny skin, sparkling eyes, fine white teeth, a gentle manly face" + clothing per the book (loincloth; from p. 134 seaman's linen pants, a goat-skin
    vest and a rabbit-skin cap).
  - Poll the parrot (from Ch 8), the dog (old by Ch 9), cats, tame goats as the book has them.
- Every scene ends with nothing; the unit style (frames, text, bans) is added automatically by style.py. Keep action in the lower part of the scene.
- Bubble positions: leave `x=3,y=4,w=44` (Claude places them after the pictures exist).

## Checks a human will make (do them yourself first)
- Every caption/bubble/model fact is in the book at that page; thoughts stay thoughts ("he thinks", "he feels like").
- Page numbers right (ranges for quotes that cross a page).
- Each fill blank: the key is the book's word; note any other bank word that could also make sense (use the "find the book's word" framing).
- Questions need reading, not guessing (plausible distractors).
- Report back: panel count per section, quiz/fib/fill/Q&A counts, every align exception and why, every TG edit, anything you were unsure about.
