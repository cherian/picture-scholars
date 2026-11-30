# Chapter 13 raw image review

Status: PASS. All 40 images accepted after individual raw inspection and border checks. Six first-attempt defects were corrected and accepted in one parent-run replacement batch. No accepted PNG was overwritten.

Scope: inspect every raw candidate against the full Reader, its panel `book` sentence and final `scenes.tsv`. Parent owns generation, pilot acceptance, fresh content reviews after prompt fixes, ready gate and commit. This reviewer uses `images.py` for accept/redo, preserves every accepted PNG, and does not generate pictures.

## Source and review preparation

- Reread the complete Reader, printed pp.161–176 / PDF pp.175–190, beginning with King Harry keeping his word and ending with Middle’s oath of loyalty.
- Reread all 40 final scene prompts, the panel plan and frozen character registry. No content finding needs a parent decision.
- `codex-review.py check .../ch13-tinker`: exit 0, **REVIEW OK**. Current full review has zero findings, reviewed at `2026-11-08T21:34:37`.
- Current reviewed fingerprint: `e3bdbe4d640afd9bd9414e83e99ae92b5fa68b92adb900c41003853cc8052345`.
- `images.py status .../ch13-tinker`: `queued=40 (of 40)`. No generation, ready, or commit action was run.

## Shared visual criteria

- Correct named roles, distinct canonical identities, and exact people counts when specified. Little John is much taller and broader, fair-haired and fair-bearded; Will has long fair hair, no beard and scarlet clothes. Robin is young, brown-haired and clean-shaven. Middle is brawny, broad-faced and brown-haired; the host is stout and aproned.
- Robin leaves London in scarlet tournament attire at panel 01. On the hot road he wears green, carries his light cloak over his arm, and has only a light sword rather than a bow or quiver.
- Middle keeps his leather coat, bag and tools until panel 27. After surrendering them at the inn he has a plain work tunic and crabtree staff. Their later retrieval is only proposed, never shown.
- Warrants have no legible text. The closed pouch hides the warrant before the theft. Other stolen belongings are not shown before restitution. Gold coins are ordinary objects, with no magical transformation.
- Adult inn scenes remain plain and non-celebratory. Fighting shows spacing or weapons meeting, never bodily contact or injury. Check one sword per swordsman and no extra hilt in a drawn sword’s scabbard.
- Full bleed on all edges, no painted frame, white margin, lettering, labels, floating objects, gore, bruises, wounds or cruel restraint. Check border-tool flags by eye; natural door, shutter or tree edges are not frames.
- Review raw art before bubble placement. Record actual face/action positions for the later 1280/740 layout pass. Findings receive likelihood 1–5 and impact 1–5; defer only when L≤2 and I≤3, with the reason recorded. Queue actual defects with precise `images.py redo --fix` instructions; never overwrite an accepted image.

## Per-panel checklist

