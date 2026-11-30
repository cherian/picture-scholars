# Chapter 7: every change made to Teacher's Guide material (durable record; review.txt is rewritten by every align.py run)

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
