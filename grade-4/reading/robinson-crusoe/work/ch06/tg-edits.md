# Chapter 6: Teacher’s Guide adaptations and author decisions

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