| Panel | Required visual evidence | Review state |
|---|---|---|
| 01-king-keeps-word | Two people only: Robin in scarlet tournament clothes and black feathered cap, sorrowful Marian in blue; London palace doorway. | Accepted by parent |
| 02-new-orders | King Henry alone, dark velvet/gold facings and white plume; commands without a present Sheriff or written order. | Accepted, attempt 1 |
| 03-fruitless-search | Sheriff with a few front soldiers, searching woods; no visible outlaws or discovered hiding-place; no literal 300-person requirement. | Accepted, attempt 1 |
| 04-daughters-grudge | Sheriff’s daughter alone, thoughtful and angry; no golden arrow in her possession and no flashback. | Accepted, attempt 1 |
| 05-tricks-for-tricks | Daughter on right explaining; weary seated Sheriff on left; exactly two people. | Accepted, attempt 1 |
| 06-bragging-tinker | Middle alone repairs a metal pot with a hand hammer in Mansion House kitchen; broad face, brown hair, leather coat; no hot metal or fire. | Accepted, attempt 1 |
| 07-warrant-for-middle | Daughter hands a blank rolled warrant to proud Middle; exactly two; warrant is not a lettered poster. | Accepted, attempt 1 |
| 08-proud-departure | Middle alone on dusty road with leather coat, tool bag, pouch and one wooden crabtree staff; no other traveler or building. | Accepted, attempt 1 |
| 09-noon-at-inn | Middle alone dozing safely at inn table after meal; plate, plain cup, safely leaning staff; no active drinking. | Accepted, attempt 1 |
| 10-innkeepers-doubt | Middle stands offended; stout innkeeper and one adult cattle driver; exactly three, no cattle or extra customer. | Accepted, attempt 1 |
| 11-bold-farewell | Middle stands proudly left, host right, coins as first bill payment; leather coat, staff and bag/tools remain. | Accepted, attempt 1 |
| 12-merry-stranger | Robin left with light cloak over arm, brown curling hair, only a light sheathed sword; Middle right with coat/staff/pouch/tools; no bow or arrows. | Accepted, attempt 1 |
| 13-special-commission | Middle right boasts with hand at closed pouch; Robin left listens; warrant hidden, no visible writing; cloak carried. | Accepted, attempt 1 |
| 14-warrant-kept-hidden | Robin left requests warrant; Middle right guards closed pouch, staff clear; no shown warrant; cloak carried, sword only. | Accepted, attempt 1 |
| 15-invitation-back | Two walk back on dusty road; Robin gestures toward bend, cloak over arm; Middle retains coat/staff/bag; no inn visible. | Accepted, attempt 1 |
| 16-expensive-wine | Exactly three adults: Robin left, Middle right, host serving plain cups; no toast or drinking; Middle coat/pouch intact. | Accepted, attempt 1 |
| 17-talk-and-cups | Robin talks, Middle drowsy beside empty cups; two only, cloak set beside Robin and sword sheathed; no celebratory pose. | Accepted, attempt 1 |
| 18-middle-asleep | Middle safely asleep seated at table, closed belt pouch visible; Robin watches; no fall, spill or injury. | Accepted, attempt 2 |
| 19-stolen-warrant | Robin removes folded blank parchment from sleeping Middle’s open belt pouch; exactly two, coat intact, no other stolen goods displayed. | Accepted, attempt 1 |
| 20-bill-for-middle | Robin speaks quietly to innkeeper near door, Middle asleep behind; exactly three; no written bill. | Accepted, attempt 1 |
| 21-behind-shutter | Robin alone outside, partly hidden behind open shutter, cloak over arm and sword sheathed; no one visible through window. | Accepted, attempt 1 |
| 22-empty-place | Middle wakes alone at table and looks toward empty place; plain cups/staff remain and leather coat still worn. | Accepted, attempt 1 |
| 23-opened-pouch | Middle left peers into opened pouch; impatient host right; two only, pouch contents hidden and weapons lowered. | Accepted, attempt 1 |
| 24-list-of-losses | Middle counts on fingers to innkeeper; no recovered items, labeled inventory, floating objects or extra person. | Accepted, attempt 1 |
| 25-name-revealed | Host right reveals Robin’s identity; Middle left astonished; exactly two and Robin remains hidden outside. | Accepted, attempt 1 |
| 26-ten-shillings | Host right seeks payment with empty hand; discouraged Middle left has empty palms; no coin payment or written bill. | Accepted, attempt 1 |
| 27-coat-and-tools | Middle now in plain tunic hands removed leather coat to host; bag/hammer left with host; staff retained, tools absent from Middle’s body. | Accepted, attempt 2 |
| 28-caught-up | Robin left turns toward angry Middle right; Middle plain tunic/staff only, no leather coat/bag/hammer; Robin sword sheathed and cloak carried. | Accepted, attempt 1 |
| 29-first-blows | Middle staff raised safely clear of Robin; Robin dodges and starts drawing one sword, cloak at road edge; before contact, no injury. | Accepted, attempt 1 |
| 30-steel-and-wood | Robin sword and Middle wooden staff meet away from bodies; exactly two, no sparks, broken weapons, duplicate sword/hilt or injuries. | Accepted, attempt 2 |
| 31-hardened-staff | Close wooden crabtree staff remains unbroken against steel sword, not metal; only Robin/Middle, no workshop/fire flashback; Middle coat/tools absent. | Accepted, attempt 2 |
| 32-long-reach | Staff reaches across gap while shorter sword cannot reach Middle; two only, defensive spacing and no body strike. | Accepted, attempt 1 |
| 33-three-horn-blasts | Robin blows one horn with sword safely lowered in other hand; Middle pauses with staff clear; no contact, extra horns or musical symbols. | Accepted, attempt 2 |
| 34-help-arrives | Exactly four: Robin sits left to breathe; Little John and Will calmly contain Middle, staff on ground; no rope/painful restraint or visible extra yeomen. | Accepted, attempt 2 |
| 35-another-challenge | Exactly four: John/Will eager, Middle between them, Robin seated stopping more fighting; weapons safely lowered/sheathed, no returned coat/tools. | Accepted, attempt 1 |
| 36-good-quarrel | Seated Robin candidly explains to John, Will and Middle; four only, listeners soften; no fighting, gold or magic yet. | Accepted, attempt 1 |
| 37-returned-belongings | Robin returns small belongings and ordinary gold-colored coins to Middle; bread/solder/twine/keys naturally grouped; no glowing magic or coat/tools. | Accepted, attempt 1 |
| 38-offered-hand | Robin left and Middle right shake hands warmly; Middle holds returned pouch, still plain tunic and no recovered coat/tool bag. | Accepted, attempt 1 |
| 39-useful-tinker | Middle explains skills to Robin, John and Will; exactly four, no new workshop/tools and no restored leather coat. | Accepted, attempt 1 |
| 40-oath-and-welcome | Exactly four welcome Middle; Will shakes his hand, Robin/John smile; coat/bag remain at inn, no invented retrieval trip; safe weapons. | Accepted, attempt 1 |

