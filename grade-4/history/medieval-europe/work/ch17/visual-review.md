# Chapter 17 visual review

## Candidate inspection

- 01: Accepted. Exactly Henry II and a young John, no crown on child, no extra people, no text, no border. Border detector top-line flag is the continuous room’s timber ceiling beam, not a panel frame. Seated posture is consistent with the Reader, which specifies no posture.

Pilot layout: viewed panel 1 at 1280, 740, and 390 pixels. Bubble clears both faces at desktop widths; phone script and source quotation are readable. The initial allow-missing build is only for this pilot and will be replaced with a full build after acceptance.
- 03 first candidate: Rejected, likelihood 5/5 and impact 3/5. Young John incorrectly wears a circlet before becoming king. Recorded a focused no-headwear redo through images.py; original archived. Detector top-line flag was a ceiling beam, not a frame.
- 02 first candidate: Rejected, likelihood 5/5 and impact 3/5. The young landless John incorrectly wears a circlet. Focused no-headwear redo recorded; original archived.
- 04 first candidate: Rejected, likelihood 4/5 and impact 2/5. The picture invents a herb lesson, while the Reader only says John was raised in a monastery. Requested an empty-handed boy and monk without instructional props; original archived.
- 05: Accepted. Exactly one adult John seated on the throne with crown after accession, no text or additional figures. Detector flags are ceiling timbers and natural stone edge.
- 06: Accepted. One thoughtful John beside a closed plain book; no extra text or invented event. Detector top-line flag is a ceiling timber.
- 07: Accepted. Exactly a French king and two mail-clad soldiers in an open field; sheathed weapons, no combat, text, flags or added buildings.
- 08: Accepted. Exactly John on open land; no battle, people, buildings or map.
- 09: Accepted. Exactly John and one displeased noble with a plain money pouch; no text or extra figures. Border flag is the table edge.
- 10: Accepted. Exactly one unharmed adult prisoner and one mail-clad guard, no child, bonds, torture, gore or extra figures. Border flag is the ceiling timber.
- 11: Accepted. One merchant and one noble together, concerned expressions and empty hands. No text or extra figures.
- 12: Accepted. One dissatisfied King John, no invented face-to-face meeting with the pope. Detector top-line flag is a ceiling beam.
- 13: Accepted. Exactly one seated pope with bare head, ivory robe and red mantle, no royal crown, writing or extra people.
- 15: Accepted. Exactly one priest outside the closed church, empty hands, no funeral, body or invented crowd.
- 16: Accepted. One seated, reluctant John; no invented kneeling ceremony, face-to-face pope or text.
- 14: Accepted. A single closed stone church with zero people and zero animals; no notice, lettering, extra buildings or border.
- 17: Accepted. Exactly two barons and one town merchant, serious discussion, no extra figures or writing. Border flags are ceiling timbers and table edge.
- 19: Accepted. Single blank unrolled parchment, zero people, no seal or pen; border flags are ceiling beam and table edge.
- 18: Accepted. Exactly two barons and one merchant considering one blank parchment; no John, seal, writing or extra people. Border flag is a table edge.
- 20: Accepted. Exactly one noble, one freeman and one priest beside blank parchment; no king or extra people. Detector top-line flag is ceiling timber.
- 21: Accepted. Exactly two barons in mail with sheathed swords on open land; no fighting, text, extra soldiers or buildings.
- 22: Accepted. Exactly one reluctant John opposite two barons in an open meadow, no kneeling, fighting, documents, map or extra figures.
- 23: Accepted after full-size inspection. John personally presses a seal stamp onto visible red wax at the parchment edge; his other hand steadies the blank parchment. Exactly two standing barons watch him in an open meadow. No quill, writing gesture, letters, map, river, buildings or extra people.
- 24: Accepted after full-size inspection. One scribe holds a quill to one of two blank sheets, with no visible lettering or printing press. This is copying by hand, not John sealing. Detector top-line flag is ceiling timber.
- 25: Accepted. One messenger carries a rolled parchment along a country path; no map, text, buildings, other people or animals. Landscape detail is not identified or tested as geography.
- Root independently inspected the full-size panel 23 sealing image and confirmed its roles, wax seal, count, meadow and lack of writing action.
- 26: Accepted. Empty throne with crown, zero people; symbolic absence only, no body, funeral or gore. Detector flag is ceiling timber.
- 27: Accepted. Three blank parchment drafts symbolize several versions; no text, dates, people or seals. The illustration does not teach an exact historical version count. Border flags are ceiling, table and shelf edges.
- 28: Accepted. One clean-shaven young Henry III with blank parchment, no John, writing or invented ceremony. Border flag is ceiling timber.
- 29: Accepted. Rolled parchment and closed unmarked book, zero people; no invented law text, dates or modern legal symbols. Border flag is ceiling timber.
- 30: Accepted. One thoughtful John beside blank parchment; no court trial, signing action, writing or extra people.
- 31: Accepted. A rolled blank parchment stored on a wooden shelf, zero people, no labels or dates. Detector flag is ceiling timber.
- 32: Accepted. A still life of blank medieval parchment with wax seal, zero people, no American symbols or later historical scene. Quill rests unused in an inkpot; nobody is signing. Detector flags are natural room/table edges.
- 33: Accepted. Exactly John and two barons in a meadow, with blank sealed parchment on the table. No voting, modern symbols, maps, buildings, text or extra people.

