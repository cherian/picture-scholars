## Sources

- **The book**: *The Life and Strange Adventures of Robinson Crusoe* by Daniel Defoe, edited and abridged by Michael J. Marshall, Core Knowledge Core Classics (Core Knowledge Foundation, 2001). CC BY-NC-SA 4.0 (book p. A, the license page). In `source/robinson-crusoe.zip` as `Reader/CC_RobinsonCrusoe_Reader.pdf` (moved from Downloads on 2026-10-12). PDF page = printed page + 14.
- **The Teacher's Guide**: *Teacher's Guide to the Core Classics Edition of Daniel Defoe's Robinson Crusoe* by Kathy Sublette (copyright 2003 Core Knowledge Foundation), downloaded 2026-10-12 from https://media.btsb.com/TitleLessonPlans/906.pdf, in the zip as `Teacher/RobinsonCrusoe_TG.pdf`. "Provided as a free resource ... Resale of these pages is strictly prohibited." The TG has its own copyright notice, reproduced below; the Reader’s CC notice is not a licensing statement for this separate guide. This project excludes TG contributions from the Reader’s CC grant and keeps the unit on family computers. Family-only distribution is a project restriction, not a claim that it grants permission to reproduce or adapt the guide.

## Teacher’s Guide rights notice checked in the supplied PDF

The separate Teacher PDF’s title page (PDF p. 1) names Kathy Sublette and states “Copyright 2003 Core Knowledge Foundation.” Its complete use notice reads:

> This online edition is provided as a free resource for the benefit of Core Knowledge teachers and others using the Core Classics edition of Robinson Crusoe. Resale of these pages is strictly prohibited.

The Publisher’s Note (PDF p. 2) describes the questions and activities as options teachers may select. Neither quoted notice contains a Creative Commons grant. These are the notices supplied with the guide; the project does not claim any additional publisher permission. The page credit’s CC exclusion distinguishes this separate TG material from the licensed Reader, while the family-only restriction states the project’s distribution policy.

## Attribution and scope

The required page credit identifies the source of borrowed Teacher’s Guide material. This includes reproduced study questions and vocabulary exercises, and adapted TG model answers. The Teacher’s Guide copyright and exclusion from the Reader’s Creative Commons license apply to those TG contributions. Original sample answers and added Reader-based exercises are separately identified in the lesson data and chapter decisions; the credit does not mean they were written by Kathy Sublette. The unit remains for family use.

## Reading and picture targets

Grade 4 is the target for newly written explanations and glosses. Exact Reader and TG quotations can be longer or harder, and vocabulary cards explain selected words rather than every unfamiliar word. The unchanged unit style’s island-era description is the default for island scenes. Individual scene prompts supply the actual chapter location and date: early chapters include York, Hull, London, Sallee, the African coast and Brazil, beginning with the 1651 voyage; the island default does not relocate those scenes.

## Rules this unit follows

- The Reader controls story facts. The lessons also include clearly labelled Teacher's Guide interpretations, original sample answers and approved editorial framing. Adaptations and distinctions are recorded in each chapter's `work/chNN/tg-edits.md` (copied below).
- **Multiple choice** (Boss quiz, checkpoints, Fact or Fib): every answer is proved by a sentence copied from the book (`evidence`, checked by `align.py`).
- **Fill in the blanks**: Teacher's Guide vocabulary exercises (key in `keys.json`, from the TG answer key except documented corrections such as Chapter 8’s bemoaning-to-bemoan correction) and the book's own sentences with one word removed (the book is the key). Every blank is a graded item.
- **Q&A paragraphs**: the Teacher's Guide study questions, word for word. 4 core questions per chapter; the rest under "More questions". She writes, then opens an adapted TG model answer or a separately labelled original sample answer (edits recorded below) and ticks a "Did you mention...?" checklist. Not graded; saved in her browser; a "For a grown-up" box shows her answers beside the models.
- **Hard parts** (Chapters 1-6 also include capture, enslavement, the sale of Xury and a slave-trading voyage; Chapters 8 and 10-13: "savages", cannibal feasts, killings, Friday calling Crusoe "master"): taught honestly in the book's words, no gore in any picture, and a short "What Crusoe thinks, and what we know" box that attributes the views to Crusoe, the narrator.
- Speech and thought bubbles are written for this comic; the book's own words are in "What the book says" under each picture.

## Teacher's Guide vocabulary lists: which chapter each book-sentence exercise belongs to

Found by putting the official answer into each Exercise 3 sentence and finding it in the book (`work/tg_extract.py`). Items whose TG wording differs from this edition were placed by hand.

- **List 1**: misery (item 1, ch 1, p. 3); moderation (item 2, ch 1, p. 4); temperance (item 3, ch 1, p. 4); reflect (item 4, ch 1, p. 6); reproached (item 5, ch 1, p. 6); repentance (item 6, ch 1, p. 7); melancholy (item 7, ch 1, p. 9); calling (item 8, ch 1, p. 9); integrity (item 9, ch 2, p. 12); embarked (item 10, ch 2, p. 12); cargo (item 11, ch 3, p. 24); dismal (item 12, ch 3, p. 25); prospect (item 13, ch 4, p. 30); salvaging (item 14, ch 4, p. 29: title-only source item, omitted from the book-sentence bank); stow (item 15, ch 4, p. 37)
- **List 2**: fortify (item 1, ch 4, p. 41); secure (item 2, ch 4, p. 42); subtle (item 3, ch 5, p. 46); providence (item 4, ch 5, p. 46); rational (item 5, ch 5, p. 48); reckoning (item 6, ch 5, p. 49); dejected (item 7, ch 6, p. 58); bower (item 8, ch 7, p. 75); sow (item 9, ch 7, p. 76); infinite (item 10, ch 8, p. 81); anguish (item 11, ch 8, p. 83); idle (item 12, ch 8, p. 84); remedy (item 13, ch 8, p. 85); covet (item 14, ch 8, p. 92); ingratitude (item 15, ch 8, p. 93)
- **List 3**: enterprise (item 1, ch 8, p. 96); venture (item 2, ch 8, p. 97); bemoaning (item 3, ch 8, p. 99); terror (item 4, ch 9, p. 106); racked (item 5, ch 10, p. 109); delusion (item 6, ch 10, p. 110); inhuman + brutality (item 7, ch 10, p. 115); cutlass (item 9, ch 10, p. 116); retreat (item 10, ch 10, p. 119); bolted (item 11, ch 11, p. 127); humble (item 12, ch 11, p. 132); submission (item 13, ch 11, p. 132); hankered (item 14, ch 11, p. 133); precautions (item 15, ch 11, p. 135)
- **List 4**: deceit (item 1, ch 11, p. 143); wariness (item 2, ch 12, p. 150); nimble (item 3, ch 12, p. 153); mutinied (item 4, ch 13, p. 166); gallows (item 5, ch 13, p. 168); mused (item 6, ch 13, p. 168); stave (item 7, ch 13, p. 168); conspiracy (item 8, ch 13, p. 169); volley (item 9, ch 13, p. 170); ebb (item 10, ch 13, p. 173); rogue (item 11, ch 13, p. 173); incorrigible (item 12, ch 13, p. 176); villainous (item 13, ch 13, p. 176); relics (item 14, ch 13, p. 177)

## Chapters 1–6 provenance and editorial decisions

The Reader is the authority, including where its sentence differs from a Teacher's Guide vocabulary quotation. Chapters 1–6 use `work/tg-vocab-ch01-06.json`; the earlier `work/tg-vocab.json` remains unchanged for Chapters 7–13. The guide's title-only “Salvaging the Wreck” vocabulary item is documented in Chapter 4's rulings. All chapter-specific Teacher's Guide adaptations and sensitive-content asides are recorded below. Slavery is addressed plainly with the approved explanation that no person should own or sell another person. Pictures show African people and Moors with dignity and modest clothing, and danger without gore.


## Recorded chapter decisions

### Chapter 1


Sources: Kathy Sublette 2003 TG Study Questions p.19, Answers pp.33-34, Vocabulary List 1 pp.64-70, key p.92; Reader printed pp.1-10. The Reader is law.

## Counts
33 panels: a 7, b 7, c 7, d 7, e 5. Quick path 14 panels. Boss 15; checkpoints exactly 2 per section; Fact or Fib 8; fill 8 book + 8 today; Q&A all 11 TG questions, exactly 4 core (1,3,6,8); 12 vocabulary cards; order 6; cause 3; deep all four levels; badge.

## Q&A model edits
Questions are copied word for word from the QUESTIONS block, preserving curly apostrophes and Chapter capitalization. Models 1-9 use TG answers adapted into the past tense and grade-4 words.
- Q1: removed parenthetical inference about landed gentry/property because the Reader does not say he bought property; attributes promised ease to the father, not guaranteed fact.
- Q2: removed TG claim that Crusoe makes decisions quickly: Reader p.5 explicitly says 'However, I did not act hastily.' Kept restless thoughts and the advice wearing off.
- Q3: shortened family response, retaining one-voyage condition and the mother's refusal (p.5).
- Q4: uses companion, Hull and London exactly as Reader p.5.
- Q5: retains drink and company without celebrating drinking; picture shows only the calm deck, no drinking.
- Q6: checklist compares first storm (dismissed as squall by friend) with second (experienced sailors afraid and leaking ship), pp.7-8.
- Q7: TG question says 'boat sinks'; retained question verbatim, model explains the SHIP sank and a rescue boat brought the men to shore (p.8). No boat sank in this chapter.
- Q8: removed extended Jonah explanation and interpretation of vocation; retained the master's own calling/duty versus Crusoe's trial; the warning is attributed to the master, pp.9-10.
- Q9: shortened warning to disasters and return home, p.10.
- Q10: ANSWERS block replaces the question with 'What weakness ...'; actual question asks to interpret last sentence and agree/disagree. Used a sample answer directly answering the printed question, supported by p.10. Numbering 1-11 is otherwise consistent.
- Q11: TG 'Answers will vary' becomes a clearly labelled sample of family advice. Its personal example is invented for the exercise, not a claim about Crusoe; Reader connection p.5.

## Vocabulary and fill
TG list words for this chapter: misery, moderation, temperance, reflect, reproach, repentance, melancholy, calling. Definitions = Exercise 1 exactly. Prospect also uses TG definition; vow, hold, conscience are kid definitions with align exceptions.
All eight Exercise 3 items represented. Book sentences replace TG framing/edition differences in items 1,3,4,7,8 (and full sentence supplied for item 2). Item 4 reproduces this edition's 'reﬂect' ligature in the answer to preserve exact source spelling. Item 3 begins with capital Temperance, so its book-bank key is capitalized; modern-bank key retains TG lowercase. Item 8 quote runs across pp.9-10. Both moderation/temperance occur in the same source sentence; bank requests the book's exact word and surrounding text rules out the other. Modern sentences are TG Exercise 2 verbatim, key p.92, with correct TG page 67 or 68. Extras are short.

## Alignment exceptions
Full eye-checked reasons in align-exceptions.txt: one sidebar-split quote pp.4-5; three kid definitions; five negation mismatches caused by unrelated clauses in evidence; three deliberately wrong dates in mc-5. No content invented to satisfy a check.

## Images and safety
Scenes define full recurring descriptions: Crusoe, father, mother, companion, ship master. First voyage 1651 means Crusoe is nineteen. No inappropriate survival gear. The second ship is present only in the rescue scene the Reader states. No drowning bodies; ship sinking at a distance; no battle depiction for older brother. Art prompts have explicit counts and bans.

## Codex review response
F1 corrected father description to 'father from Bremen' in constant and all generated scene prompts (Reader p.1).
F2 retained exact TG question per user rule and added visible note explicitly distinguishing sinking ship from rescue boat, with exact p.8 sentence. The requested question rewrite conflicts with word-for-word TG requirement; no inaccuracy is left unexplained.
F3 corrected seamen-fear checklist citations to pp.7-8.

Root review refresh: panel33 explicitly labels its reflective bubble Older Crusoe and its scene as a visual memory, preserving the older-narrator timing of p10. Existing young-journey illustration is a recap, not an assertion that he had the later insight then. Narrowed mc13 explanation page to9.

### Chapter 2


Sources: Kathy Sublette 2003 TG Study Questions p.20, Answers pp.35-36, List 1 Exercises pp.64-70, key p.92. Reader printed pp.11-20.

## Counts
34 panels by section: a 6, b 8, c 7, d 6, e 7. Boss 15; checkpoint 2 per section; fib 8; fill 8 book + 2 today; Q&A all 10, exactly 4 core (2,4,6,8); 12 vocabulary cards; order 6; cause 3; four deep levels; badge. No generated maps; book geography remains prose, with no unrequested geography claims.

## All Q&A model edits
Questions remain word for word from the QUESTIONS block, including TG's 'Portugese' misspelling in Q8 and 'dialog' in Q10. Answer numbering matches questions 1-10; no misnumbering.
- Q1: past tense; removes inferred trading lessons ('must have learned') and retains explicit navigation and becoming sailor/merchant (p.12).
- Q2: past tense and simpler words; attributes fulfillment of the father's warning to Crusoe's thought (p.13), rather than treating a prophecy as established truth.
- Q3: plain past tense, garden/house, cabin and fishing, pp.13-14.
- Q4: drops TG's claim 'first time in two years' alone in command (Reader gives two years with no escape chance, not explicitly no command). Calls the companions 'man and boy' rather than asserting both were slaves; Reader pp.14-15 does not explicitly say both were. Extra provisions include three muskets.
- Q5: removes teacher-only egocentricity/Defoe intent commentary. Uses a labelled sample opinion, not an authoritative right answer to a moral question. Describes tossing Moor overboard, threat, and Crusoe's belief he reached shore (pp.15-16), without asserting arrival as narrator-confirmed fact.
- Q6: past tense, clear reason for false heading and southward turn, p.16; no added route facts.
- Q7: exact chain from book: shoots leopard; people astonished at gun; they receive meat, he receives skin plus food/water (pp.18-19). No gore. Unlike TG, does not assert both creatures were leopards: only the killed one is identified.
- Q8: past tense and simpler wording; refuses payment for rescue, explains need to live in Brazil, p.20. This generosity is toward Crusoe; does not excuse buying Xury.
- Q9: TG says Crusoe immediately accepts and feels guilty. Reader says 'very reluctant' and does not say guilt. Sample preserves reluctance, Xury's help, sixty pieces, ten years with Christian condition, and Xury's willingness (p.20). Removes teacher-only comparison to Friday and 'letting Crusoe off the hook'. Opinion supported by book facts; slavery is still wrong.
- Q10: TG 'Answers will vary' becomes clearly labelled dialog written for this page. It imagines the Moor's return as question requests; Reader only says Crusoe has 'no doubt he reached it' (p.16). No claim actual dialog occurred. qa-evidence supplies exact overboard/swimming book passages.

## Fill/vocabulary
All TG book items: l1e3-9 integrity uses this Reader's sentence (TG has edition differences); l1e3-10 embarked uses complete Reader sentence, interrupted by map labels in extraction. TG modern items l1e2-10 and l1e2-12 copied verbatim; exact keys integrity/embarked, TG p.92. Six extra book blanks are exact Reader sentences. Each bank requests the book's exact word, each answer once, short extras. Integrity and embark definitions are exact TG Exercise 1 definitions; rigging is the exact Reader sidebar; other cards are kid definitions, recorded in exceptions.

## Approved asides and hard content
- after panel 7: approved slavery aside verbatim. Book p.13 'I was kept by the pirate captain and made his slave' and 'I thought about nothing but escape' justify episode facts. No added historical claims beyond parent-approved wording.
- after panel 34: approved Xury aside, with necessary edition fact 'if he becomes Christian' added, and 'Crusoe accepts this deal' replacing unsupported claim he thinks it fair. Book p.20: 'He offered me sixty pieces of gold for Xury, but I was very reluctant to sell the poor boy’s liberty'; 'The captain said he would give the boy a written contract to set him free in ten years, if he turned Christian'; 'Upon Xury saying he was willing to go to him, I let the captain have him.' Clearly states selling a person is wrong.
- Shore people called African people/people on shore; no quoted nakedness or demeaning label in lesson prose. Pictures use modest wraps and dignity. Threat to Moor is captioned without close struggle or weapon aimed; wide shot of swimmer in calm water. Threat to Xury stated without graphic quotation. Leopard death stated plainly, image shows aftermath with animal entirely out of view. Pirates' attack is distant ships only, no bodies or injury.
- Recurring persons have constants and full expansions: Crusoe, Xury, adult Moor, pirate captain, Portuguese captain, honest first captain, African shore group. Boat has one low central cabin; no extra ships except pirate/merchant pair or Portuguese ship in named scenes.

## Alignment
Four honest split-sentence book exceptions (map p.12, glossary p.13, glossary p.15, illustration caption pp.16-17). Three corresponding evidence exceptions for quiz/order/fill. One negation exception explains 'thinking no harm' is not a negation of sailing farther. Vocabulary exceptions document kid definitions and the interleaved Reader rigging glossary. See align-exceptions.txt for exact keys and checked reasons.

## Codex review response
F1 rejected: first aside's historical framing is explicitly approved, word for word, in coordinator/user instructions. It is visibly labelled our framing, not a Reader quotation, and is recorded above.
F2 corrected unsupported 'longer journey' thought to 'The boat now has a little cabin'.
F3 corrected 'Near the Canary Islands' to 'While the ship heads toward the Canary Islands', avoiding an unproved location.
F4 relabelled Q7 as sample because its adapted TG answer supplements the model with Reader details (gun reaction and skin). Book supporting evidence supplied. It still follows TG answer's main event and exercise's book-wins rule.
F5/F6 narrowed MC10 and MC14 citations to p.18 and p.20 respectively.

Final quick path count:15 panels. All34 art accepted; picture review and layout/check log in picture-notes.md. Final content review after picture fixes has no open findings; both retained rejected findings are explicit user-approved adaptations (slavery framing and modest wraps). All final chapter checks passed except standard qa-check intentionally uses inherited legacy skip; strict in-memory QA policy check passed without altering unit.json.