## Candidate decisions

| Panel | Attempt | Decision | Evidence and reason | Finding rating |
|---|---|---|---|---|
| 01-king-keeps-word | 1 | Accepted by parent | Parent raw/border/1280/740/390 PASS. Reviewer also viewed the raw image: exactly Robin in scarlet and sorrowful Marian in blue at the palace doorway; accepted hash preserved. | None |
| 02-new-orders | 1 | Accepted | Viewed individually: King Henry alone in dark velvet/gold with white plume, commanding raised hand; no Sheriff, writing or extra figure. Full bleed, border scan ok. | None |
| 03-fruitless-search | 1 | Accepted | Viewed individually: Sheriff leads four soldiers searching leafy woods; puzzled expressions, no outlaw, hiding-place or building. One expedition cropped as planned. Border ok. | None |
| 04-daughters-grudge | 1 | Accepted | Viewed individually: Daughter alone in Mansion House, dark hair and thoughtful frown; no golden arrow, Robin or flashback. Border ok. | None |
| 05-tricks-for-tricks | 1 | Accepted | Viewed individually: Exactly daughter standing right explaining and worried Sheriff seated left. Correct identities and gestures, no extra people. Border ok. | None |
| 06-bragging-tinker | 1 | Accepted | Viewed individually: Middle alone, broad-faced and brown-haired in worn leather coat, boasts while hammering metal pot in kitchen; no fire or molten metal. Border ok. | None |
| 07-warrant-for-middle | 1 | Accepted | Viewed individually: Exactly daughter left hands blank rolled parchment to proud Middle right; same broad identity, leather coat, one wooden staff, no lettering. Border ok. | None |
| 08-proud-departure | 1 | Accepted | Viewed individually: Middle alone strides along dusty wooded road with leather coat, tool bag, pouch and wooden staff clear of body; no building/traveler. Border ok. | None |
| 09-noon-at-inn | 1 | Accepted | Viewed individually: Middle alone dozes safely seated after a meal, with plate, cup and leaning wooden staff. Leather coat intact; no drinking pose. Border ok. | None |
| 10-innkeepers-doubt | 1 | Accepted | Viewed individually: Exactly three adults: Middle stands offended left, plain-clothed cattle driver center, stout aproned host speaks right. No cattle or extra customers. Border ok. | None |
| 11-bold-farewell | 1 | Accepted | Viewed individually: Exactly Middle left speaking proudly and host right, first reckoning coins on table. Coat, staff, tool bag and hammer intact. Border ok. | None |
| 12-merry-stranger | 1 | Accepted | Viewed individually: Exactly Robin left and Middle right greet on wooded road. Robin carries folded light cloak and only a sheathed sword; Middle retains coat, bag, tools, pouch and staff. Border ok. | None |
| 13-special-commission | 1 | Accepted | Viewed individually: Middle boasts with hand over closed pouch, Robin listens amused. Warrant hidden, cloak over Robin’s arm, no bow/quiver or extra people. Border ok. | None |
| 14-warrant-kept-hidden | 1 | Accepted | Viewed individually: Robin requests with open hand; Middle guards closed pouch and keeps staff clear. No warrant shown; two people, coat/cloak continuity intact. Border ok. | None |
| 15-invitation-back | 1 | Accepted | Viewed individually: Exactly two walk along dusty road; Robin left gestures toward bend, cloak carried and only sword at side. Middle retains coat, bag and staff, no building. Border ok. | None |
| 16-expensive-wine | 1 | Accepted | Viewed individually: Exactly three adults: Robin seated left, host serves two plain cups center, Middle seated right. No toast/drinking, coat/pouch intact, Robin cloak over arm and sword sheathed. Border ok. | None |
| 17-talk-and-cups | 1 | Accepted | Viewed individually: Robin talks at left while Middle is drowsy at right beside several plain cups; exactly two, sword sheathed and folded cloak beside Robin, no active drinking. Border ok. | None |
| 18-middle-asleep | 1 | Redo queued | Viewed individually: sleeping posture, closed pouch, roles and count are correct, but arrows visibly rise from a quiver behind Robin. Reader p.165 says he is armed only with a light sword. Requested complete removal of bow, arrows and quiver while preserving the scene. Border ok. | L5 / I3 |
| 18-middle-asleep | 2 | Accepted | Replacement viewed individually: Robin has only his sheathed sword, with no bow, quiver or arrows anywhere. Correct sleeping Middle, closed belt pouch, leather coat, two adults and one foreground tankard. Border ok. | L5 / I3 original defect resolved |
| 19-stolen-warrant | 1 | Accepted | Viewed individually: Robin removes folded blank parchment from Middle’s opened belt pouch while Middle sleeps in his leather coat. Exactly two, no other stolen goods or bow/quiver, sword sheathed. Border ok. | None |
| 20-bill-for-middle | 1 | Accepted | Viewed individually: Robin quietly speaks to stout aproned host near doorway; Middle remains asleep in background. Exactly three, no written bill or extra weapon. Border ok. | None |
| 21-behind-shutter | 1 | Accepted | Viewed individually: Robin alone waits partly hidden behind wooden shutter outside inn; cloak over arm and sword sheathed. Pictorial boar sign has no lettering, no one inside visible. Border ok. | None |
| 22-empty-place | 1 | Accepted | Viewed individually: Middle alone wakes and looks toward empty opposite bench, with plain cups and leaning staff; leather coat intact. No extra person. Border ok. | None |
| 23-opened-pouch | 1 | Accepted | Viewed individually: Middle left peers into opened pouch in shock, impatient host right; exactly two, contents hidden, coat intact and staff safely leaning. Border ok. | None |
| 24-list-of-losses | 1 | Accepted | Viewed individually: Middle counts on fingers before host, empty-looking open pouch on table; no displayed stolen goods, text or floating inventory. Two people only. Border ok. | None |
| 25-name-revealed | 1 | Accepted | Viewed individually: Host right explains with open hand while Middle left stares in astonishment; Robin absent and coat/staff continuity intact. Exactly two. Border ok. | None |
| 26-ten-shillings | 1 | Accepted | Viewed individually: host right extends empty hand while discouraged Middle left shows empty palms. No coins or written bill; exactly two, coat/bag present. Border ok. | None |
| 27-coat-and-tools | 1 | Redo queued | Viewed individually: coat handoff, tool bag, hammer, tunic and staff are correct, but Middle smiles broadly. Reader171–172 describes lost temper and a black mood, and caption says Furious. Requested a visibly angry unsmiling Middle and stern businesslike host while preserving all props. Border ok. | L5 / I2 |
| 27-coat-and-tools | 2 | Accepted | Replacement viewed individually: Middle now frowns angrily and hands his removed coat to stern host. Correct plain tunic, tool bag and hammer on host’s table, retained staff; exactly two. Middle is now right, noted for thought-bubble layout. Border ok. | L5 / I2 original defect resolved |
| 28-caught-up | 1 | Accepted | Viewed individually: Robin left turns with surprise, cloak over arm and sword sheathed; angry Middle right has only plain tunic and staff, no leather coat, tool bag or hammer. Two people, border ok. | None |
| 29-first-blows | 1 | Accepted | Viewed individually: Middle advances with staff raised clear of Robin; Robin steps away drawing his single sword, cloak on road edge. Plain tunic/no tools correct, no contact or injury. Border ok. | None |
| 30-steel-and-wood | 1 | Redo queued | Viewed individually: correct crossed sword/staff and safe spacing, but Robin also has a complete second sword hilt in his belt scabbard. Requested one drawn sword and visibly empty scabbard. Border ok. | L5 / I3 |
| 30-steel-and-wood | 2 | Accepted | Replacement viewed individually: Robin holds one drawn sword, and his scabbard is plainly empty. Single steel blade crosses unbroken wooden staff safely away from both bodies; Middle has plain tunic and no coat/tools. Border ok. | L5 / I3 original defect resolved |
| 31-hardened-staff | 1 | Redo queued | Viewed individually: image incorrectly shows a friendly handshake with idle staff, omitting the ongoing contest and tough wood meeting the blade. Requested a close view of unbroken wooden staff crossing Robin’s single sword, no handshake/reconciliation. Border ok. | L5 / I3 |
| 31-hardened-staff | 2 | Accepted | Replacement viewed individually: Correct contest close view: visibly wooden unbroken staff crosses Robin’s single sword. Robin surprised, Middle determined; no handshake, extra weapon or body contact, empty scabbard. Border ok. | L5 / I3 original defect resolved |
| 32-long-reach | 1 | Accepted | Viewed individually: Middle’s long wooden staff spans the gap while Robin’s single shorter sword cannot reach him. Safe defensive distance, plain tunic, no body contact or injury. Border ok. | None |
| 33-three-horn-blasts | 1 | Redo queued | Viewed individually: Robin correctly blows one horn and lowers one sword, but has visible quiver/arrows contrary to Reader165; Middle also smiles warmly before reconciliation. Requested no bow/quiver/arrows and a tense suspicious unsmiling Middle, preserving horn action and spacing. Border ok. | L5 / I3 quiver; L4 / I2 expression |
| 33-three-horn-blasts | 2 | Accepted | Replacement viewed individually: Robin blows one horn with one sword safely lowered; no bow, quiver or arrows. Middle frowns tensely with staff clear, wearing only plain tunic. Exactly two, border ok. | L5 / I3 quiver and L4 / I2 expression resolved |
| 34-help-arrives | 1 | Redo queued | Viewed individually: correct four identities and seated Robin, but Middle freely holds his staff and chats while John folds his arms and Will stands hands-on-hips. This omits the Reader’s immediate seizure. Requested calm open-hand containment at upper arms and staff on ground, no painful restraint. Border ok. | L5 / I3 |
| 34-help-arrives | 2 | Accepted | Replacement viewed individually: exactly Robin seated left, larger fair-bearded John and scarlet-clothed Will gently stop Middle with open hands at upper arms. Middle tense, staff flat on road, no coat/tools, pain or injury. Border ok. | L5 / I3 original defect resolved |
| 35-another-challenge | 1 | Accepted | Viewed individually: exactly John, scarlet-clothed Will, Middle in plain tunic, and seated Robin. Will gestures eagerly and Robin raises a stopping hand; weapons safely sheathed/lowered, no coat/tools. Border ok. | None |
| 36-good-quarrel | 1 | Accepted | Viewed individually: seated Robin candidly explains with open hand to John, Will and Middle; identities clear, expressions soften, no money, magic or fighting. Four people, no coat/tools, border ok. | None |
| 37-returned-belongings | 1 | Accepted; minor detail deferred | Viewed individually: exactly Robin returns a coin pouch and naturally held bread, solder, twine and keys to Middle in plain tunic. No glow/magic or returned coat/tools. Only two keys are fully visible, and Robin’s hand prevents determining the full group count; exact six-key count remains in text, so deferred. Border ok. | L2 / I2, deferred visibility of full key count |
| 38-offered-hand | 1 | Accepted | Viewed individually: exactly Robin left and Middle right shake hands warmly; returned pouch in Middle’s free hand, wooden staff present, no returned coat or tool bag. Sword sheathed, border ok. | None |
| 39-useful-tinker | 1 | Accepted | Viewed individually: Middle explains with open hand to Robin, taller fair-bearded John, and scarlet-clothed Will. Exactly four, plain tunic and staff, no tool bag/coat/workshop. Friendly interest, border ok. | None |
| 40-oath-and-welcome | 1 | Accepted | Viewed individually: exactly Robin, Will, Middle and larger fair-bearded John; Will shakes Middle’s hand, Robin/John smile. Middle has no coat/tools, all weapons safe. Parent independently viewed raw and agrees; cover candidate. Border ok. | None |