Original batch completed with exit 0: 33 originals inspected, 30 accepted, 3 focused redo requests. All border-detector flags were reviewed and traced to depicted timber, furniture or stone edges rather than actual picture frames; no deframing was needed.

## Replacement inspection

- 02 replacement: Accepted. John is visibly bareheaded beside a plain chair. Crown error removed; exactly one person, no writing or border. Detector flag is ceiling timber.
- 03 replacement: Accepted. John stands bareheaded beside the empty throne; no premature kingly crown or seated accession pose. No text or extra people. Detector flag is ceiling timber.
- 04 replacement: Accepted. Exactly a young John and a monk, both empty-handed. No herb lesson or other instructional props; no crown, text or extra people. Detector flag is ceiling timber.

Replacement batch completed with exit 0. All 33 required images are now accepted. Three first-round candidates are archived in rejected/. No accepted image was overwritten outside images.py. No deframe operations were necessary.

## Finished composites and interaction sign-off

Viewed every finished panel at both 1280 and 740 pixels (all nine contact sheets at each width). Captions are readable, faces and important actions remain visible, and there are no accidental border strips or AI lettering.

- Panel 21 layout finding: the initial caption covered the tops of both barons' heads, likelihood 5/5 and impact 2/5. Moved the bubble from y=5 to y=1 in build_data.py and regenerated the page. Rechecked c21-1280.png and c21-740.png: heads now clear.
- Panel 30 layout finding: the initial caption touched John's hair at 740 pixels, likelihood 5/5 and impact 2/5. Moved only its bubble from y=5 to y=2. Rechecked c30-1280.png and c30-740.png: head now clears the bubble at both widths.
- Panel 23 sealing composites retain the accepted layout. Both this agent and root checked that John personally presses the wax seal, the two standing barons remain visible, and the caption obscures neither faces nor the action. No signature, quill in John's hand, or map.

Regenerated all final composites after these two layout-only edits. Files are composites/c01-1280.png through c33-1280.png and the corresponding -740.png files; contact sheets are sheet-1280-1.png through -9.png and sheet-740-1.png through -9.png.

Final source and browser checks all exited 0: align.py (zero exceptions), qa-check.py (4 Q&A items / 13 evidence sentences), qa.js (light and dark at 1280, 740, 660, and 390), and study.js (answers, games, fill-ins, saved Q&A/deep answers, badge, navigation, keyboard, blocked storage, and 200% reflow). Logs: final-align.log, final-qa-check.log, final-qa.log, final-study.log.

An additional 390-pixel / 200% zoom inspection measured every word-bank button and every blank filled with a longest word: scrollWidth equals clientWidth for all buttons, and the page has no horizontal overflow. Viewed fill-200.png; words fit. That diagnostic screenshot uses the same dummy longest word in every blank to test space, not to show correct answers. Results: fill-200.log, exit 0.

No outstanding visual findings. No quota or authentication errors. Content review after final picfix: root reported zero findings and REVIEW OK. Ready status, navigation integration, unit review, and chapter commit belong to root.