### Chapter 3


Sources: Kathy Sublette 2003 TG Study Questions chapter 3, Answers TG pdf pp.37-38, List 1 Exercises 1-3 and key pp.92-93; Reader printed pp.21-28.
Questions are retained word for word; line breaks normalized. Four core Q&A: 1, 3, 6, 7.

| Question | Model adaptation and reason |
|---|---|
|1|Past tense, plain wording. TG says he starts sugar cane; Reader says he made ready to plant it in the year to come (pp.21-22), so keep preparation rather than claiming a harvested cane crop. Omitted four-year total since Reader gives the sequence more clearly.|
|2|Removed critical terminology and rambling-spirit quotation, kept desire to succeed faster and father's recommended settled life (p.22).|
|3|Plain wording and past tense. Kept the slave-trading purpose honestly; did not say he captained the ship, since he manages the trading (p.24).|
|4|Past tense, same eight-year anniversary (p.24).|
|5|Removed parenthetical classroom instruction about foreshadowing; explained retrospective knowledge of disaster: rebel and fool describes boarding THIS voyage on the eight-year anniversary of leaving his parents (p.24).|
|6|Plain wording: high sea and expectation the surf would dash the boat in pieces (pp.25-27).|
|7|Plain wording, kept limited breath, deep water and impact against rock, without gruesome elaboration (p.27).|
|8|TG says answers vary: supplied a labelled sample title From Success to Disaster, supported by tobacco success and reaching shore alone (pp.22,28). TG ANSWERS misnumbers this last question 7; questions number it 8. `tgq:8` follows questions.|

## Vocabulary and blanks
- cargo and dismal definitions quote List 1 Exercise 1; modern blanks quote List 1 Exercise 2 items 6 and 7, key cargo/dismal. Both on TG pdf p.67.
- Book blanks l1e3-11 and -12 retain their TG keys and use whole book sentences: We had no cargo except such toys as we meant to trade (p.24); Now our case was very dismal (p.25). TG framing omitted, no answer change.
- Six additional book blanks use sugar, reason, tobacco, hurricane, rock and breath. Sugar has its own bank; thought and sea banks separate other contexts. Removed cliff because it also fits the rock sentence; modern cargo bank excludes sugar. Every displayed bank was checked for competing meanings.
- Ten added vocabulary definitions are kid dictionary glosses, individually documented in align-exceptions.txt. No meaning is represented as a book quotation.

## Approved sensitive-content asides
- After panel 12: parent-approved slavery note retained: Crusoe calls purchase of a slave and bond servant part of his plantation success (p.22: I bought a slave and a bond servant also). The later proposal explicitly buys enslaved people to divide among plantations (p.24). Note identifies his business outlook, and says buying and selling people is wrong today.
- After panel 22: approved savages note adapted to people he fears rather than people who visit the island. Reader p.25 says into the danger of being devoured by savages. Removed the later-chapter Caribbean Indigenous identification since this passage does not name the people. No added history claims.
- Loss of shipmates stated plainly at panel 20, only ship and empty sea pictured. No drowning figures, wounds or bodies. Wave panels show empty surf and rocks; aftermath shows uninjured Crusoe alone.

## Counts and checks
30 panels, section counts a8 b7 c7 d8; 16 Boss questions; 8 Fact/Fib; checkpoints 3,3,3,2; 10 fill-ins (8 book, 2 today); 8 TG Q&A; 4 Think deep; 12 vocab cards. 12 core panels. No count exceptions.

Reader extraction interruptions: p.22 BOND SERVANT sidebar; p.25 map/sidebar; all continuous main-text quotations verified against the printed-text sequence. Negation exception mc12 is no sooner ... than, a sequence construction.

Content review pass 1: F1/F2 rejected with explicit reasons: both asides are required parent-approved framing, not source quotations. F3 fixed by removing the unsupported adjective uninjured from last scene; show no visible injury, per picture rule. F4 fixed by completing the pp.27-28 interrupted sentence and citing both pages. F5 removed the numerical conversion from league gloss. mc1 evidence now includes the explicit sugar-learning sentence. No factual content waived.

### Chapter 4


Sources: Kathy Sublette 2003 TG chapter 4 study questions and answers (TG pdf pp.39-40), Lists 1-2 vocabulary and answer keys (pp.92-93). Reader pp.29-42 is controlling. Study-question and ANSWERS numbering agree, 1-10. Questions kept word for word with line breaks normalized. Four core Q&A: 3,4,7,8.

|Question|Adaptation and reason|
|---|---|
|1|Past tense, same ship/tide facts. Says Crusoe saw that staying aboard would have saved the men, retaining the narrator's realization (pp.30-31).|
|2|Avoided TG's easy swim claim: Reader says he could come within a quarter-mile at low tide then swam (p.31), without calling it easy. Added tide moving ship nearer (p.30).|
|3|Plain words; four poles, spare topmast lengths and chests follow p.33.|
|4|Plain wording, same two uses of the tide (pp.36-37). Preserved his bracing chests and waiting, then planted broken oars and ebbing tide.|
|5|Condensed to food, clothes, tools, weapons/ammunition in Reader order (pp.33-34). Tools worth more than gold is Reader's own comparison.|
|6|Past tense, island/continent, inhabitants and other land discovery (p.37).|
|7|Plain words. Does not force the TG's precise second/third-night numbering: Reader narrates increasingly protected tree, chests/boards hut, sail-and-poles tent with circle of chests/casks and blocked door (pp.30,38,41).|
|8|Removed the TG's inferred addiction symbolism from calling money a drug. Kept knife comparison and added that he nevertheless took money (p.42).|
|9|Removed parenthetical literary-critical speculation about materialism. Kept earlier quick-riches ambition and current knife-versus-money contrast; added that he took it anyway (p.42; earlier ambition Ch3 p.22). Checklist cites this chapter's comparison, not a claimed p.42 quotation of the earlier ambition.|
|10|Past tense; storm and disappearance in morning, not a claim to have watched the ship sink (p.42).|

## Vocabulary and fill-ins
- List1 Exercise3 item13 prospect (p.30), item15 stow (p.37); List2 Exercise3 item1 fortify (p.41), item2 secure (p.42). Whole book sentences used, TG framing omitted. Secure sentence uses this Reader's with my wealth about me, not TG with all my wealth about me.
- List1 Exercise3 item14 salvaging is honestly OMITTED from the book bank: it is only the chapter title, not a sentence in sr.txt, and no running-text sentence contains that word. The chapter heading itself remains in the generated page. Salvage is still taught with TG Exercise1 definition and its Exercise2 item8 modern sentence/key; panel31 uses the plain verb to describe saving useful things. No invented book sentence or quotation exception.
- Four more book blanks: knife, biscuits, grindstone, canvas. Book bank 8 blanks, 1 extra. Instructions say find the book's word since e.g. knife/canvas can grammatically fit other blanks.
- Modern bank: List1 Exercise2 item4 stow and item8 salvage (TG p.67), item11 prospect (p.67), List2 Exercise2 item1 fortify and item8 secure (p.74), unchanged words/keys.
- Five TG vocabulary definitions copied from Exercise1: prospect, salvage, stow, fortify, secure. Shoal is the book's sidebar definition, reconstructed across extraction interleaving. Seven kid-level definitions are individually excepted.
- Real words game uses the first-person narrator's own One of those knives is worth all this heap to me, with attribution O drug! I said aloud. Speaker label Crusoe (speaking aloud) explicitly identifies the I of the narrative, not another speaker.

## Pictures and difficult material
- First-night clothes: p.30 says no clothes, but p.31 explicitly says I pulled off my clothes and p.34 names coat and shirt left on the sand. Use the required ch07 CRUSOE clothing description without teaching a clothes inventory from the picture; no nudity. Swimming/climbing undressed shown as empty water/rope instead of a figure. Panels7-10 show food/ship/raft details without a person; the replacement clothes are not shown before p.34.
- Death of companions stated plainly once, without pictures of bodies. Gunshot shown as distant smoke and flying birds; no dead bird, wound or blood. Catlike visitor shown eating biscuit, not menaced with a gun. No cat/dog/pets added to earlier scenes.
- Building sequence: first tree, then low chests-and-boards barricade, then sailcloth tent surrounded by casks/chests. No stake fence, cave, baskets, furniture or later goods.
- No map needed here. Every image is an event or detail from the Reader.

## Counts
36 panels: a6 b8 c8 d8 e6. 15 Boss items (3 checkpoint items per section), 8 fib, 13 fill (8 book/5 today), 10 TG Q&A, 4 Think deep, 12 vocabulary cards, 1 real-words quotation. No count exceptions. Fourteen core panels, at least one per section.

## Content review fixes
Pass 1: F1 rejected because replacing the required verbatim TG question is forbidden and its comparison is supported by Chapter3 p.22 (rash desires of rising fast). Added an explicit cross-chapter note, and rewrote checklist to cite only the present knife-money comparison at p.42. F2 removed Crusoe from early aboard-ship scenes before the clothes search; no premature ship-found clothes. F3 corrected no-time inference to the book's useless-raft-in-gale statement. F4 expanded panel26 citation to pp.38-40. F5 corrected modern prospect item citation to TG p.67. All actual findings fixed.
Pass 2: three model provenance findings suggested unsupported modelSrc book. Rejected with explicit schema/brief reasons: the only permitted values are tg (adapted TG model, documented) and sample (TG answers-vary). No incorrect factual content retained. `codex-review.py check` REVIEW OK. Pre-image `build-page.py --allow-missing` and `study.js`: STUDY CHECK PASSED, no navigation flake, all fill/Q&A/zoom assertions passed. QA evidence policy is legacy, so qa-check exits0 with SKIPPED.

## Proofread corrections
Q1 now says the tide brought the ship within a mile of shore (Reader p.30), rather than overstating its physical condition. Official TG question unchanged. Book grindstone blank replaced by nails from the exact p.40 sentence. Book fortify and secure separated; knife separated from canvas. Each modern TG fill sentence has its own bank with grammatically incompatible extras, preserving every official sentence. See proofread-fixes.md findings20–29.

### Chapter 5


Source: Kathy Sublette (2003), Study Questions Ch5 (TG p.23), answers pp.41-43; List 2 pp.71-77 and key p.93. Reader pp.43-55 is the authority.

## Q&A
All 12 questions are copied word for word from the question block, including Q12’s period before “Explain your choice.” The answer block misnumbers Q12 as **13** and drops “Explain your choice”; use question number 12 and the complete question.

| Q | Adaptation and Reader basis |
|---|---|
|1|Past tense and shorter wording; hollow was not yet a cave, so avoid the TG suggestion it already served as storage (p.44). Keep steep hill, plain, slope to sea and shelter from heat.|
|2|Replace stakes “pointing out” with sharpened stakes in two rows (p.44); chains go BETWEEN rows. Ladder pulled in after he entered, not only at night (pp.44-45).|
|3|Shortened; retain one-blast fear, powder for defense and food, 100 separate parcels (p.45).|
|4|Simpler wording, past tense; retain shooting from above, mother goat and kid that would not eat (p.46). No injury or killing in art.|
|5|Remove inference about a special reason for his survival. Retain his question “Why were you singled out to be saved?”, good with evil, tools/clothes/gun/health (p.49).|
|6|Remove teacher-only narrative-shift discussion. Add square post, shore and landing inscription from p.49. Daily notch, every seventh twice as long.|
|7|Remove Puritan historical/teacher aside. Past tense and simple language: writing to prevent thoughts afflicting his mind; something to be thankful for (p.50).|
|8|Past tense; retain loose sandy rock and alternative way out (pp.50-51); no additional model facts beyond the TG answer.|
|9|Remove Age of Reason teacher aside; simplify the logical thinking, labor and effort lesson (pp.51-52).|
|10|Past tense; retain astonishment and Crusoe’s belief that God made grain grow without seed (pp.54-55). This is his belief, not a narrator claim.|
|11|Remove critics’ egocentricity/post-insight discussion. Retain feed-bag cause, lessened wonder/thankfulness, and his later reflective qualification that surviving seeds and timing were Providence (p.55).|
|12|TG “Answers will vary” becomes a sample about writing and managing thoughts, with evidence in qa-evidence.json p.50. Accept other choices supported by facts.|

## Vocabulary / fill
- Required TG words: subtle, providence, rational, reckoning. Cards use TG Exercise 1 definitions verbatim; “providence” retains the TG’s grammatical typo “considered to the working out” rather than silently rewriting a quotation.
- Ex3 item3: use BOOK “come at them”, not TG “come near them” (p.46).
- Ex3 items4/5: both use the book’s WHOLE sentence spanning pp.46-48; p.47 goat and p.48 post picture captions interrupt it. TG wording is shortened/different. Separate blanks remove Providence and rational respectively. Both words occur once as answers in the bank; book framing makes the target exact. Capitalized Providence is the book key; TG prints providence lower-case.
- Ex3 item6: use complete book sentence with “After I had been on the island about twelve days” (p.49).
- Today-bank Ex2 items5/13/4/9 copied word for word, TG pp.74-75; keys subtle/providence/rational/reckoning. Ex2 item13 includes 1620 from the TG, not an added lesson claim.
- Four extra book fill items: cellar, calendar, health, shelves, directly checked against the Reader. No answer exceeds eleven letters.
- Adze and oakum definitions are the Reader’s sidebar definitions verbatim; extraction interleaves main text. Other supplementary definitions are kid-written; exceptions list reasons.

## Sensitive language, chronology and pictures
- First panel’s book context (p.43) calls imagined visitors “savages”. Approved aside adapted: he only worries about such people; none have appeared. Do not claim an identity for people he has not met. This records Crusoe’s viewpoint, explains the disrespectful word, and adds no outside history.
- Goat deaths stated plainly once. Art only shows the living kid refusing food, never killing, injuries or carcasses. Later nursed goat shown healthy (p.53).
- Source order is retained, but captions explicitly explain that Crusoe describes LATER improvements and then gives earlier journal entries. The turf improvement “about a yearand-a-half” is the Reader’s wording (p.50); do not silently harmonize it with the April14 journal entry. Order game uses only the explicit barley chronology.
- No baskets, parrot or cooking pot; only the shallow clay lamp dish after p.54. No table/chair before p.52. Shelves and two cats/one dog only when the book introduces them here.
- Full Chapter7 CRUSOE constant in every scene showing him. Pictures of objects alone do not introduce a person. One recurring brown dog, same look wherever shown. Calendar art contains notches, never text; inscription facts remain in prose.

## Counts and verification
36 panels: a7, b7, c7, d7, e8. Quick path15. MC17; Fact/Fib8; checkpoint2 per section; book fill8 and today fill4; Q&A12, core4; deep4; order5; cause3; vocabulary flip cards12. All exceptions checked against the supplied extracts.

Content review first pass: F1 rejected (parent-approved aside); F3 rejected (Reader Ch4 p41 continuity). F2 fixed by removing shelves from TG model; F4-F6 page citations widened.

Picture rejection: 02 first candidate added a rocky cave/hill to the OLD marsh camp, conflating it with the new site. Redo removes cliff/cave/hill, keeps flat marsh and temporary tent. Pilot01 was inspected full-size and accepted.

Picture rejection: 07 first candidate put chain across the living-space floor between widely separated fences; book p44 fills a SIX-INCH gap between two close rows. Redo requests a tight side-view close-up of that narrow packed gap. Inspected/accepted03–06 and08: no text/frame, hollow04 visibly solid at back, proper no-tent-yet site.

Picture rejection: 10 initial candidate had knee-high blunt broken rail fencing instead of his new six-foot sharpened stake wall. Redo requests inside-facing composition with correct tall fence or fence out of view.09/11 inspected and accepted: proper supplies/tent and distant lightning, no explosion.

12–14 inspected/accepted: separated powder bags, shy distant goats, Crusoe safely above goats with lowered gun; no violence/text/frames.15 rejected: animal looked an adult horned goat rather than the young kid; fence too low. Redo requests tiny hornless knee-high kid and six-foot wall.

16/18/19 inspected and accepted: sadness, sea walk, actual salvaged hand tools.17 rejected for a walk-through gap in fence before his later cave exit; redo requires uninterrupted stake enclosure, no gate. Ch6 study-content-retry3 passed (first plus three retries; prior attempts only two documented nav timing failures).

20/21 inspected/accepted: square post and unequal seventh notch with no text.23 exactly one brown dog/two cats accepted.24 writes on a chest lid, no early table/chair; accepted.22 rejected because objects-only scene gained an unrequested person; redo asks only saved supplies, no text or furniture.

25/26 accepted after inspection: turf being piled against outside of stakes, rafters to rock with boughs; alternate rough cave opening beyond enclosure without adding a hinged door/gate.

28/30 accepted: simple salvaged-board table/chair; healthy nursed goat.27 rejected because hand tool looked like an axe instead of the Reader-defined transverse-blade adze; redo clarifies hoe-like blade.29 rejected: shelves gained three candles, contradicting his need for a lamp later. Redo removes candles.

31/32/33/35 inspected and accepted: goats face dog, turf camouflage, shallow clay fat lamp, barley/rice patch.34 rejected because model added a timber-framed hut doorway into the turf wall; redo removes all doorway/house cues. Ch5 study-content-retry3 PASSED (earlier three attempts only known nav flake).

Redo02 inspected full-size and accepted: flat wet marsh, temporary tent, no cliff/cave. Refreshed Codex content review after nine picfix entries: REVIEW OK.

Redo07/10/15 inspected and accepted: chain now packed vertically in the narrow inter-row gap; digging has no incorrect fence; kid tiny and hornless within tall continuous sharpened enclosure.

Redo17/22 inspected and accepted: continuous tall enclosure without gate; supply still-life now contains no person/text/furniture. Border scan of first31 accepted images: all ok.

Final Ch5 art/layout:36/36 accepted,9 rejected originals preserved; all36 accepted border scans ok. Inspected all nine1280 composite sheets (36 panels): bubbles clear of faces/action; default x3/y4/w44 retained. build-page and qa.js complete, QA PASSED at1280/740/660/390 light+dark. ALIGN PASSED, qa-check exit0/legacy skip, current REVIEW OK. No ready or commit by author subagent.