## Commands and batch summaries

Review complete. All 40 images are accepted. Source/content/PNG baseline captured, bubble-only layout completed, every final panel inspected at 1280 and 740, and build-page, browser QA, study, alignment, Q&A and current-review checks passed. Parent independently inspected all final composites and retains ready/commit ownership. See `layout-review.md` for final layout evidence.

One preparation log-write attempt failed with a Python SyntaxError before any file write. Corrected by writing this document with apply_patch; no content, asset or lifecycle effect.

Batch 1 started by parent (session86578; logs/images-batch1.log). Pilot01 accepted first try by parent: raw/border/1280/740/390 PASS. Parent moved only pilot thought-bubble x53 to3 in layout-fixes.json; reviewed content fingerprint unchanged. Accepted pilot hash recorded in accepted-before-review.json.


`images.py borders`: 02 ok. `images.py accept ... 02-new-orders`: exit 0.

`images.py borders`: 03–05 all ok. Accepted 03,04,05 via lifecycle, exit 0.

`images.py borders`: 06–08 all ok. Accepted 06,07,08 via lifecycle, exit 0.

`images.py borders`: 09–11 all ok. Accepted 09,10,11 via lifecycle, exit 0.

`images.py borders`: 12–14 all ok. Accepted 12,13,14 via lifecycle, exit 0.

