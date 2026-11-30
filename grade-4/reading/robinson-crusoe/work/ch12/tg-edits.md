# Chapter 12: every change made to Teacher's Guide material (durable record; review.txt is rewritten by every align.py run)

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