Proofreading followup: see proofread-fixes.md for every finding and bank audit. Exact TG question/Ex2/Ex3 strings preserved. Ch5 invented bank organization and practice questions revised; changes do not alter official keys.

### Chapter 6


Source: Kathy Sublette (2003), Study Questions Ch6 TG p.24, answers pp.44-45, List2 pp.71-77, key p.93. Reader pp.56-69 is the authority. All eight study questions are copied word for word from the question block. ANSWERS numbering agrees 1-8; the answer block rephrases Q3 but the original QUESTION block is retained.

## Q&A models
| Q | Adaptation and Reader basis |
|---|---|
|1|Past tense, simple words. Keep three shocks/eight minutes, sea-sickness simile and fear of hill burying tent/goods. TG says motion “is even stronger” under water; BOOK says “I believe”, so model retains his belief, not objective certainty (p.57).|
|2|Remove teacher-only remarks about rashness; keep cave danger and the planned tent inside a poles/ropes wall (pp.58-59). Model says planned, not built; he remained at his existing home.|
|3|Remove teacher discussion of journal fragments. Keep fever, chills, severe weakness, fear and prayer. Drop the TG’s “lose his appetite”, which is inferred rather than directly stated; add thirst and inability to stand (pp.63-64).|
|4|TG invites varied answers. Label SAMPLE; retain possible angel-like figure contrasted with dreadful face and spear, and call to repentance. Do not declare figure’s identity as fact (p.65). Evidence supplied in qa-evidence.json.|
|5|TG interpretation retained cautiously (“seemed”, “could”); he cannot describe the impression and later feels sad (pp.65-66). Avoid teacher claim that it was clearly not illness alone.|
|6|Remove teacher-only multiple-meaning discussion and later Friday/European events. Retain promise of deliverance in trouble; connect to his sickness, captivity and gratitude for recovery (pp.66-68).|
|7|TG invites varied answers. Label SAMPLE; keep its possible rebellion against parents, slavery, selling Xury, selfishness. Explicitly mark these as possible deeds he might mean, since this chapter does not itself list them. It says only “my past wickedness” (p.68). These earlier-book possibilities are the TG’s interpretation, not a claim that Crusoe explicitly repents of each act.|
|8|Remove teacher-only “conversion”/novel-duration remarks. Do not turn TG speculation “as punishment” into fact. Keep Bible reading/prayer, recovery gratitude, no expectation of rescue and greater wish for deliverance from sin than suffering (pp.68-69).|

## Fill and vocabulary
- TG List2 Ex3 item7: full BOOK sentence “All this time I sat on the ground very terrified and dejected” (p.58); key dejected. TG frames/truncates it; this comic uses the complete sentence.
- TG List2 Ex2 item11: soccer championship sentence copied word for word (TG p.74), dejected, key p.93.
- Seven extra book blanks: ladder, hurricane, foot, biscuit, turtle, dream, recovery. Book-word framing; exactly one appearance of each answer per bank. Extra distractors distinct. All buttons eleven letters or fewer.
- Dejected definition is TG Exercise1 verbatim. Other vocabulary definitions are kid-written and explicitly listed in align-exceptions.txt. The book does not define them.

## Pictures and sensitive material
- 35 panels: a7, b6, c8, d7, e7. Quick path16; MC17; fib8; checkpoints2 per section; book fill8 + today fill1; Q&A8, core4; deep4; order6; cause3; flip cards12.
- CRUSOE is the full Chapter7 constant in every prompt with him. No other actual person appears in this chapter’s pictures.
- The nightmare is represented by CRUSOE AWAKENING, not by a spear attack or another person on the island. Caption says dream and waking plainly. No bookQuotes game: the only apparent spoken words are within the dream, and the Bible verse is written text, not dialogue between actual people in the scene.
- Storm scenes show danger but no injury, drowned bodies or violence. Goat and turtle deaths stated briefly as book facts; illustrations show living turtle, eggs or plain cooked food, never wounds or bodies.
- No hut or replacement home is drawn: they remain ideas. Tent, cave, turf/stake enclosure continue from Ch5. No basket, parrot, new boat, herd of tame goats or cooking pot. Shallow clay fat lamp is the Ch5 object, not a cooking pot.
- Exactly one shifted wooden merchant-ship wreck. Two floating chests, several casks, never floating people. New barrel’s powder is wet and hard, not usable dry powder. Fishing picture is an empty-handed return; do not invent a hook/net/method, since the book says no hooks.
- Square bottle and rum mixing is reported as Crusoe’s action in the old story, not advice. No modern medical advice or cure claims. Recovery and prayer remain attributed to Crusoe; do not assert a supernatural cause.
- Reader pp.66-68 Bible passage is paraphrased in captions to avoid extracting across p.67 caption. No evidence exception needed for the chosen full sentences.

## Checks
ALIGN and qa-check commands recorded after final build. Review.txt is read in full; genuine content findings fixed before pictures. Existing unit qaEvidence is legacy, so qa-check exits 0 with its explicit SKIPPED line; qa-evidence.json is nevertheless supplied for each sample answer.

First Codex review: F1 rejected with exact prior-chapter Reader bases (Ch1 p5, Ch2 p20, Ch3 pp22/24) and the explicit TG A7 mandate. F2 fixed by preserving Crusoe’s uncertainty about sleeping the whole day/night. F3 fixed: hurricane scene has no rain yet. F4 low page range widened for dream introduction (pp64-65). Study content first attempt failed only the two known nav timing assertions; rerun required after final build.

Pilot01 inspected full-size and accepted: one Crusoe looking up at earth crumbling from cave roof, tent/turf enclosure visible, no injury or extra person/text/frame. Remaining34 started only after pilot inspection.

Picture review01–08:01–05/07/08 accepted after inspection: cave earth/dust, ladder escape, unbroken ground (no giant fissures), violent sea, fear, hurricane without rain then heavy rain.06 rejected for a wide walk-through opening in his supposedly continuous stake/turf wall; redo closes gap and keeps him seated outside. No gore/text/frames.

09/10/11 accepted after inspection: rain-sagging tent and cave refuge; thinking without an imagined new hut; orderly cave goods without candles or modern objects.12 rejected for low open rail fence; redo keeps old tall continuous stake/turf home and unbuilt plan.

13–18 accepted after inspection: rough circular grindstone, wheel/string foot drive with free hands, hand-tool sharpening, one biscuit ration and stored biscuits, wet caked powder barrel, one shifted broken ship reachable on foot at low tide. No modern machine, new boat, text, frame or injury.

20–23 accepted: disappointed return with no invented fishing method, salvaged iron, exactly two floating chests/several casks, one living turtle.19 rejected: generated hand tool was a pickaxe, expressly lacking in Ch5p50; redo substitutes a hatchet.24 rejected: objects-only eggs gained a man and looked like a nest; redo removes person and nest cues, shows already-gathered eggs (no carcass).

25–30 inspected/accepted: weak/feverish Crusoe alone on bedding, cooked food without pot, awakening alone with no dream figure/spear, square bottle within reach, exactly three turtle eggs in ashes and his gun nearby. No injury/gore or modern medical imagery.

31–34 accepted after inspection: calm empty sea and gun, closed blank-cover Bible from chest, shallow fat lamp not a candle, recovery on bedding with square bottle, kneeling prayer alone. No visible text or supernatural figure.

35 rejected on full-size inspection: the open Bible pages contain tiny print-like marks despite unreadable words. Redo requires completely blank pages angled nearly edge-on, honoring no text in art.31/35 originals cannot be mistaken for an arriving ship or additional person.

Redo06 inspected full-size and accepted: continuous high turf wall, ladder over it, Crusoe seated outside, roof visible above wall; no gate. Refreshed Codex review with all five picfix entries: REVIEW OK.

Redo12/19/24 inspected and accepted: old wall continuous/high with loose poles/rope outside and no new house; correct one-blade hatchet instead of pickaxe; close-up pile of already-gathered eggs on cloth without person/nest/carcass. Egg pile has occluded eggs; full count60 is taught in text, not a picture-count question.

Final art/layout:35/35 pictures accepted; five rejected originals preserved. All35 accepted border scans ok. All nine1280 composite sheets inspected: bubbles clear of faces/action, default x3/y4/w44 retained. build-page and qa.js complete: QA PASSED at1280/740/660/390 light+dark. ALIGN PASSED; qa-check exit0/legacy skip; current REVIEW OK. No ready or commit by author subagent.

Final illustrated-page study: initial + five retries (six total) each failed ONLY the two approved nav timing assertions; every other assertion passed. Logs study-final.log and study-final-retry1..5.log. Earlier content-page study-content-retry3.log shows STUDY CHECK PASSED. Root coordinator owns ready6 and its approved retry automation; no additional author loops run.

Proofreading followup: see proofread-fixes.md for every finding and bank audit. Exact TG question/Ex2/Ex3 strings preserved. Ch6 invented bank organization and practice questions revised; changes do not alter official keys.

### Chapter 7


Source: *Teacher's Guide to the Core Classics Edition of Robinson Crusoe* (Kathy Sublette, 2003). Study Questions TG p. 25, Answers TG pp. 46-47,
Vocabulary List 2 TG pp. 71-77, answer key TG p. 93. Rule: the book wins; the TG answer is kept unless it says more than the book, uses a
teacher-only aside, or needs grade-4 wording. The questions themselves are the TG's, word for word. Models labelled "from the Teacher's Guide" are
ADAPTED as listed here. Codex content review (2026-10-12) findings 8, 9, 18, 19 and 22 are folded in below.

## Q&A model answers (data.js `qa`)
| Q | Core | Change | Why |
|---|------|--------|-----|
| 1 | no | none | |
| 2 | yes | Removed "(Some critics see this setting as a kind of temptation ... God's plans.)"; "feels pleasure to know" -> "feels pleasure to think"; "He also finds an abundance of fruit" -> "On the way there he finds melons and grapes in the woods, and in the valley there are cocoa, orange, lemon and lime trees." Added the other side of the comparison: "His home is by the seaside, where something might happen to his advantage." Checklist now requires saying how the two places differ. | Teacher-only aside; "know" turned Crusoe's feeling into a fact ("To think that this was all my own", p. 72); the melons and grapes are in the woods on the way (p. 71), the fruit trees in the valley, "few bearing any fruit" (p. 72); the question asks for a comparison. The TG's "western side" is explained in a note under the question: the valley where "the country descended to the west" (p. 72). |
| 3 | no | "It spoils because it was so ripe and therefore easily bruised" -> "The grapes spoil because they are so ripe and therefore easily bruised." | The book says the GRAPES spoiled (p. 74). |
| 4 | yes | Reworded for grade 4 with the book's words ("something might happen to his advantage", "the ill fate that brought him there might bring other people too"). Removed the TG's "it would be less likely that Crusoe would notice a ship or other activity" -> "it would be unlikely that anything might happen for him there". Same note under the question as Q2. | Grade-4 level; the book never mentions spotting a ship here, only that "at the seaside something might happen to my advantage" and that in the hills it was "unlikely that anything might happen for me" (pp. 74-75). |
| 5 | no | "fortified 'bower' where he can spend the night securely" -> "bower with a strong fence where he can spend the night safely". Added at the start: "He keeps his main home by the sea, but"; "in the valley" added. Checklist requires the compromise: he KEEPS his main home by the sea and visits the bower. | Kid words; the book's "strong fence" (p. 75); "Therefore, I decided not to move" then the bower (p. 75). |
| 6 | yes | Rewritten in the past tense and in the book's words: "He noticed that the stakes ... had taken root and grown long branches. So he cut more stakes and made a hedge around his first home too. The young trees grew into a fine cover and later served for a defense." Removed "These provide not only security but a kind of camouflage as well, for from a distance they look like vegetation instead of a barrier surrounding a dwelling." | The book says only "were a fine cover, and later served for a defense also" (p. 77). Camouflage is the TG's inference, not the book's. Reader wins. |
| 7 | yes | Past tense throughout. TG's "he lacks the proper materials until he realizes that the twigs from the trees he uses as stakes might be strong enough" -> "the twigs he found were too brittle. Then he thought that twigs from the trees his stakes grew from might be as tough as willow." "He brings some back from the bower and they work" -> "He cut plenty of them at his country house, dried them, and made baskets. They were not handsome, but they served his purpose." | Book: "all the twigs I could get proved too brittle" (p. 77), "might be as tough as willow", "I went to my country house with a hatchet and cut down plenty of them and set them up to dry", "I did not finish them handsomely, but I made them serve my purpose" (p. 79). |
| 8 | no | TG says "Answers will vary." -> a SAMPLE answer written for this page (two example sentences, pp. 72 and 76), marked "A sample answer (written for this page; answers will vary)". | Gives her a model of what a good answer looks like without pretending there is one right answer. |