`images.py borders`: 15–16 all ok. Accepted 15,16 via lifecycle, exit 0.

`images.py borders`: 17–18 ok. Accepted 17 and queued 18 via `redo --fix` for unsupported quiver/arrows; both exit 0. Original rejected candidate archived by lifecycle.

`images.py borders`: 19 ok. Accepted 19 via lifecycle, exit 0. Saved 18 accepted PNG hashes before any parent redo generation.

`images.py borders`: 20–22 all ok. Accepted 20,21,22 via lifecycle, exit 0.

`images.py borders`: 23–25 all ok. Accepted 23,24,25 via lifecycle, exit 0.

`images.py borders`: 26–28 all ok. Accepted 26,28; queued 27 via `redo --fix` for incorrect happy expression. All exit 0; rejected original archived by lifecycle.

`images.py borders`: 29–31 all ok. Accepted 29; queued 30 for duplicate sword hilt and 31 for incorrect handshake scene. All lifecycle calls exit 0; rejected originals archived.

`images.py borders`: 32–33 ok. Accepted 32; queued 33 to remove unsupported quiver/arrows and premature friendly expression. All lifecycle calls exit 0.

`images.py borders`: 34–36 all ok. Accepted 35,36; queued 34 for missing capture action and incorrect staff possession. All lifecycle calls exit 0.

`images.py borders`: 37,39 ok. Accepted both via lifecycle, exit 0. P37 partial key visibility deferred at L2/I2 under user threshold.

`images.py borders`: 38,40 ok. Accepted both via lifecycle, exit 0. Parent generation session86578 completed exit 0.

Batch 1 complete: **34 accepted, six redos (18,27,30,31,33,34)**. No candidates, queued first attempts or generating entries remain. All 40 pictures inspected (pilot by parent and viewed again for reference). No accepted picture overwritten. P37 partial key visibility is the only deferred point (L2/I2). Accepted hashes verified against the earlier 18-image baseline and saved in accepted-before-redo.json for parent replacement generation.

Parent replacement batch1 started with Codex streams3 (session46312, logs/images-redo1.log). Before inspecting replacements, verified all 34 accepted PNG hashes unchanged. Fresh parent full review round7 has zero findings; current `codex-review.py check` returns REVIEW OK at fingerprint `77b595ccd4a296143878a38dfb4bc9226dfed4ec7ee8c929902425c27842e2cb`. Parent corrected P5 page/caption, P14 conditional wording, P24 crust-of-bread bubble and P28 sequence/surprised caption; reviewer reread these final fields without editing them.

Redo batch1: replacement18 viewed individually, border ok, accepted via lifecycle exit 0.

Redo batch1: replacements27,30,31 viewed individually, all borders ok, all accepted via lifecycle exit 0.

Redo batch1 complete: replacements33,34 individually inspected, borders ok, accepted via lifecycle exit 0. All **40 accepted**, six total redos, no remaining candidate/queued/generating/redo states. Parent generation session46312 completed exit0. All 34 first-pass accepted PNG hashes remain identical. P37 partial visibility of the exact key count remains deferred at L2/I2. Cover: 40-oath-and-welcome.

Parent independently viewed replacement33/34 and confirmed PASS: P33 has one horn, one lowered sword, no archery gear and a tense Middle; P34 has exactly four people, seated Robin, gentle containment by John/Will and the staff on the ground. Parent also inspected all 20 final composite sheets and confirmed PASS. Final layout integrity preserves all 40 accepted PNG hashes and the reviewed content fingerprint `77b595ccd4a296143878a38dfb4bc9226dfed4ec7ee8c929902425c27842e2cb`.