## Fill-ins (data.js `fill`)
- The book-sentence bank is a "find the book's word" exercise (Codex finding 4: "wholesome"/"remarkable" and "vale"/"bower" could make sense in each other's blanks); its wrong-answer message says "is not the word the book uses here".
- `fill-l2e3-8` (bower) = TG List 2 Exercise 3 item 8. The TG frames it ("Because the other side of the island was such a pleasant place, Crusoe ...") and quotes from "built a ___ there" to "at a time"; the page drops the TG framing and shows the book's whole sentence, starting "I built" and ending "always going in it over a ladder" (p. 75). Key "bower" (TG p. 93).
- `fill-l2e3-9` (sow) = TG List 2 Exercise 3 item 9. The TG quotes "thought it proper to ___ them after the rains"; THIS edition says
  "I thought it proper to sow after the rains." (p. 76). The page drops the TG framing ("Crusoe saved his seeds and") and its follow-up ("but his first crop failed to sprout until it rained a second time") and uses the book's sentence; key "sow" unchanged.
- `fill-l2e2-10`, `fill-l2e2-14` = TG List 2 Exercise 2 items 10 and 14, word for word (modern sentences, TG pp. 74 and 75; the page cites those TG pages); keys "bower", "sow" (TG p. 93).
- The other six blanks are the book's own sentences with one of the chapter's words removed; the book itself is the key (align.py checks the filled sentence is in the book).

## Vocabulary cards
- bower: a kid-level sentence ("A shady place to stay outdoors, often hidden by plants.") followed by the TG List 2 definition C word for word; sow ("to plant seeds") = TG definition H (key TG p. 93). Both cards say "Teacher's Guide, Vocabulary List 2".
- All other cards: kid-level dictionary meanings written for this page (the book uses the words without defining them); listed as `vocab|` exceptions in align-exceptions.txt.

## Sensitive content
- p. 76: "I became so pestered with cats that I was forced to kill them and drive them from my house". Caption states it plainly once ("The book says he even had to kill some of them"); the picture shows him shooing cats away, no cat harmed.
- p. 71: "eating grapes killed several of our men when they were slaves in Barbary". Kept in the caption and quiz in the book's terms; no picture of it.

### Chapter 8


Source: *Teacher's Guide to the Core Classics Edition of Robinson Crusoe* (Kathy Sublette, 2003). Study Questions TG p. 26, Answers TG pp. 48-50,
Vocabulary List 2 TG pp. 71-77, List 3 TG pp. 78-84, answer keys TG pp. 93-94. Rule: the book wins; the TG answer is kept unless it says more than the book,
uses a teacher-only aside, or needs grade-4 wording. The questions are the TG's, word for word. Models labelled "from the Teacher's Guide" are ADAPTED as listed
here. Model answers use the past tense for what happened (the TG writes in the present); quotations keep the book's own tenses.

## Q&A questions (wording)
- Q2 uses the Study Questions page wording ("...his attitude changed..."); the Answers page says "has changed". Same question.
- Q4 uses the Study Questions page wording, word for word, including its question mark: "Show how Crusoe finds ways to save his first crop of barley from
  being eaten before he harvests it?" (the Answers page says "comes up with ways"). Changed from the Answers-page wording after the Codex review (finding 26).
- Q7 says "longboat"; the book calls it "our ship's boat" (p. 90). In this book the "long boat" is the boat Crusoe sailed with Xury (p. 90). A note under
  the question says so; the model answer says "ship's boat".
- Q4 says "first crop"; the book says he lost his first crop by sowing in the dry season and this was the second (p. 84). A note under the question says so.

## Q&A model answers (data.js `qa`)
| Q | Core | Change | Why |
|---|------|--------|-----|
| 1 | no | "It is the land between the Spanish Coast and Brazil, where cannibals live who eat any men that fall into their hands." -> "Crusoe thinks the land he saw might be the "savage coast," between Spanish country and Brazil. He has heard that the people there are cannibals: he says they kill and eat the people who fall into their hands. (This is what Crusoe believes.)" | The TG states Crusoe's belief as a fact. The book: "Or perhaps it was inhabited by savages ... then it was the savage coast, between Spanish country and Brazil, and the men there were the worst of all savages: cannibals who murder and eat all the humans who fall into their hands" (p. 81) and "Caribbean savages, who I had heard were cannibals" (p. 90). Plain statement, no detail; the aside after panel 4 frames it. |
| 2 | no | Past tense. "He believes that nothing matters as long as God has not forgotten him" -> "Now he said that if God did not forget him, it did not matter if all the world should forget him." Added "Before, he felt like a prisoner and would cry like a child." | The book's own words (p. 83): "if God does not forget me, what does it matter that all the world should forget me?"; "how I was a prisoner ... I would wring my hands and cry like a child". The question asks how his attitude CHANGED, so the "before" side is added. |
| 3 | no | "He sees the irony in being thankful" -> "He saw it was strange to be thankful"; "despite being content he still wants to be rescued" -> "he was happier, but he still wanted to be rescued." | Grade-4 words; "content" is not the book's word here; the book: "it was possible for me to be more happy alone" and "a condition that I wished so heartily to be delivered from" (pp. 83-84). |
| 4 | yes | Past tense. "keeps his dog tied up there at night to protect the plot" -> "tied his dog to a stake by the gate at night, where it barked all night"; "This works." -> "This worked: the birds would not come at the grain." | Book p. 85: "tying him to a stake by the gate, where he barked all night long"; p. 86: "the birds would not come at the grain so long as my scarecrows hung there". |
| 5 | no | "He wants to be able to heat liquids over the fire." -> "He wanted an earthen pot that would hold liquid and bear the fire. With one, he could boil meat and make broth." | The book's words: "an earthen pot that would hold liquid and bear the fire" (p. 88); "Now I could boil meat and make broth" (p. 90). |
| 6 | yes | "a broken piece of one of his early attempts at making a pot burned as hard as stone in the fire" -> "a broken piece of one of his pots in the embers, burnt as hard as stone". Removed "a kind of kiln of flame" -> "He piled three large pots together, put firewood all around them, and fed the fire until the pots glowed red-hot." "He stays up all night" -> "He watched them all night". TG misquote "No joy could ever equal mine" -> the book's "No joy was ever equal to mine". | "Kiln" is the TG's word, not the book's; the book: "I placed three large pots in a pile and placed firewood all around it ... glow red-hot" (p. 88), "I watched them all night" (p. 90), "No joy was ever equal to mine when I found my earthen pot would bear the fire" (p. 90). |
| 7 | no | "longboat" -> "ship's boat"; "had blown up on the shore upside down" -> "had been blown up on the shore with its bottom side up"; "isn't strong enough" -> "could not turn it over"; added "and digging away the sand. After four weeks he gave up." | Book pp. 90-91: "our ship's boat, which was blown up on the shore with its bottom side up ... I could not turn her over any better than I could move the island. However, I tried with levers and digging away sand ... After four weeks I was forced to give up on the boat." Note under the question (see above). |
| 8 | yes | Added the actual mistake first: "He did not think about how he would move the canoe to the water before he built it." "100 yards away from water" -> "about 100 yards from the creek with a hill in the way". "even if this job takes years" -> "and found that would take ten or twelve years." | Book p. 91: "But I did not consider the difficulty, once it was made, of moving it to the water"; p. 92: "about 100 yards from the creek, with a hill in the way", "it would take ten or twelve years to do. Now I saw the folly...". |
| 9 | no | "things only have worth if people can use them so there is no point in acquiring more things than one really needs" -> "things are only good as far as we can use them"; removed "He has a major insight about human nature:"; added the moldy money and what he would have traded it for. Quote kept. | Book p. 92: "all the things of this world are only good so far as we can use them"; "it grew moldy in the damp of the cave. I would have given it all for a dozen tobacco pipes or a handmill ... or a bottle of ink" (pp. 92-93). "Insight about human nature" is teacher framing. |
| 10 | no | "They are made to protect him from the sun and to keep rain from getting inside them. They keep him both cool and dry." -> "The sun blistered his skin, so he needed clothes; with a shirt and a hat he was twice as cool. His skin cap, coat and britches had the fur on the outside to shed the rain, and they kept him very dry. His umbrella helped against the heat." | Book p. 93: "the heat of the sun, which blistered my skin ... If I went out in a shirt and wearing a hat I was twice as cool"; pp. 93-95: "with the fur on the outside to shed rain ... they kept me very dry"; p. 95: umbrellas "are useful against the heat". The book never says the skins keep him cool, so "cool" is tied to the shirt and hat. |
| 11 | no | "He has realized that the boat is not big enough to attempt to sail to the land he can see in the distance" -> "His canoe was too small to sail to the land he had seen 40 miles away, so he gave up that plan." Past tense. | Book pp. 95-96: "the smallness of my canoe put an end to my design of venturing to the land I had seen 40 miles away ... My next plan was to make a tour around the island." (See "Unsure" below: the book's canoe was earlier big enough for 26 men.) |
| 12 | yes | "a point of rocks" -> "a ledge of rocks"; added "a current like a millrace" and "his paddles did nothing"; "He keeps his boat turned sideways to the current" -> "He worked hard to keep his boat toward the side of the current"; "when a breeze lifts he hoists his sail ... catching a favorable current" -> "About noon a breeze came, so he spread his sail, found another current going toward the island, and got back to land." | The book's words, pp. 96-98: "a great ledge of rocks", "a current like a millrace", "all I could do with my paddles achieved nothing", "to keep my boat toward the side of the current", "about noon I felt a little breeze", "I found another current". |
| 13 | no | Past tense; removed "He universalizes this insight when he says" -> "He said". | Teacher wording. Quotes unchanged (p. 97). |
| 14 | no | "It can say Crusoe's name and various laments about how he came to the island." -> the words the book prints: "Poll"; "Robin, Robin, Robin, Robinson Crusoe. Poor Robin Crusoe. Where are you, Robin Crusoe?"; "How did I come here?" and "Where have I been?" | Book pp. 86-88, 99-100. "Laments about how he came to the island" is the TG's summary; the book gives the words. |
| 15 | no | Removed "in the early days when he was still complaining about his situation and had not yet had the insight that allows him to be content" -> "So when Crusoe taught Poll these words, he must have been feeling sad and miserable ("Poor Robin Crusoe")." Checklist now requires the inference about Crusoe's mood ("So Crusoe was sad and complaining when he taught Poll"), not only Poll's language. | The book says only "When it rained ... I taught my parrot to speak" (p. 86) and "It was in such bemoaning language that I used to talk to him" (p. 99). It never says WHEN he taught these particular words, so "the early days" is the TG's guess. (Page order is not time order, so it is not evidence either way.) |

## Fill-ins (data.js `fill`)
- The book-sentence bank is a "find the book's word" exercise (several words could make sense in another blank, e.g. "idle" / "covet"); the wrong-answer message says "is not the word the book uses here". Extra word: "reckoning" (TG List 2, not in this chapter).
- All nine TG Exercise 3 items for Chapter 8 are used: List 2 #10-15 and List 3 #1-3 (TG pp. 76-77, 83). The TG framing sentences are dropped and the BOOK's whole sentence is shown. Wording differences in this edition:
  - `fill-l2e3-10` (infinite): TG "Here was also an ___ number of fowl, many of them good meat." -> book p. 81 "Here was also an ___ number of fowl, some of which I had never seen before, and many of them were good meat."
  - `fill-l2e3-11` (anguish): TG starts "as I walked about hunting"; the book's sentence starts "Before, as I walked about hunting" (p. 83).
  - `fill-l2e3-12` (idle): TG "was very seldom ___," -> book "I was very seldom ___." (p. 84).
  - `fill-l2e3-13` (remedy): TG "saw no ___ but..." -> book "I saw no ___ but to make a hedge around it." (p. 85).
  - `fill-l2e3-14` (covet), `fill-l2e3-15` (ingratitude), `fill-l3e3-2` (venture), `fill-l3e3-3` (bemoaning): as in the book (pp. 92, 93, 97, 99); `fill-l3e3-3` shows the whole sentence ("It was in such ___ language that I used to talk to him, and he had learned it perfectly.").
  - `fill-l3e3-1` (enterprise): TG "not knowing how far it would take me out to sea." -> book "not knowing how far it might take me out to sea and doubting that I should ever get back again." (pp. 96-97).
  - Keys unchanged (TG p. 93: infinite, anguish, idle, remedy, covet, ingratitude; TG p. 94: enterprise, venture, bemoaning).
- `fill-b-folly`: the book's own sentence (p. 92) with "folly" removed; the book is the key.
- "Use the words today" = TG Exercise 2 items for the same nine words, word for word: List 2 #2, 3, 6, 7 (TG p. 74), #12, 15 (TG p. 75); List 3 #4, 7 (TG p. 81), #11 (TG p. 82). Extras: "folly", "reckoning".
- **Key correction:** List 3 Exercise 2 item 11 ("Because Mrs. O'Malley was known to ___ her fate") has the key "bemoaning" (TG p. 94), but "known to ___" needs the base verb. The page uses "bemoan" (keys.json `fill-l3e2-11: bemoan`).

## Vocabulary cards
- TG List 2/3 words on cards with `src` "Teacher's Guide, Vocabulary List N": anguish ("extreme pain or suffering"), remedy ("solution to a problem, cure") and enterprise ("a project or plan") are the TG definitions word for word. infinite, idle, covet, ingratitude, venture, bemoan: a kid-level first sentence, then "The Teacher's Guide says:" and the TG definition word for word. For idle the kid sentence follows the book's sense ("very seldom idle" = always busy); the TG says "lazy".
- Book glossary sidebars, word for word: millrace (p. 97, "The fast-moving stream of water that turns a mill wheel."; the first version dropped "The", fixed after the Codex review) and botch up (p. 88, "Make clumsily.").
- bushels: "A bushel is a unit for measuring dry things, such as grain." (was "a big basketful", which suggested any basket; Codex finding 17).
- folly and the panel-only words (kid, hutch, sawyers, hares, scarecrows, bushels, perplexed, earthen, embers, levers, canoe, canal, britches, stern, leagues, cove, inlet): kid-level meanings written for this page; `vocab|` exceptions in align-exceptions.txt.

## Asides
- `savages`, after panel 4 (p. 81, the first time the chapter says "savages": "Or perhaps it was inhabited by savages."): title "What Crusoe thinks, and what we know", the approved text word for word (no chapter facts inserted; the approved text already fits).

## Sensitive content
- p. 81: "the men there were the worst of all savages: cannibals who murder and eat all the humans who fall into their hands." Not used in any `book` field, quiz or fill item. Panel 4 quotes the shortest sentence instead ("Or perhaps it was inhabited by savages.") and the caption states it once, plainly: "Crusoe has heard that the people there are cannibals: people who eat other people." The picture shows only the faint distant land; no people. Q&A 1 (the TG's own question) states Crusoe's belief once and labels it as his belief.
- p. 90: "how I might fall into the hands of Caribbean savages, who I had heard were cannibals. Even if they were not man-eaters, they might still kill me, as had happened to many Europeans." Not quoted; panel 41's caption says only "He does not think yet about the dangers there. Those fears come to him later." ("All these fears came to me later, but not at first.")
- p. 86: "I fired again and killed three of them. I hanged them as we do thieves in England, to scare others." Caption states it once ("he shoots three of the birds and hangs them up as scarecrows"); the picture shows the safe field with birds keeping away, no dead birds in view.
- p. 85: "I shot some of the creatures in daytime" (in panel 24's book quote; not in the caption or picture). p. 84 "butchering" is not shown.

## Unsure / for the human sign-off
- The book contradicts itself about the canoe: p. 91 "a very handsome canoe that would have carried 26 men" and p. 92 "about 100 yards from the creek", then p. 95 a canal "almost a half a mile away" and "the smallness of my canoe put an end to my design". (In Defoe's full novel Crusoe abandons the big canoe and later builds a second, smaller one; this abridgment drops that.) The page follows each passage as printed: panel 59 says "the book says his canoe is too small". A child may ask how a 26-man canoe became small; the honest answer is that the shortened book left a step out.
- p. 96: he packs "two dozen loaves of barley bread", but the chapter never shows him learning to grind or bake (p. 86 he does not yet know how). Also skipped by the abridgment; the page states it as the book does.

## Codex content review (2026-10-12): changes made
- Q1 model now past tense and ends "(This is what Crusoe believed.)"; a note under the question says it is Crusoe's belief about people he never met and points to the aside after panel 4; the checklist asks for the belief and that he "had heard" it (p. 90), not the geography.
- Q2 checklist: before (prisoner, crying, p. 83) and after (happier; if God remembered him, being forgotten by the world mattered less, p. 83). The old point "the world does not matter" said more than the book.
- Q3, Q5, Q13: short notes under the questions explain "primary goal", "bear the fire" and "this experience" (the canoe trip). Q11: a note says the book earlier described a much bigger canoe closer to the creek (pp. 91-92) and this shortened book does not explain the change (panel 59's caption says the same).
- Q8 checklist: only the mistake (did not consider moving it, p. 91; too heavy, hill in the way, p. 92); the canal's ten or twelve years stays in the model as extra.
- Q12 checklist: out to sea round the rocks (p. 96), the current (p. 97), "no wind ... my paddles achieved nothing" (p. 97); the rescue stays in the model as extra.
- Fill "today" bank: both "enterprise" and "venture" (as a noun) could fit "working on the ___ to put a man on the moon". The bank note now names the parts of speech from the TG list (enterprise, noun; venture, verb), so only "enterprise" fits that blank; "venture" fits Frank's sentence ("decided to ___ into the deep end").
- Quick path: panel 23 (the hedge) replaces 22; panel 59 (the canoe is too small, the next plan is a tour) added: 16 core panels. Checkpoints now ask only about core panels: a mc-1, mc-2; b mc-6, mc-9; c mc-10, tf-5; d mc-15, mc-16; e mc-27 (new: why he gave up going to the land 40 miles away, pp. 95-96), tf-8; f mc-24, mc-26, tf-10. The other questions stay in the full quiz.
- Quiz options rewritten so wrong answers are plausible and of similar length (mc-1, 2, 3, 4, 5, 7, 8, 10, 11, 12, 15, 16, 17, 19, 20, 21, 22, 23, 25, 26); mc-13 now asks about "the grain from his harvest"; mc-14 now asks what his smaller pots still could not do.
- Think deep "what if": the checklist is now a reasoning checklist (what might have happened / a book fact / how it affects his food or planting) instead of a required "no barley bread" outcome. Premise texts no longer repeat the page (the page shows `pg`).
- Order step o4: "During five quiet years, he digs the canal" with both sentences as evidence (p. 95).
- Captions: panel 7 explains that "infinite" is Crusoe's word for "so many they seem to have no end"; panel 28 "He shoots and kills three birds, then hangs them up as scarecrows to scare the others away" (the comparison with thieves in England stays only in the book quote); panel 49 "He thinks of himself as king"; panel 50 "a dozen tobacco pipes"; panel 51 keeps the book's scope ("all our discontent about what we want"); panel 59 adds the canoe note; panel 71 "heads west, about three miles along the coast" (pp. 98-99); panel 72 quotes "Robin, Robin, Robin, Robinson Crusoe." exactly. mc-3's explanation cites pp. 81-82.
- Pictures (scene prompts changed): 02 and 04 no hilltop; 06 and 10 "no injuries shown" instead of "unhurt"; 13 a small cage (no twigs); 37 he points at the piece among the ashes and does not touch it; 44 no height comparison (alt fixed too); 48 and 58 no spade (the reader says he lacked "a pick-axe, a shovel" and never makes a spade); 53 skins stretched out flat (no frames); 56 "two or three spoiled, unfinished umbrellas" (no broken frames); 61 two rolled-up coats (not fur; alt fixed); 65 mast and sail down in the bottom of the canoe (he sets them up on p. 98).

### Chapter 9


Source: *Teacher's Guide to the Core Classics Edition of Robinson Crusoe* (Kathy Sublette, 2003). Study Questions TG p. 27, Answers TG pp. 51-52,
Vocabulary List 3 TG pp. 78-84 (key TG p. 94), List 2 Exercise 2 item 15 (TG p. 75, key TG p. 93). Rule: the book wins; the TG answer is kept unless it says
more than the book, uses a teacher-only aside, or needs grade-4 wording. The questions are the TG's, word for word. Models use the past tense for what happened; quotations keep the book's tenses.

## Q&A questions (wording and numbering)
- All eight questions use the Study Questions page wording (TG p. 27). Q4 there says "from the goats" (the Answers page says "from these goats"); Q7 there ends
  "accomplishments? Quote him." (the Answers page has a full stop after "accomplishments").
- **Misnumbering:** the Answers page (TG p. 52) prints Study Question 8 ("Compare and contrast Crusoe's two "plantations."...") as "9", and prints no answer 8.
  The page uses `tgq: 8` (its number on the questions page) and shows a note under the question saying the TG numbers it 9. (Side effect: align.py's
  "TEACHER GUIDE ORIGINAL" line for qa-8 in review.txt matches the wrong "8." line, from the vocabulary list; ignore it. The TG's own answer is "Answers will vary.")
- Q7 is word for word. (A soft hyphen once added inside "accomplishments" for 200% zoom was removed; the template now lets long words in a question heading wrap.)

## Q&A model answers (data.js `qa`)
| Q | Core | Change | Why |
|---|------|--------|-----|
| 1 | no | "It gives him a lot of comfort to be able to smoke it. It is also proof that he is becoming pretty good at pottery." -> "It was an ugly, clumsy thing, but it gave him great comfort: he says he was "exceedingly comforted with it." It also showed how good he had become at pottery." | The book never says he smokes it; it says "It was an ugly, clumsy thing, yet I was exceedingly comforted with it" and "I arrived at unexpected perfection in my pottery" (p. 101). |
| 2 | no | "He realizes that he is running out of ammunition ... chasing after them wouldn't be practical without a gun. He'll need them in a pen, where he can easily catch them." -> "His supply of powder was running low. When it ran out, how would he kill a goat? If he could trap goats and keep them tame inside a hedge, he would always have meat, even without powder." | The book's words: "My supply of powder had been considerably reduced ... How would I kill a goat?" (p. 102); "to keep them from running wild ... I must enclose some piece of ground" (p. 104). "Chasing after them wouldn't be practical" is the TG's inference. |
| 3 | yes | "He digs a pit and covers it with branches and twigs. After several failures, he finally catches four goats who have fallen into the pit." -> "His snares did not work, so he dug several large pits where the goats fed and covered them with twigs. Many times the bait was eaten and the traps were empty. At last, one morning, he found a large old he-goat and three kids in one of the pits. He let the old one go and took the three kids home." | Book p. 102: snares "broken and my bait eaten"; "dug several large pits ... covered them with twigs" (no branches); "a large old he-goat and three kids"; "I let him out"; "got them all home" (the three kids). |
| 4 | no | "He milks them, and from that he makes butter and cheese." -> "He got milk, sometimes a gallon or two in a day, and after many attempts he made butter and cheese." | Book p. 104: "a gallon or two of milk in a day", "After many attempts, at last I made butter and cheese". |
| 5 | yes | "He realizes he is in complete control of the island and all its living things." -> "He was in charge of the whole island and all the living things on it." Added the book's reasons ("the lives of all his subjects at his command ... no rebels") and who his "subjects" were (Poll, his old dog, two cats). Removed the teacher aside "(You might ask students to look at the passage where Crusoe describes his dinner arrangements and discuss whether he sounds conceited or is making fun of himself.)" | Teacher-only aside; its idea became the Think deep `judge` question ("Is he serious, or is he making fun of himself?"), either side accepted. Book p. 105. |
| 6 | yes | "Even though he has figured out that he could watch the tides to ensure his success, the memory of the terror he felt out at sea causes him to decide to build a canoe for this side of the island instead." -> "He figured out that the tide was the cause of the current, so by studying the tide he could bring his boat around. But when he thought about actually doing it, he had such a terror at remembering the danger he had been in that he decided to make another canoe for this side of the island instead." | The book's words (pp. 105-106): "the changing of the tide was the cause", "By studying the tide I could easily bring my boat around the island again", "I had such a terror at remembering the danger I had been in that I decided instead to make another canoe". |
| 7 | no | Removed "because it affirms the Puritan idea that hard work is one road to salvation, especially if God gives it success" and "as if to show that his greater skills are evidence of his accomplishments". The model now quotes "I believed I made a very good carpenter, especially considering how few tools I had", "I arrived at unexpected perfection in my pottery" (p. 101), "the prince and lord of the whole island" (p. 105) and "This shows I was not idle" (p. 106). | Teacher-only asides (Puritan theology); the question asks her to quote him, so the model gives quotes. |
| 8 | yes | TG: "Answers will vary." -> a SAMPLE answer (`src='sample'`): alike (both places he could live, both with a strong wall of trees or hedge) and different (the fort: cave enlarged to several rooms, two pieces of cropland, hidden by trees; the bower: tent made from a sail inside its hedge, goat pastures nearby). Checklist requires both "alike" and both sides of "different". | Book p. 106. A comparison question needs both sides. |

## Fill-ins (data.js `fill`)
- The book-sentence bank is a "find the book's word" exercise. Possible double fits to know about: "terror" could make sense in "I had a strange ___ in my mind" (the book's word is "uneasiness"); "discouraging"/"idle" are both adjectives. Extra word: "plantations".
- `fill-l3e3-4` (terror) = TG List 3 Exercise 3 item 4, the only Chapter 9 item. The TG quotes "had such a ___ of remembering the danger"; THIS edition says "I had such a terror at remembering the danger I had been in" (p. 106). The page drops the TG framing ("Crusoe decided not to bring his canoe back to his side of the island because he ... that his fear stopped him") and shows the book's whole sentence. Key "terror" unchanged (TG p. 94).
- `fill-b-idle`: the book's own sentence "This shows I was not ___." (p. 106). "idle" is a TG List 2 word assigned to Chapter 8 (Exercise 3 item 12); the book uses it again here.
- The other eight blanks are the book's own sentences with a chapter word removed; the book is the key.
- "Use the words today" (TG Exercise 2, word for word): `fill-l3e2-15` (terror, TG p. 82) and `fill-l2e2-15` (idle, TG p. 75; the same item is also on the Chapter 8 page). Only one TG word belongs to Chapter 9, so "idle" was added to give the bank two sentences, like Chapter 7. Extras: "liberty", "snares".

## Vocabulary cards
- terror: TG List 3 definition F word for word (the answer key, TG p. 94, matches 14 with F) ("extreme fear"), `src` "Teacher's Guide, Vocabulary List 3". It is the only Chapter 9 TG word (keys.json `vocab`).
- idle: kid-level sentence + "The Teacher's Guide says: lazy." (TG List 2 definition I), as on the Chapter 8 page.
- stoic: the book's own glossary sidebar (p. 104), word for word: "Someone who does not show passion and tries to appear untouched by pleasure or pain is a stoic. The term comes from a philosophy about virtue and wisdom begun by Zeno, a Greek, that later became popular with the Romans." (`vocab|stoic` exception: the sidebar is interleaved with the story text in sr.txt.)
- All other cards and panel words: kid-level meanings written for this page; `vocab|` exceptions in align-exceptions.txt.

## Asides
- None. Chapter 9 does not mention the visitors ("savages"), so the approved aside is not used.

## Sensitive content
- p. 102: the tame she-goat "died of old age" (caption states it; the picture shows Crusoe stroking her while she lies peacefully, alive). p. 104: "besides several I killed for food" (caption states it once; not pictured).

## Codex content review (2026-10-12): changes made
- Q2 model: "he could get meat without shooting wild goats" (was "would always have meat"); checklist requires the powder -> "How would I kill a goat?" link (p. 102).
- Q3 checklist: the pits where the goats fed, the twig covers, the he-goat and three kids (p. 102); the broken snares are now background in the model only.
- Q5 model: "He thought of himself as the king of the island. He said he had the lives of all his subjects at his command..." (his claim, attributed); checklist "He said all his subjects were at his command" (p. 105). The old "He was in charge of the whole island and all the living things on it" stated his self-description as fact.
- Q6 checklist: centred on the asked reason, "a terror at remembering the danger" and the new canoe (p. 106); the tide stays in the model.
- Q7 model: one explained quotation ("I arrived at unexpected perfection in my pottery" (p. 101); calling it "perfection" shows how pleased he was) plus "This shows I was not idle" (p. 106), each with its page, as its own checklist asks.
- Q8 checklist: any one similarity from the book, plus something only the fort had and something only the bower had.
- Q1, Q5, Q7: reporting verbs now past tense ("he said").
- Think deep "why": the checklist no longer requires milk, butter and cheese (he says milk was something "which in the beginning I did not think of", p. 104); it asks for the powder, "How would I kill a goat?", and meat without shooting wild goats. "What if": a reasoning checklist (a possible outcome / a book detail / the connection), with the old predictions as examples only. Premise texts no longer repeat the page.
- Quiz: options rewritten so wrong answers are plausible and of similar length (mc-1, 3, 4, 5, 6, 7, 9, 10, 12, 14, 16, 17, 19, 21, 22); mc-1 now "What did Crusoe make that gave him more joy than anything else?"; mc-15 (only Poll could talk) replaced by "What did the two cats at Crusoe's table expect?" (tidbits, p. 105); mc-18 now asks what he watched "to see if it was the cause" (the evidence sentence says only that). mc-10 and mc-12 use 20, 40 and 50 as deliberate wrong numbers (`num|` exceptions).
- Quick path: panels 25 (dog and cats at the table) and 29 (watching the tide) added: 15 core panels. Checkpoints now ask only about core panels: a mc-1, mc-2; b mc-3, mc-6, tf-3; c mc-9, tf-4, tf-6; d mc-14, mc-15; e mc-18, mc-19; f mc-20, tf-8.
- Order step o1 shortened to "He digs pits and covers them with twigs." (its evidence does not mention the snares).
- Captions: panel 10 "three kids (young goats)"; panel 12 is now Crusoe's untested belief: "Looking back, Crusoe thinks he could have tamed the old goat by leaving him four days without food, then bringing him water. He says hunger will tame a lion. He did not try it."; panel 27 says he followed the shore for five or six days "to the place where he first set out in his boat", and its book quote now includes the skipped sentence ("This feeling increased every day..."); panel 28 "From there he goes over land to the same hill"; panel 32 bubble "These trees hide my home!" (the book says no one could have SEEN it, p. 106); panel 33 "his bower (his shady country shelter)".
- Vocabulary: the stoic card starts with a kid-level sentence ("A person who stays calm and does not show strong feelings.") and then "The book says:" and the p. 104 glossary word for word.
- Fill-ins (documented, not changed): the bank asks for the book's word, and every key is the book's word. Sensible alternatives by grammar alone: "terror" in "I had a strange ___ in my mind" (book: uneasiness, p. 105); "discouraging" or "tethered" in "This shows I was not ___" (book: idle, p. 106). The bank note ("each blank needs the word the book uses") and each blank's page settle them.
- Pictures (scene prompts changed): 05 a worried look into the powder keg, no "nearly empty" (the book says only "considerably reduced"); 08 no spade (the reader says he lacked "a pick-axe, a shovel" and never makes one); 10 "no injuries shown" instead of "unhurt"; 14 the three kids are tethered; 19 exactly five fields; 24 no plate; 27 no gun and no Poll (not stated for this walk); 29 no claim about the current's pattern, just watching until evening. Alt texts for 02, 05, 27 and 29 corrected to match.

## Final whole-unit review (2026-10-13)
- `fill-l2e2-15` (idle) is the same TG sentence as on the Chapter 8 page; the bank note now tells her it is review ("you met it in Chapter 8").

### Chapter 10


Source: *Teacher's Guide to the Core Classics Edition of Robinson Crusoe* (Kathy Sublette, 2003). Study Questions TG p. 28, Answers TG pp. 53-55,
Vocabulary List 3 TG pp. 78-84, answer key TG p. 94. Rule: the book wins; the TG answer is kept unless it says more than the book, uses a
teacher-only aside, or needs grade-4 wording. The questions themselves are the TG's, word for word (study-question wording, TG p. 28). Models
labelled "from the Teacher's Guide" are ADAPTED as listed here. The answers numbering (1-12) matches the study questions; no misnumbering in this chapter.

## Q&A model answers (data.js `qa`)
| Q | Core | Change | Why |
|---|------|--------|-----|
| 1 | yes | "makes it hard to imagine he's seeing accurately. It makes no sense that all the other prints would have disappeared completely" -> "Crusoe went up the shore and down the shore but saw no other footprint but that one. It makes no sense that a man would leave just one print, so later he wondered if it was all a delusion, or the print of his own foot." | The book's words (p. 107: "saw no other footprint but that one"; p. 110: "perhaps all this was a delusion. The footprint might have come from my own foot"). |
| 2 | no | Kept the simile quote. "reducing himself to a small, defenseless animal" -> "A rabbit is a small animal that runs and hides, so he feels small and full of fear, with no way to defend himself." "not thinking as rationally as usual; after all, he is clever and armed with intimidating weapons" -> "He is not thinking as clearly as usual, even though he is clever and has guns." Added "He did not even sleep that night." | Grade-4 wording; "I did not sleep that night" (p. 109) is the book's evidence of his state. |
| 3 | no | **Page fix: the TG says the quotation is "on page 116"; in this book it is on page 109.** The model now says "page 109", and a note under the question says so. "After all these years of wishing for someone to come to his island, he is reduced to fear" -> "For years, alone and cut off from people, he would have thought that seeing another man was like being raised from death to life. Now he trembled with fear at just one footprint." | The book never says he wished for someone to come; it says "While I was alone, cut off from mankind, I would have thought I was raised from death to life to see another man. But now I trembled with fear at the silent shadow of a man" (pp. 109-110). The quotation "How strange is the life of man! ..." is on p. 109. |
| 4 | yes | Past tense; "to act as cannon" -> "like a cannon" (book's words); "so that in five years there will be such a barrier no one would imagine someone lived behind it" -> "so that in five years he had woods so thick that no man could have imagined anything was behind them". | Book p. 112: "I fitted muskets at the holes, like a cannon"; "So in five years' time I had woods ... No man could have imagined anything was behind it." |
| 5 | no | Removed "(You might ask students if there are any ways in which Crusoe's society could be considered an example of 'brutal inhumanity.')". "thanking God that he was born in a society that has no such practices" -> "he thanked God that he had been born in a different part of the world". Added "He turned his face away, his stomach grew sick". | Teacher-only aside removed. The book says "I thanked God that I had been born in a part of the world where I was different from such dreadful creatures" (p. 115); "a different part of the world" keeps the fact without repeating Crusoe's judgment as ours. |
| 6 | yes | "He grows tired of stalking them" -> "He grew tired of climbing the hill every morning to watch for them." "mainly he rationalizes that he has no right to be their judge and executioner" -> "mainly he thought: what right did he have to be the judge and executioner of these men?" Removed "(It's also smart not to try to take on so many at once!)". Added "so he decided it would be unjust to attack them. His business was to hide from them." | Book p. 117: "Every morning I made a tour to the top of the hill ... I began to tire of this duty"; "What right had I to be the judge and executioner of these men?"; "it would be unjust for me to attack them"; "my business was to conceal myself from them". "Rationalizes" is the TG's judgment; the aside is teacher-only. |
| 7 | no | "use it as a last retreat should he come under attack" -> "use it as his place of last retreat if he is ever attacked. He says five hundred of them could never find him there." | Book p. 119 ("my place of last retreat. Five hundred savages could never find me there"). |
| 8 | no | "waiting for the tide to change so they can leave in their boats" -> "Nine of them were sitting around a fire. They seemed to be waiting for the high tide so they could leave in their two canoes." "He sees some of them dance while they are waiting" -> "For an hour or so before they went off, they danced." | Book pp. 119-120: "nine naked savages sitting around a fire"; "two canoes"; "waiting for the high tide"; "For the hour or so before they went off, they had been dancing" (the book does not say only some danced). The model leaves out Crusoe's guess about what the fire was for (not asked; hard-material rule). |
| 9 | no | Past tense; "the cannibals" -> "them"; "would have been better spent otherwise" -> "should have been better spent". | Book p. 121: "All this time I was in a killing mood and took up time, which should have been better spent". |
| 10 | no | Added "From the top of his hill he saw a flash and heard a second gun, and he knew this was the signal of a ship in distress." | Book pp. 121-122. The TG answer stops at the first gun; the book says the second gun is what told him. |
| 11 | yes | **Order fixed.** TG: "laments this doesn't occur by saying, 'O, had there been but one,' many times." -> he said it when he first SAW the wreck (p. 122), before going out; then "He went out to the wreck because there might be a living creature on board whose life he could save. But besides a dog, nothing was left alive." | In the book, "O, had there been but one" comes on p. 122, before the trip; the hope of "a living creature on board whose life I could save" is p. 123; "Besides the dog, there was nothing left alive" p. 123. |
| 12 | no | List made complete and in the book's words: "two seamen's chests (with shirts, bottles, handkerchiefs, pieces of eight and gold bars), twenty gallons of liquor, four pounds of gunpowder, fire tongs, a grate, and brass and copper kettles". Opinion part framed "I think he would value the kettles most, because they are useful and better than the pottery ones he made himself." Removed "since he is running low" (gunpowder). Least important: replaced the TG quote "her treasure was of no use to anybody" with the book's stronger sentence "he says the money meant as much to him as dirt, and he would have given it all for a pair of shoes and some stockings." Removed "If his insight is to be believed". | Book p. 124. The book does not say his powder is running low in this chapter. The question asks for an opinion, so the model marks it as one. "Of no use to anybody" is about the treasure on the ship (p. 124); the dirt/shoes sentence is about what he brought home. |

## Fill-ins (data.js `fill`)
- `fill-l3e3-5` (racked), `fill-l3e3-6` (delusion), `fill-l3e3-7` (inhuman + brutality, the TG's two-blank item "7 AND 8"), `fill-l3e3-9` (cutlass), `fill-l3e3-10` (retreat) = TG List 3 Exercise 3, items 5-10. The page drops the TG framing ("After seeing the footprint, Crusoe's mind was never at rest. He said, ...") and shows the book's whole sentence:
  - item 5: TG quotes from "terrible thoughts"; the book's sentence starts with a capital "Terrible" (p. 109).
  - item 6: TG quotes "that perhaps all this was a ___,"; the page uses the whole sentence "One day it came to me that perhaps all this was a ___." (p. 110).
  - items 7-8: two blanks, ids `fill-l3e3-7-1` (inhuman) and `fill-l3e3-7-2` (brutality), keys TG p. 94 (items 7 and 8).
  - item 10: TG quotes "decided to store some of my guns ..."; the book's sentence starts "I decided" (p. 119).
  Keys unchanged (TG p. 94).
- The "today" bank is titled "Practice sentences from the Teacher's Guide" and its note explains "parole" and "cutlass" (Codex review). The sentences stay word for word; the Codex suggestion to rewrite "The strange little woman ..." is rejected because the brief requires the TG sentences verbatim.
- `fill-l3e2-10, -2, -13, -8, -5, -9` = TG List 3 Exercise 2 items 10, 2, 13, 8, 5, 9, word for word (TG p. 81; item 13 on p. 82); keys racked, delusion, inhuman, brutality, cutlasses, retreat (TG p. 94). **Flag for the grown-up:** items 8 ("the murderer was sentenced to life in prison") and 13 ("All societies consider murder an ___ act") are the TG's own sentences about murder; they are kept because the brief requires every Exercise 2 sentence for this chapter's words. Swap them out if they feel too dark for the reader.
- Other book-bank blanks (the book is the key): thunderstruck (p. 107), impassable (p. 112), spyglass (p. 113), distress (pp. 121-122). Extra word: "charcoal".
- Words that could also make sense in another blank (why the bank says "find the book's word"): "cutlass" could fit "I decided not to go out again without my ___" (book: spyglass); "retreat" could fit "the signal of a ship in ___" (book: distress). (Corrected after the Codex review: the first version wrongly said retreat fits only its own blank.)

## Vocabulary cards
- rack (List 3, definition O "to struggle or worry mentally"): kid sentence + the book's use ("racked his mind") + TG definition word for word.
- delusion (C), brutality (B), cutlass (D): TG definitions word for word (kid-friendly as printed).
- inhuman (A "cruel, uncivilized"): kid sentence first, then the TG definition word for word.
- retreat (E): **TG typo corrected**: the TG prints "a secure place, often used for hding"; the card says "hiding". Kid sentence first.
- pieces of eight: the book's own sidebar definition on p. 124 ("Spanish gold coins."), word for word.
- thunderstruck, mainland, impassable, spyglass, charcoal, distress: kid-level meanings written for this page (`vocab|` exceptions).

## Aside (data.js `asides`)
- `savages-word`, after panel 7 (p. 109, the first time the chapter says "savages": "It must be some savages from the mainland ..."), title "What Crusoe thinks, and what we know": the approved wording, unchanged (no chapter facts needed inserting).

## Sensitive content (how each hard passage is handled)
- **The footprint and Crusoe's fear (pp. 107-110)**: told fully; his fear that they would "eat me" (p. 109) is not repeated in the caption (panel 8 says they might come back in greater numbers, or take his grain and goats).
- **The feast site (p. 113)**: panel 22 quotes the shortest sentence that states it without listing body parts ("I observed a place where a fire had been made and a circle dug ... to feast on the bodies of their fellow creatures") instead of "skulls, hands, feet, and other bones". The caption says it once, plainly: "Visitors had sat there for a feast. The book says they had eaten people there." Picture: an empty beach with a ring of earth around old ashes, seen from far up a hill; Crusoe turning away.
- **His sickness (p. 115)**: panel 23 quotes "my stomach grew sick" (not the vomiting sentence); the picture shows him climbing away, hand over mouth. Q&A 5 states "he vomited" plainly because the question asks for the two physical reactions.
- **His plans to attack (pp. 116-117)**: panel 28 quotes the book ("destroy some of these monsters at their bloody entertainment and, if possible, save their victim"); the caption says "attack the visitors and, if possible, save their prisoner". The ambush and "aim at their heads" sentences are not used anywhere. The picture is an empty hillside lookout. His change of mind ("What right had I to be the judge ...") gets its own core panel (30) and is the core Q&A 6.
- **The nine visitors (p. 119)**: panel 40 quotes the book's sentence (it says "to cook human flesh"); the caption says only "he supposes the fire is not for warmth but for another feast." Quiz mc-16 uses the illustration caption "I saw nine naked savages sitting around a fire." as evidence instead. Picture: tiny distant figures around a fire, two canoes, seen through Crusoe's spyglass from behind him.
- **"Marks of horror" (p. 121)**: the sentence listing "blood, bones, and parts of human flesh" is not used anywhere; panel 43 quotes the next sentences and the caption uses the book's phrase "marks of horror". "A killing mood" is quoted because TG Q9 asks about it.
- **The drowned boy (p. 122) and the two drowned men (p. 123)**: not shown and not quoted; panel 51 quotes "Besides the dog, there was nothing left alive."
- Quiz, Fact or Fib and fill evidence: no sentence about eating, bones, blood or flesh is used.

## Codex content review (2026-10-12): changes made
- Q&A models now use the past tense throughout (Q1 "There was", Q2 "He said ... he felt ... He was not", Q3 "He summed it up", Q7 "He decided to store ... He said", Q9 "He said"). Q4: the added "thickened with pieces of timber" is the book's phrase (p. 112).
- Q5: the model now answers the two physical reactions first ("His stomach grew sick and he vomited. Then he cried, with a flood of tears in his eyes.") and puts the thanking in brackets as his belief: "He thanked God, because he believed the people where he was born were different from these visitors." This replaces "a different part of the world", which turned his judgment about people into geography (book p. 115: "where I was different from such dreadful creatures"). Panel 24's caption says the same.
- Q9: the model now says plainly "He kept thinking about how to kill them" (book p. 121: "trying to think of how to murder them"); panels 28 and 43 say "kill" plainly too.
- Q12: "they are useful and better than the pottery ones he made himself" -> "I would choose the kettles as most important, because they were useful for cooking." (the book does not compare them with his pottery); the checklist asks for a choice and a reason for most AND least important.
- Checklists now ask only what the question asks (Q1, Q2, Q3, Q5, Q6, Q11 extras removed; Q4 accepts any three protective actions from the book; Q8 "seemed to be waiting").
- Aside moved from after panel 7 to after panel 1: the chapter title "The Savages" (p. 107) is the first time the word appears. Wording unchanged.
- "inhuman" card: after the TG definition, added "Here, this word describes cruelty. It does not mean that a group of people is less human."
- No "Real words from the book" game: the only printed spoken words are Crusoe's own "O, had there been but one" (p. 122); a who-said-it game with one speaker would be trivial, and no sentence names Crusoe as speaker. Deliberate exception to the brief's conditional rule.

### Chapter 11


Source: *Teacher's Guide to the Core Classics Edition of Robinson Crusoe* (Kathy Sublette, 2003). Study Questions TG pp. 29-30, Answers TG pp. 56-58,
Vocabulary List 3 TG pp. 78-84, Vocabulary List 4 TG pp. 85-91, answer keys TG pp. 94-95. Rule: the book wins; the TG answer is kept unless it says
more than the book, uses a teacher-only aside, or needs grade-4 wording. The questions themselves are the TG's, word for word (study-question
wording: Q5 "even though he doesn't" without the answers page's comma, Q12 "towards"). The answers numbering (1-17) matches the study questions; no
misnumbering in this chapter.

## Q&A model answers (data.js `qa`)
| Q | Core | Change | Why |
|---|------|--------|-----|
| 1 | yes | Rewritten in the past tense and in the book's words: "eleven people landed with a prisoner they meant to kill and eat. The prisoner ran for his life into Crusoe's grove. Crusoe smiled at him, and the man kneeled and seemed to pray to him for help. Crusoe showed him the ladder into his castle, and the man became his servant. Crusoe thought this fellow would know how to take him to the mainland." | TG "a savage who is about to be eaten ... Eventually he will be able to show Crusoe how to reach the mainland" says it as fact; the book (p. 126) says Crusoe thought "this fellow will know how to take me there". "Savage" is not used in our own voice (see the Chapter 10 aside). |
| 2 | no | Removed "(Presumably he is thinking in terms of escape, but do notice that his motive has shifted from a desire to punish the cannibals to wanting to gain a guide...and, a servant.)". Added "if possible one of their prisoners. He hoped such a man could help him escape to the mainland, as in his dream." | Teacher-only aside. Book p. 126: "If possible, it should be one of their prisoners"; the dream's "this fellow will know how to take me there". |
| 3 | no | Removed "(Some critics believe he is putting a religious spin ...)". "The similarities between reality and his dream" -> "He saw that his dream was coming to pass: a prisoner was running toward his home." Quote corrected to the book's "this poor creature's life" (TG: "the poor creature's life"). | Teacher-only aside. Book p. 128: "My dream was coming to pass." and "called by Providence to save this poor creature’s life". |
| 4 | yes | Past tense; "the savage" -> "the runaway"; "he is swearing to be Crusoe's slave" -> "Crusoe says this was his way of swearing to be Crusoe's slave." | Book p. 129: "This was his way of swearing to be my slave." It is Crusoe's reading of the gesture; the model attributes it to him. |
| 5 | no | Removed "(You might ask students what this detail adds to the drama of this moment.)". Past tense. | Teacher-only aside. |
| 6 | no | **Softened and clarified.** TG: "The runaway uses Crusoe's sword to cut off his head in one blow." -> "The man Crusoe had knocked down was not dead, only stunned. When he sat up, Crusoe lent the runaway his sword, and the runaway killed him with one blow." A note under the question explains which man "the second savage" means. | Hard-material rule: the model states the killing plainly without the beheading detail (the book's own sentence, p. 129-131, is not quoted anywhere on the page). The TG's "second savage" is confusing: Crusoe struck the FIRST pursuer with his gun stock and shot the second (p. 128); the TG answer is about the one he knocked down. |
| 7 | no | "bury the bodies so the other savages won't find them" -> "bury the two men so the others would not find them. He buried them both in a quarter of an hour." | Book p. 131 ("bury them, so the others would not find them"; "He buried them both in a quarter of an hour"). |
| 8 | yes | Past tense; "Friday must refer to Crusoe as 'Master.'" -> "Crusoe taught Friday to call him 'master' and told him that was his name." | Book p. 132: "I likewise taught him to say master and that that was my name." (lower-case in the book). |
| 9 | no | "Crusoe indicates his disgust by showing that such an action would make him vomit" -> "Crusoe was very angry and showed his disgust: he acted as if he would vomit and beckoned Friday to come away, which he did meekly." | Book p. 132. Kept the plain statement "Friday made signs that they should dig them up and eat them" because the question asks for it; no other detail. |
| 10 | no | Past tense; "compound" -> "fort" (book's word); added "he kept all his weapons by his side"; "worried Friday may try to attack him while he sleeps" -> "worried Friday might come at him in the night"; added "But he says he needed none of these precautions, because Friday was a faithful and loving servant." | Book pp. 134-135: "Friday could not come at me inside my dwelling without making so much noise that I would be awakened. I put all my weapons by my side at night. I needed none of these precautions, however. No man ever had a more faithful and loving servant". The question asks what the arrangements reveal about trust; the book's own answer includes the turn. |
| 11 | no | (Codex review: "He called the next year" -> "He said that year was", because p. 139 says "This was the most pleasant year".) TG: "He says he does not care if he ever leaves it because he has so much delight in teaching Friday" -> "Crusoe was very delighted with his new companion and worked to teach him everything useful. His life became so easy that he said he no longer cared if he left the island." Added "He called the next year the most pleasant year of all his life on the island." | The book gives the REASON as "My life became so easy" (p. 135), not the delight in teaching; p. 139 "This was the most pleasant year of all my life on the island." |
| 12 | no | Added why: "When Crusoe shot a young goat, Friday had not seen how it was done, and he thought Crusoe meant to kill him." Added "He would not touch it for several days, and spoke to it and asked it not to kill him." "Crusoe suspects he would have worshipped it" -> "Crusoe believed Friday would have worshiped him and the gun". | Book pp. 135-136: "He had not seen the kid I shot at"; "He thought that I meant to kill him"; "If I would have let him, I believe he would have worshiped me and the gun." (me AND the gun; the book spells "worshiped"). |
| 13 | no | TG: "get to the Spanish territory" -> "Friday told him that a great way to the west lived white men with beards, like Crusoe, and Crusoe understood he meant the Spaniards. Friday said Crusoe might get among those white men if he had a boat as large as two canoes." | Book p. 141. The book says "white men" Crusoe took to be Spaniards, not "Spanish territory". |
| 14 | no | TG: "They came on shore in a longboat during a storm; Friday's tribe took them in. Crusoe suspects these are the survivors of the ship he had heard signalling for help earlier." -> "A boat like Crusoe's ship's boat came to the shore where Friday lived, driven by bad weather. Friday's people saved the white men, and seventeen of them were living there. Crusoe imagined they might be men from the ship that had wrecked in sight of his island. Friday said his people left them alone." | Book p. 142: "a boat such as this had come to the shore where he lived, driven by bad weather"; "We save white mens"; "seventeen men"; "I imagined these might be men belonging to the ship that had wrecked in sight of my island"; "the savages left them alone". Left out Friday's reason why they were not eaten (not asked; hard-material rule). |
| 15 | no | TG: "He looks like he wishes to be back there." -> "He looked toward the mainland in surprise and began jumping and dancing. 'There see my country,' he said. His eyes sparkled, and it seemed he wished to be in his own country again." | Book pp. 142-143: the book's fuller description. Friday's words are quoted exactly as printed. |
| 16 | no | Removed "(Could he also be upset at the prospect of losing his companion?)". TG quote "feast on" -> the book's words "bring them back to make a feast of Crusoe". Added "Later Crusoe said he wronged the poor honest creature with such thoughts and was very sorry." | Teacher-only aside; the book says "make a feast of me" (p. 143), not "feast on"; Crusoe's own regret is on the same page. |
| 17 | yes | Expanded with the book's facts in plain English (Friday's broken-English words are not repeated in the model): "He looked very sad and was silent. He thought Crusoe was angry with him and asked what he had done. He would not think of going home without Crusoe. He fetched a hatchet, gave it to Crusoe, and asked Crusoe to kill him rather than send him away. Crusoe saw tears in his eyes and told him he would never send him away." | Book p. 144. |

## Fill-ins (data.js `fill`)
- `fill-l3e3-11` (bolted, p. 127), `fill-l3e3-12` (humble, p. 132), `fill-l3e3-13` (submission, p. 132), `fill-l3e3-14` (hankered, p. 133), `fill-l3e3-15` (precautions, p. 135) = TG List 3 Exercise 3 items 11-15; `fill-l4e3-1` (deceit, p. 143) = TG List 4 Exercise 3 item 1. The page drops each TG framing ("When Friday was waiting to be killed he was left alone a minute ...", "Crusoe was upset by Friday's desire to practice cannibalism ...") and shows the book's whole sentence:
  - item 11: TG quotes from "and with the hope of life"; the page shows the whole sentence from "At this moment, that poor wretch".
  - item 13: TG quotes "put my foot on his head to show his ___ to me,"; the page shows the whole sentence "Then he put his head on the ground and, as he had done before, put my foot on his head to show his ___ to me."
  - item 14 (hankered, "I saw he ___ to eat some of the flesh and was still a cannibal in his nature.", p. 133): **left out of the book bank** under the Hard material rule ("Quiz/fill items must not use gory sentences"), after the Codex review. This is an exception to "ALL TG Exercise 3 items". "hanker" is still taught on panel 33, on its card, and in the today bank (cake sentence).
  - item 15: the TG prints no quotation ("later realized he needed none of these ___"); the book's sentence is "I needed none of these precautions, however." (p. 135).
  Keys unchanged (TG pp. 94-95).
- `fill-l3e2-3, -6, -12, -14, -1` = TG List 3 Exercise 2 items 3, 6, 12, 14, 1 (TG p. 81; items 12 and 14 on p. 82) and `fill-l4e2-13` = TG List 4 Exercise 2 item 13 (TG p. 89), word for word; keys bolted, humble, submission, hankered, precautions, deceit (TG pp. 94-95).
- Other book-bank blanks (the book is the key): dejected (p. 126), tawny (p. 132), navigation (p. 146). Extra word: "stock". Today-bank extras: "tawny", "navigation".
- Words that could also make sense in another blank (why the bank says "find the book's word"): "humble" could fit "I became very ___" (book: dejected); "submission" or "precautions" could be read into "Now I had to teach Friday ___" in ordinary English (book: navigation); in the today bank "bolted" could fit the cake sentence ("the guests bolted for a piece"), hence the hint; "dejected" could loosely fit "Because of the ___ way Ginny acted" in the today bank only if the child ignores the rest of the sentence (it is not in that bank's word list, so no clash there).

## Vocabulary cards
- bolt (List 3, G "to run in an attempt to escape"), hanker (N "to want or desire"), precautions (L "steps taken to prevent harm or failure"), deceit (List 4, A "betrayal, dishonesty, trickery"), dejected (List 2, M "very sorrowful, depressed"): TG definitions word for word. Card words are the TG list words ("bolt", "hanker"); the book and fill blanks use "bolted", "hankered".
- humble (I "modest"), submission (K "the act of placing oneself at another’s command"): kid sentence first, then the TG definition word for word.
- providence (List 2, B): kid sentence, then the TG definition word for word (its grammar is the TG's: "fate, destiny considered to the working out of God's will").
- stock: the book's own sidebar definition on p. 128, word for word ("The part of a gun to which the barrel is attached.").
- swiftness, tawny, navigation: kid-level meanings written for this page (`vocab|` exceptions).

## Book quotes
- None. The coordinator removed the "Real words from the book" game (every answer was Friday, and it turned his broken English into a game). The Codex suggestion to restore it with "master"/"Friday" labels is rejected for the same reason.

## Aside (data.js `asides`)
- `fridays-name`, after panel 26 (p. 132, Crusoe names him Friday and teaches him "master"), title "Friday's name": the approved wording, unchanged. **Checked: the book never gives Friday's own name.** I searched the text of Chapters 8-13 (work/ch08-13/read.txt) for "name": the only hits about Friday are p. 132 ("his name would be Friday ... taught him to say master and that that was my name") and p. 139 ("know the names of things"). Chapter 12 (Friday's father) and Chapter 13 give no name either.
- No "savages" aside in this chapter (the brief lists it for Chapters 8, 10, 12 and 13).

## Sensitive content (how each hard passage is handled)
- **The two prisoners (p. 127)**: panel 8 quotes "two miserable souls were dragged from the boats and brought out for slaughter"; the caption says once "The book says one of them is killed at once." The sentence about "cutting him open" is not used anywhere. Picture: Crusoe's horrified face behind his spyglass; what he sees is not shown.
- **The rescue fight (p. 128)**: panel 14 is a zoom-in on the gun's stock (the book's sidebar word), no blow shown; panel 15 caption: "The second man gets ready to shoot an arrow at Crusoe, so Crusoe shoots first. The book says he killed him." Picture: drifting gun smoke and the frozen runaway, no other men in frame.
- **The sword (pp. 129-131)**: panel 19 quotes up to "So I lent it to him."; the caption says once "The book says the runaway killed the man with one blow." The beheading and "brought the head" sentences, and the wound/blood sentence, are not used anywhere. Picture: Crusoe handing the sword over (the moment before). Panel 20 (signs of triumph) quotes only "He seemed astonished that I had killed the other Indian so far off."
- **The burial (p. 131)**: smooth sand mounds only.
- **Friday's wish to dig up and eat the dead (p. 132)**: panel 28 caption states it once, plainly; picture: Crusoe beckoning Friday away along a path.
- **The feast site (p. 133)**: panel 30 quotes "My blood ran chill in my veins. My heart sank at the horror of the spectacle. It was dreadful to me, though Friday thought nothing of it." (shortest sentences that carry it); the list of skulls, hands and "pieces of flesh" is not used anywhere. Panel 32 (burning) quotes the book's one plain sentence; picture: a big fire and smoke seen from far away.
- **Crusoe's threat (p. 133)**: panel 33 quotes the book and the caption says it plainly ("lets Friday know he would kill him if he showed signs of it"); it is also a premise of the judge question, as the brief asks.
- **"Never eat human flesh again" (pp. 136-138)**: caption says "he will never eat people again".
- **"Master" and "slave"**: kept in the book's words and attributed to Crusoe ("Crusoe says this was the man's way of swearing to be his slave"); the aside follows the naming panel; the judge question invites the reader to weigh it.
- **Teaching him about God**: this abridged edition does not have the religion lessons; the only line is p. 141 "I told him ... how we worshipped". Panel 49 says "He tells him about Europe and England"; nothing about God was added.
- Quiz and Fact-or-Fib evidence: no sentence about killing in detail, eating, bones, blood or flesh (mc-8 uses "preparing to shoot at me"; mc-17 "He thought that I meant to kill him").
- Removed the "Real words from the book" game (3 Friday quotes): every answer was Friday (guessable), and it turned his broken English into a game. His words remain in the panels' book quotes.

## Codex content review (2026-10-12): changes made
- Checklists: Q1 "In the dream, Crusoe believed the man would know how to take him to the mainland"; Q6 now requires "The runaway killed the stunned man with Crusoe's sword"; Q9 "Friday wanted to dig up the men and eat them"; Q14 requires only the arrival in bad weather and the rescue (Crusoe's shipwreck guess is in the model, not the checklist); Q16 requires the fear ("come back with his people to make a feast of him", "forget all he had said"), not the later regret.
- Captions: panel 5 now quotes "get a savage in my possession" and says he wanted a servant who might guide him; panel 37 "Crusoe later says no man ever had a more faithful and loving servant"; panels 26 and 38 "teach him English" instead of "teach him to speak" (Friday already spoke his own language, p. 129).
- Today bank retitled "Practice sentences from the Teacher's Guide"; its note adds a hint for the cake sentence ("think about what the guests wanted", because "bolted" could also fit) and explains "submission" in the employee sentence. Sentences unchanged.
- Cards: "humble" first sentence now "Not boasting or acting as if you are better than others."; "dejected" gets a kid sentence "Very sad and discouraged." before the TG definition.
- Rejected: adding the Chapter 10 "savages" aside to this chapter (the brief lists it for Chapters 8, 10, 12 and 13 only and says not to add other framing; left for the coordinator to decide).

### Chapter 12


Source: *Teacher's Guide to the Core Classics Edition of Robinson Crusoe* (Kathy Sublette, 2003). Study Questions TG p. 31, Answers TG pp. 59-60,
Vocabulary List 4 TG pp. 85-91, answer key TG p. 95. Rule: the book wins; the TG answer is kept unless it says more than the book, uses a
teacher-only aside, or needs grade-4 wording. The questions themselves are the TG's, word for word (the Study Questions page wording; the
Answers page words Q1 "Why is Friday so afraid..." and Q9 "What might this reveal..." slightly differently; numbering 1-13 matches on both pages).
Models labelled "from the Teacher's Guide" are ADAPTED as listed here. All models are in the past tense.

## Q&A model answers (data.js `qa`)
| Q | Core | Change | Why |
|---|------|--------|-----|
| 1 | no | "He thinks his enemies have come back looking for him to eat him." -> "He thought they had come to look for him and eat him." | Book: "He thought the savages had come to look for him and eat him." (p. 149). The book does not say "come back" or "enemies" here. |
| 2 | yes | Past tense only ("He said ... meaning that he would follow Crusoe's orders absolutely."). Checklist accepts either printed form, "I die when you say die" (p. 150) or "Me die when you say die, master" (p. 149). | The TG quotes the p. 150 form; the book prints both. |
| 3 | no | "He is a European" -> "He was a European, a white man with clothes on, one of the 'bearded men.'" | Book p. 151: "this prisoner was one of the bearded men", "a white man ... He was a European and had clothes on." |
| 4 | yes | "He does everything that Crusoe does" -> "He did just what Crusoe did when they fired their guns" (Codex 5: their jobs differed, p. 153). "he seems to kill more of the savages" -> "His aim was much better than Crusoe's, so on the first shot he hit more of the men than Crusoe did." Added: "He also looked out from the great tree, ran back to fetch the guns, and chased the men who ran." "its execution rests at least as much on Friday" -> "Friday did at least as much of the work". | Plain, not gory (hard-material rule); book p. 152: "Friday's aim was so much better than mine that on the first shot he killed two and wounded three. I killed one and wounded two." The added roles are pp. 151 and 153. Grade-4 wording. The question's words "ambush" and "cannibals" are the TG's and are kept (questions are word for word). |
| 5 | no | Past tense only. | |
| 6 | no | Past tense; "larger numbers" now quotes the book: "two or three hundred more". | Book p. 154. |
| 7 | yes | Past tense only. Checklist: the father is required; Friday's joy is marked "Also good" (optional). | |
| 8 | no | "very thirsty and cannot stand well because his ankles are swollen from having been tied" -> "weak and very thirsty, and he could not stand because his ankles were so swollen from the vines he had been tied with". "They give him food and drink then take him and the father back to the compound to rest" -> "They gave him water, bread and raisins. Then Friday carried the Spaniard to the canoe and paddled both rescued men home, where Crusoe gave them shelter and beds of rice straw to rest on." | Book p. 156: "he was so weak and his ankles were swelled so painfully from the vines that he could not" (not "could not stand WELL"); pp. 156-157 for the boat, shelter and rice straw. "Compound" is not the book's word. |
| 9 | no | Removed "(There may be less irony than in the scene when he described his dinner.)". "He is asserting the control he has on the island, even in the presence of another European" -> "It showed that Crusoe saw himself as the commander of the island, with control over the people on it, even over another European." | Teacher-only aside removed; grade-4 wording; "commander" is the book's word (p. 159). |
| 10 | no | Past tense; "Crusoe learns later that they told" -> "Crusoe learned years later that the four who escaped told"; "the fire of the gods" -> "fire from the gods". | Book pp. 157-158: "Years later, I learned that the four men had survived ... destroyed by fire from the gods." |
| 11 | no | "living in fear that the tribe will change their minds and eat them" -> "they still expected to be eaten every minute"; "for want of necessities" -> "because they lacked things they needed" (grade-4 wording, Codex 24). Added "at peace with Friday's people" and "They often talked of escape, but they had no ship and no tools to make one." | The TG's "change their minds" is its inference; the book says "They still expected to be eaten every minute" (p. 158) and "were indeed at peace with the savages" (p. 158). Stated once, plainly. |
| 12 | yes | "Instead of trying to join the Spaniards in Friday's tribe, he decides to bring them to his island if they will accept him as their commander" -> "His thoughts of sailing to the mainland cooled. Instead, he decided to help the Spaniards: the Spaniard and Friday's father would go to the mainland and bring them to Crusoe's island, if they would make a solemn vow to accept him as their commander." "because they are so desperate" -> "because they were so out of hope". | Book p. 158: "I returned to my former thoughts of voyaging to the mainland. But these thoughts cooled"; pp. 158-159 "solemn vow", "commander", "his men were so out of hope"; p. 159 "send the old savage and the Spaniard to the mainland to get them". |
| 13 | no | "make other necessary preparations" -> "Crusoe's grain would not be enough for the four of them and all the Spaniards on a voyage to the American colonies. It also gave them time for other preparations, like cutting down trees for building a ship." | Book p. 159 (grain, American colonies, "trees fit for our shipbuilding"). |

## Fill-ins (data.js `fill`)
- The book-sentence bank is a "find the book's word" exercise; more than one word can make sense in some blanks, and only the book's word is marked right. Cross-fits noted by hand: "provisions" and "necessities" ("prepared necessities for our voyage", "lacked so many provisions"); "interpreter" in the spyglass blank ("took my interpreter up the hill"); "wariness" in the despair blank ("talks always ended in wariness"). The extra word "bushels" fits no blank.
- Today bank extras changed from "thicket", "interpreter" to "despair" (a noun, like "wariness") and "enchanted" (an adjective, like "nimble"), so grammar alone does not give the answer (Codex 15).
- `fill-l4e3-2` (wariness) = TG List 4 Exercise 3 item 2. The TG frames it ("While trying to get a better view of the savages, the careful Crusoe") and quotes "entered the woods with all possible ___ and silence"; the page shows the book's whole sentence "I entered the woods with all possible ___ and silence." (pp. 150-151, across a page turn, no caption). Key "wariness" (TG p. 95).
- `fill-l4e3-3` (nimble) = TG List 4 Exercise 3 item 3. The TG framing ("Friday tried to follow the runaway savages but a quick one,") is dropped. The book's whole sentence begins "Friday pursued them there and killed one, but the other..." (pp. 153-154); to keep killing out of the exercise (hard-material rule) the page shows the same part the TG quotes, introduced by an ellipsis: "...the other, who was too ___, reached the shore and swam out to the canoe." Key "nimble" (TG p. 95).
- `fill-l4e2-1`, `fill-l4e2-12` = TG List 4 Exercise 2 items 1 and 12, word for word (modern sentences; item 1 is on TG p. 88, item 12 on TG p. 89); keys "wariness", "nimble" (TG p. 95).
- The other eight blanks are the book's own sentences with a chapter word removed; the book is the key.
- List 4's "ambush" has no Exercise 3 item; the word is not in Chapter 12's text (it appears in Chapter 13, p. 173), so it is taught in Chapter 13. "deceit" (Exercise 3 item 1) is Chapter 11 (p. 143).

## Vocabulary cards
- wariness = TG List 4 definition H ("caution; being careful"), nimble = TG definition F ("able to move quickly and well, agile"), both word for word, "Teacher's Guide, Vocabulary List 4".
- All other cards: kid-level meanings written for this page (the book uses the words without defining them); listed as `vocab|` exceptions in align-exceptions.txt.

## Bubbles
- Friday's and the Spaniard's speech bubbles are our dramatization in clear, simple English ("Three canoes! Over there!", "I can shoot. But there are so many of them.", "This is my father!", "I have none. I ate it all myself."). The book's own words ("O, master! O, bad! Yonder ... one, two, three canoe!", "Me shoot ... but there many great number.", "None, ugly dog eat all up.") stay only in `book` fields; "Me die when you say die, master." is also a "real words" bookQuote (p. 149) and is quoted in the panel 5 caption.

## Asides
- `savages`, after panel 1 (moved from panel 3 after the final whole-unit review, 2026-10-13: the chapter title "The Savages Return" already uses the word, p. 148, and Chapter 10 places its note after panel 1 for the same reason; the first `book` sentence using it is p. 149): title "What Crusoe thinks, and what we know", the approved text unchanged (no chapter facts needed inserting; "the people who come to the island" already fits the canoes of p. 148). No other asides.

## Sensitive content (hard material)
- p. 149 "Their business seemed to be to have a banquet of human bodies, nothing more than was usual among them." Not quoted on the page. Stated once, plainly, in the panel 8 caption: "Crusoe believes they have come to have a feast of their prisoners, as they usually did." Panel 3 keeps Friday's fear in the book's words ("look for him and eat him", p. 149).
- p. 149-150 "I told Friday I intended to kill them all." Kept plainly (panel 9 caption and book; the judge question's premise), because it is central to judging Crusoe's choice. Picture: Crusoe's angry face on the hilltop, nothing else.
- p. 151 Friday's report "eating one of the prisoners" and "sent the other two to butcher the poor European": not quoted. Panel 13 caption: "another prisoner lies tied up on the sand, the one they will kill next."
- pp. 151-153 the fight (numbers killed and wounded, "most of them all bloody", the Spaniard "cutting two of them to pieces", the fight with the wooden sword, Friday with his hatchet): never quoted on the page, never in quiz, fill or model answers. Stated once in the panel 17 caption: "The book says some of the visitors are killed and others are hurt." Panel 23's caption says only that the weak Spaniard "wins a fierce fight with a strong man". Panel 24's book field is the TG's nimble sentence, which begins "Friday pursued them there and killed one" (book wording, the shortest sentence carrying the TG word); the fill item quotes only its second half.
- Pictures for pp. 151-154 show the moment before (panel 16: both aiming from the thicket, beach far away and blurred), gun smoke with no people (17), distant standing figures (18), running and shouting (19), cutting the prisoner free (20), a swimmer and a canoe at sea (24-25). Every scene prompt ends with "No blood, no wounds, no bodies, no one lying hurt on the ground."
- p. 157 burying "the bodies of the savages and the horrible remains of their feast": the book field is the next sentence only ("He performed this so well that I hardly knew the place..."); caption: "bury the dead and what is left of the feast", once; picture: an empty, clean beach.
- p. 157 "kill a yearling goat and stew it": caption says only "Friday makes a stew of goat meat with rice and barley."
- p. 158 "They still expected to be eaten every minute": in the Q&A 11 model and checklist only, once, plainly.

## Codex content review (2026-10-12): findings and what was done
1. deep-whatif "told the truth: that two men with guns did it" -> "What might have happened if the four men who escaped had understood that men with guns, not thunder and lightning, had attacked them?" (the Spaniard also fought, p. 153; they did not lie: "They did not think men could kill at a distance", p. 157); talk prompt says the checklist points are only examples.
2. Panel 42 "live with the visitors" -> "live on the mainland with Friday's people" (Ch 11 p. 142 "seventeen men remained living with his people"; TG Q11).
3. Panel 31 caption: the chase stops because Crusoe "did not have the heart to call him" (p. 156), not only because of distance; deep-why checklist says so too.
4. Panel 27 "He thinks he is about to be killed" -> "He seems to believe..." (p. 154). Cause pair c3 now names Friday's father's opinion ("His opinion was", p. 157).
5. qa-4: see table (Q4).
6. qa-8: "paddled him and his father home" -> "paddled both rescued men home" (whose father was ambiguous).
7. qa-12 checklist "stopped thinking of sailing" -> "became less eager to sail to the mainland himself, and decided to send for the Spaniards instead" ("these thoughts cooled", p. 158).
8. Panel 30 pg "154-156" -> 154 (the whole quote is on p. 154).
9-11. Picture prompts: panel 25 the canoe is no longer "empty" (a prisoner is in it, p. 154); panel 35 Crusoe carries no muskets (Friday fetches them after the meal, p. 157); panel 1 is indoors ("the rain kept me indoors", p. 148).
12. Panel 43: "before they reached land" -> "before they reached the coast where Friday's people lived" (p. 158 "the cannibal coast"); the picture no longer shows a storm (Ch 12 does not say a storm caused the wreck).
13. The Spaniard's prompt no longer says "torn", "dirty", "barefoot" (p. 151 says only "had clothes on"). Crusoe's age in every prompt is "about fifty ... beard streaked with gray" (coordinator's change; Ch 11 p. 146 "my twenty-seventh year of captivity"), a deliberate, consistent exception to the brief's "thirties".
14-15. Fill cross-fits and today extras: see Fill-ins above.
16. Quiz option clues: mc-8 options all in yards; mc-7, mc-11, mc-15 wrong options as detailed as the right one; mc-11 asks what he gave "right after he cut him free" (bread and raisins came later, p. 156); mc-17 Poll replaced ("By writing notes to each other").
17. tf-6 "milk in a basket" -> "goat's milk in an earthen jug" (one changed detail; the book: fresh water, p. 156).
18. Checklist points that go beyond the question are now marked "Also good:" (qa-3, qa-6, qa-7, qa-13).
19. qa-12 gets a note saying what "this information" is (p. 158); panel 45 (the commander vow) is now on the Quick path instead of panel 51 (still 16 core panels).
20. Order: o3's evidence is now "I entered the woods with all possible wariness and silence."; o5 "Friday recognizes his father in a canoe."
21. The cannibalism statement moved: panel 8 no longer says "feast of their prisoners"; panel 13 says once, plainly, "He reports that the visitors are around their fire, eating one of the prisoners." (p. 151).
22. Pledge repetition reduced: removed from panel 9's caption and qa-5's checklist; mc-3 now asks what Crusoe told Friday about the danger (p. 149). mc-17 says "the men he called his 'new subjects'". Kept: panel 5, the TG's Q2, and the one real-words quote. REJECTED the suggested bookQuote "We will talk later. We must fight now.": align.py requires an attribution sentence that names the speaker, and Crusoe never names himself in the first-person book.
23. deep-judge second fact: "how many people died" -> Crusoe's anger: he said he intended to "kill them all" (pp. 149-150).
24. New cards/glosses: "ambush" (TG List 4 definition J, word for word; panel 16 caption: "a surprise attack from hiding") and "hides" (animal skins; panel 43); qa-11 "for want of necessities" -> "because they lacked things they needed".
25. This log: Q7 marked core; Q9 model now "It showed..." (past tense).

## Picture-review lessons (coordinator, 2026-10-12)
- Panel 49: "young goat kids" -> "young goats" (the model drew children); one grown man.
- Panel 36: the invented "canvas shelter" removed (the book says only "shelter", p. 157); two grown men.
- Panel 47: no spades or shovels (this edition never gives Crusoe one); "all four of us fell to digging" (p. 159) is shown with sharpened wooden digging sticks and bare hands, "NO spades, NO shovels", exactly four grown men.

### Chapter 13


Source: *Teacher's Guide to the Core Classics Edition of Robinson Crusoe* (Kathy Sublette, 2003). Study Questions TG p. 32, Answers TG pp. 61-63,
Vocabulary List 4 TG pp. 85-91, answer key TG p. 95. Rule: the book wins; the TG answer is kept unless it says more than the book, uses a
teacher-only aside, or needs grade-4 wording. The questions themselves are the TG's, word for word (Study Questions page wording; the Answers page
words Q10 "retook his ship"). All models are in the past tense.

**TG misnumbering:** the Study Questions page has 16 questions; the Answers page skips 16 and prints the last answer as "17." The page uses
`tgq: 16` and shows a note under the question: "In the Teacher's Guide this question is number 16, but its answer is printed as number 17."

## Q&A model answers (data.js `qa`)
| Q | Core | Change | Why |
|---|------|--------|-----|
| 1 | no | "do not usually come" -> "rarely came"; "thieves or rogues" -> "thieves and murderers". | Book p. 162: "where the English rarely came. It was possible they were really thieves and murderers." |
| 2 | no | Removed "(This innocent comment helps Defoe encourage us to look for more parallels between the savages and the English.)". "just like his own people do" -> "just like the people who came to the island in canoes". Added Crusoe's answer. | Teacher-only aside. Friday's words compare the English with "savage mans" (p. 162), the people who came in canoes; the book's own sentence is quoted in panel 6's book field. Crusoe's reply is the book's (p. 162). |
| 3 | no | "Like him when he first came to the island and was terrified, they have no idea that they are about to be delivered." -> "Both felt lost: when Crusoe first came on shore he gave himself up for lost and did not know how he might be saved. In the same way, the three prisoners did not know how near deliverance was to them: Crusoe was close by, ready to help." (Codex 5: Crusoe's own rescue was NOT near.) Removed the parenthetical about the word "deliver". | Book p. 163: "how I felt when I first came on shore and gave myself up for lost ... these men knew nothing of how near deliverance was to them." Teacher-only aside. |
| 4 | no | Starts with the book's own reason, quoted: "He knew he had 'another kind of enemy than before.'" Then the TG's reasons in grade-4 words, facts first: all but the three prisoners had weapons, and there were more of them than Crusoe and Friday. The TG's inference is kept as an inference WITH its qualification: "They knew what guns were, so after their first surprise they might not be afraid of gunfire the way the men in the canoes had been." (Codex 2.) | Book p. 164; "three of whom were unarmed" (p. 162) shows the rest were armed. The gunfire point is the TG's inference (the book does not say it here); it is kept because the book does not contradict it, and Chapter 12 p. 157 says the canoe people "did not think men could kill at a distance". |
| 5 | no | Removed "perhaps reflecting his insight into his own situation". Past tense. | Teacher-only aside. |
| 6 | yes | "There has been a rebellion on the ship and the men who have taken control are going to leave the captain and his allies on the island then sail off." -> "There had been a mutiny on the ship. The seamen rebelled against their captain and set him ashore on the island with his mate and a passenger. They believed the island was uninhabited, so the three men expected to perish there." | Book p. 166: "My men mutinied against me and have set us ashore on this deserted place. These men with me are my mate and a passenger. We expected to perish, believing the island to be uninhabited." The book never says the mutineers planned to "sail off". |
| 7 | no | Removed "(Defoe may be showing us yet another egocentric individual ...)". "put on this island just to save him" -> "kept alive on this island just to save the captain's life". | Teacher-only aside; book p. 168: "I had been preserved there to save his life." |
| 8 | yes | Past tense; "smash" -> "staved"; "two loyal men" -> "two of them stayed to fight on Crusoe's side"; "lets them be filled with wonder" -> "let them be confused". Added the hollering trick: "Then Friday and the mate hollered and answered to lead them from hill to hill, so they could not get back to their boat before dark." ("before dark": they did reach it hours later, p. 172; Codex 4) | Book pp. 168-172. The TG stops before the main trick; the book calls the plan "a trap" (p. 168) and the hollering is how it works (pp. 171-172). The two kept back were prisoners kept "on the captain's recommendation" (p. 170). |
| 9 | no | Removed the Tempest aside. "captured by Crusoe" -> "Crusoe had surprised them and they had joined his side." Added: "The men had also been led from hill to hill by voices in the woods until dark." | Book p. 172: Crusoe crossed the creek, "surprising the two men", who "were easily persuaded to join us"; pp. 172-173 the hollering and the enchanted-island talk. |
| 10 | yes | Added "reached the ship about midnight" (p. 174 "came up to the ship about midnight": the arrival time, Codex 3). "They pretend to be mutineers" -> "called to the ship that they had brought the men and the boat back"; "knock down everyone on deck" -> "captured everyone there"; the rebel's death stated once, plainly: "He wounded the mate in the arm, and the mate killed him." "The implication, however, is that he helped plan the attack" -> "But the plan for taking the ship was Crusoe's: he told it to the captain, who liked it well." Added that Crusoe and Friday guarded the five prisoners in the cave. "waiting for the signal of success" -> "the captain ordered seven guns fired ... waiting for that signal" (p. 175 "ordered", Codex 28). | Book pp. 174-175: "they hailed the ship and told those on board that they had brought the men and boat back"; "they captured all on the deck"; p. 174 "I told the captain my plan for taking the ship, which he liked well" (so it is stated, not implied); "Friday and I would stay to guard the five prisoners in the cave". Not gory: "shot the rebel through the head" is not repeated. |
| 11 | no | Removed "(In both men's reactions, Defoe is asserting the Puritan faith in divine providence.)". Added "a chain of wonders". | Teacher-only aside; book p. 176. |
| 12 | yes | "He sentences them to living on the island, for which they are grateful since execution for mutiny was their alternative." -> "For the prisoners still being held, he decided they should stay on the island. They were grateful, because otherwise they would have been carried to the gallows in England." "For the prisoners still being held": some mutineers had joined the captain for a pardon (p. 174), so not all survivors were left (Codex 6). Added the second half of the question, which the TG answer leaves out: what he taught them and left them. | Book p. 177: "they would rather stay there than be carried to the gallows in England"; "showed them my fort, the way I made bread ... how to make cheese"; "I left them five muskets, gunpowder, and garden seeds"; the letter and the promise about the Spaniards. Gallows named plainly, no detail. |
| 13 | no | Added the date; removed "(You might ask students what they think Defoe is implying ...)". | Book p. 177. The question says "went on board the ship"; the book: "The next day I went on board the ship ... I left the island on the 19th of December, 1686 ... I was delivered from this captivity on the anniversary of the day that I made my escape from the Moors." |
| 14 | no | Past tense; added "and he had long ago been given up for dead"; "Crusoe helps each of them succeed in life" -> what he did for each nephew. | Book p. 179. |
| 15 | no | "Not only does he have the wealth from the Spanish ship" -> "He took with him the money he had on the island, some of it from the Spanish ship." "much sugar and tobacco" -> "hundreds of chests of sugar and rolls of tobacco". | Book p. 177 "I also took the money I have mentioned" (the pieces of eight and gold bars from the Spanish wreck are Chapter 10, p. 124); p. 179 for the letter. The book prints "£5,000" (the extracted text shows "p5,000"). |
| 16 (TG answers "17") | no | TG says "Answers will vary." -> a SAMPLE answer (src "sample"): joy at the colony with five women and twenty children, sadness at the violence against the villains, and how "I" would feel. | Gives a model without pretending there is one right answer. Facts from pp. 179-180. |

## Fill-ins (data.js `fill`): four banks
The chapter has 11 Exercise 3 items plus "ambush" (List 4, Exercise 2 only), so the work is split into four banks of 6-9 blanks:
"Sentences from the book, part 1 (pp. 161-170)" (9 blanks + extra "thieves"), "part 2 (pp. 173-177)" (9 blanks + extra "heaven"),
"Use the words in other situations, part 1" (7 blanks: mutiny, mused, conspiracy, gallows, stave, rogue, incorrigible; extras "marksman", "uninhabited"), "part 2" (5 blanks: ebb, villainous, relics, ambush, volley; extras "liberty", "anniversary"). The today words were regrouped after Codex 14 so that incorrigible/villainous (the puppy sentence) and ambush/rogue (the subway sentence) are no longer in the same bank. Remaining weak cross-fit: "volley" in the subway sentence ("surprised by the volley"); the TG key is "ambush". The "today" titles say "in other situations" (the TG sentences include Puritans and 18th-19th-century executions, Codex 16).
- Exercise 3 items 4-12 and 14 = the book's own sentences. The TG framings are dropped ("The English captain told Crusoe,", "Some of the rebels gave up because", "After the captain told Crusoe his situation, Crusoe", "To prevent the men getting back to the ship, Crusoe decided", "The captain wanted to spare three men who", "The rebels couldn't figure out why their boat was ruined so", "When the men who were led astray by Friday's shouts returned,", "The captain wanted revenge on the main outlaw and", "When discussing the prisoners the captain said they", "To have things by which to remember his time on the island, Crusoe said,"), and the page shows the book's full sentence: item 5 adds the book's ending "or any of the colonies" and the missing space ("gallows as"); item 8 adds the sentence start "Three of them, the captain said,"; item 9 adds "When there was no answer," and "which made the woods ring with echoes"; item 12 starts "We might dare to take them with us" and ends at "incorrigible." (the TG's follow-up "and would never be sorry for their deeds" is not in this edition's sentence).
- **Exercise 3 item 13 (villainous) differs in this edition.** The TG quotes "I knew of their ___ behavior to the captain and was resolved to punish their evil." This edition (p. 176) reads: "I had the men brought before me, as governor, and told them that I knew of their villainous behavior to the captain." The page uses the BOOK's sentence; key "villainous" unchanged (TG p. 95).
- Exercise 2 items 2-11, 14 and 15 word for word (items 2-11 on TG p. 88, items 14-15 on TG p. 89). Item 2's key is "mutiny" (verb), while Exercise 3 item 4's is "mutinied"; both are kept as the TG keys them.
- "ambush" has no Exercise 3 item; its book blank is the book's own sentence "I drew my ambush nearer." (p. 173).
- The other book blanks (deliverance, marksman, uninhabited, governor, liberty, anniversary) are the book's sentences with a chapter word removed.
- Cross-fits ("find the book's word" framing; the part 2 note now says another word may seem to fit but only the book's word is right): "villainous" in "the two who were ___" (item 12), "governor" in "have the ___ in his power" (item 11), "incorrigible"/"villainous" in "They called me ___" (governor blank). The earlier claim that no other word fits was wrong (Codex 15). The bank notes now say the sentences "come directly from" the book and name the captain as the speaker of "My men mutinied..." and "We expected to perish..." (Codex 16).
- The today-1 "gallows" sentence is the TG's ("people often stood at the foot of the ___ to watch criminals being executed"): plain, kept word for word.

## Vocabulary cards
- TG List 4 definitions, word for word: mutiny (N), muse (L), stave (B), conspiracy (C), ebb (O), ambush (J), villainous (D), relics (I).
- gallows: TG definition G with one spelling fix ("publically" -> "publicly").
- volley, rogue: a kid-level first sentence ("Many guns fired at the same time.", "A dishonest, bad person.") followed by the TG definition word for word (K, M).
- incorrigible: the BOOK's own word box on p. 176 ("Someone who refuses to be corrected or reformed."), source shown as "The book's own word box, p. 176" (book glossaries win over the TG's "not capable of being reformed or corrected").
- ambush: TG definition J word for word, then the book's meaning on p. 173 ("my ambush" = the people hiding and waiting to attack; Codex 20).
- mate ("A ship's officer who helps the captain.") and uninhabited ("With nobody living there.") added for p. 166 (Codex 20).
- governor, deliverance and the other panel words: kid-level meanings (book uses them without defining); all listed as `vocab|` exceptions.

## Bubbles
- Friday's bubbles are our dramatization in clear English ("They have come! They have come!", "Will the English eat their prisoners?", "Hallo! Over here!"). The book's "Master, master, they are come. They are come." is a "real words" bookQuote; "O master! You see English mans eat prisoner just like savage mans." stays only in panel 6's book field.
- The seaman's "Let her alone, Jack. She'll float with the next tide." and the captain's "My friend, there is your ship. She is yours, and so are we." are the book's words. Panel 40's bubble "Lay down your arms and trust in the governor's mercy!" is a SHORTENED adaptation (the book adds "while you have your lives", p. 174); the full words are in the real-words game (quote-arms). (Codex 29.)

## Asides
- `savages`, after panel 6 (the first `book` sentence with the word: Friday's "just like savage mans", p. 162): title "What Crusoe thinks, and what we know", the approved text plus one inserted chapter fact (below). No other asides. The aside has one inserted chapter fact (Codex 22): "Here Friday uses the word for the earlier canoe visitors; the newcomers in this chapter are English sailors." Panel 33's book field also contains "the place where the savages landed" (p. 171), after the aside.

## Sensitive content (hard material)
- p. 162 "eat prisoner": Friday's question and Crusoe's answer ("they will murder them, but they will not eat them") are stated once in panel 6 and Q&A 2, plainly.
- p. 163 "one of the villains lift his sword as if he meant to strike": not quoted; panel 7 caption says Crusoe "expects the prisoners to be killed at any moment"; picture shows only Crusoe's anxious face.
- p. 167 the capture (one killed on the spot; the other "knocked down ... so that he never spoke again"): never quoted; stated once in panel 18's caption: "The book says the two dangerous villains are killed." Picture: three seamen kneeling with hands up, after the fact.
- p. 173 the boatswain and the man next to him ("shot in the body. He died an hour later"): not quoted; panel 39 caption: "The book says the boatswain and the man next to him are killed." Picture: the moment before, figures in moonlight, nobody shooting.
- p. 175 the retaking ("knocked down a mate and the carpenter with the butt-ends", "shot the rebel through the head"): not quoted; panel 44 caption: "the mate shoots and kills the rebel captain"; panel 43 picture is the climb aboard (the moment before); panel 44's is seven cannon flashes far out at sea. Q&A 10 says once: "the mate killed him."
- pp. 176-177 the gallows and hanging: "gallows" appears plainly (panel 24 caption "(hanged)", panel 52, fill items, the TG definition card). The captain's wish to have two men "hanged at the first English colony" is said once, plainly (panel 50). The rebel captain "hanging from a yard arm of the ship" (pp. 176-177) is NOT mentioned anywhere on the page or in any picture. "I did not know why I should not hang them as pirates too" -> panel 51: "He says he could hang them as pirates."
- p. 179 his family "dead": stated plainly (panel 59, mc-24, Q&A 14).
- pp. 179-180 "used violence against the villains I left there" -> "used violence against the villains he left there" (panel 64; the earlier "had to use force" added a justification the book does not give, Codex 1), "the violence against the villains" (Q&A 16 sample, deep-judge talk); "despite attacks by the Indians, they live there still" -> panel 65 caption "despite attacks, they live there still" (the book's sentence is in the book field).

## Codex content review (2026-10-12): findings and what was done (all checked against read.txt / tg.txt)
1. Panel 64 + deep-judge talk: "had to use force" -> "used violence" (pp. 179-180). Fixed.
2. qa-4: facts first, gunfire inference kept as "might" with the TG's "after their first surprise". Fixed.
3. qa-10: "rowed out at midnight" -> "reached the ship about midnight". Fixed.
4. qa-8 "before dark" restored; panel 36 prompt "Night, with very little light" (they returned hours after dark, p. 172). Fixed.
5. qa-3 model/checklist: Crusoe's own rescue was not near; reworded. Fixed.
6. qa-12 model "For the prisoners still being held"; mc-20 and deep-judge say "the remaining prisoners". Fixed.
7. Panel 51 pg 176-177; panel 21 pg 167-168. Fixed.
8. Panel 9: one of the two guards calls the rest to help launch the boat (p. 163); picture shows a group, no exact count. Fixed.
9. Panel 16 bubble -> "We must keep those two from escaping." (p. 167). Fixed.
10. Panel 50 "they will never change" -> "they refuse to change their bad ways" (word box p. 176). Fixed.
11. Narrator viewpoint restored: panel 12 "seem to be out of sight"; panel 54 "Spaniards he expects to come back"; panel 59 "He feels like a perfect stranger, as if no one had ever known him"; qa-11 checklist "Crusoe looked upon the captain as...". Fixed.
12. Panel 59: book field now includes "Friday accompanied me on all these ramblings and proved a faithful servant on all occasions."; caption: "Friday travels with him; Crusoe calls him his 'faithful servant.'"; the prompt no longer says "alone". PARTLY rejected: Friday is not added to the Yorkshire picture, because the book never says what Friday wore in England and any clothing would be invented.
13. Panel 41 caption "to their last drop of blood" -> "for the rest of their lives" (book wording kept in the book field). Fixed.
14. Today banks regrouped (see Fill-ins). Fixed.
15. Book part 2 cross-fits recorded; the bank note now says only the book's word is right. Fixed (record + framing; the book sentences themselves are not changed).
16. Bank notes and titles corrected. Fixed.
17. Checklists: extra points marked "Also good:" (qa-2 Crusoe's reply, qa-7 tears, qa-13 the exact date, qa-14 the nephews); qa-14 now requires "given up for dead". Fixed.
18. mc-10 and mc-11 now say when ("After the first group of mutineers was captured", "the first step in Crusoe's plan to trap the men on the ship"). Fixed.
19. Option shapes: mc-6, mc-18, mc-22, mc-24 wrong options now as long and concrete as the right one; mc-23 asks "About how many years" with 28 / 35 / 23 / 10 (23 accepted as a num| distractor). Fixed.
20. mate, uninhabited cards added; ambush card adds the book's meaning. Fixed.
21. Quick path: panels 52 (liberty) and 54 (letter and supplies) are now core instead of 14 and 22 (still 16). Fixed.
22. Aside: one clarifying chapter-fact sentence inserted. Fixed.
23. Prompts 41 and 45: "Morning", "At dawn", "Golden early light" removed (also from panel 45's alt text). Fixed.
24. Prompts 38-39 now by the creek (p. 173); prompt 42 no longer puts a cave on the shore. Fixed.
25. Prompts 58-60, 63: no invented harbor buildings, stone house, Lisbon room or shore shelters; panel 60 is a distant view of Lisbon with Crusoe's thought (the book does not say how he "inquired"); panel 63 caption "During that voyage". Fixed.
26. Prompts 1 (straw bed), 3 (three masts), 8 (tree), 26 (hatchet and stone) trimmed. Fixed.
27. Counts: prompt 5 eleven men (eight seamen, three prisoners); prompt 30 exactly four prisoners (3 + 3 surrendered, 2 kept, pp. 167-170); prompt 42 boats of five and seven (p. 174: passenger + four; captain, mate + five); prompt 64 five women and about twenty children. Fixed.
28. Panel 44: "orders seven guns fired" (caption, qa-10); prompt no longer a row of seven cannon; "Friday" -> FRIDAY token. Fixed.
29. Bubbles note: panel 40 marked as a shortened adaptation. Fixed.

## Picture-review lessons (coordinator, 2026-10-12)
- Crusoe's age in every prompt is "about fifty ... beard streaked with gray" (coordinator's change; 28 years on the island, p. 177), a deliberate exception to the brief's "thirties".
- Panel 31: "fire their pistols straight up into the sky" -> "fire their pistols all at once" (the book gives no direction, p. 170).
- Panel 63: the invented "simple shelters of a little settlement" removed (the book says only "the colony", p. 179).

## Final whole-unit review (2026-10-13)
- `fill-l4e2-9` (volley) moved from bank "today2" to bank "today", so "volley" and "ambush" are no longer in the same bank: in the TG subway sentence (`fill-l4e2-14`, key "ambush") a "volley" could also surprise the passengers. Bank notes now say "Eight sentences" / "Four more sentences".
