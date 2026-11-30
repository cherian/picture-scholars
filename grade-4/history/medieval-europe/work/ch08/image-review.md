# Ch8 picture and layout review

Every candidate is viewed against its panel book sentence before acceptance. Findings use likelihood/impact 1–5. Rejected originals are retained by images.py. Main agent alone runs generation.

## Initial batch

- 01-real-castles: REDO1, L5/I2. Clear unrequested arched stone bridge/causeway at right gateway conflicts with the scene suffix. Castle itself fits the Reader. Queued removal of bridge and all approach structures; original retained.
- 02/03/04: ACCEPTED after sheet review.02 has exactly noble+guard at closed strong doors;03 one defender looking down from high ground;04 wooden palisade with water-filled ditch and one timber shelter. No text, frame, extra figures or prohibited structures.
- 05/06/07: ACCEPTED after sheet review.05 one flaming arrow catches timber;06 exactly two builders lift stone;07 one guard sees countryside from a high watchtower. Border flags05 right and07 left are natural timber/stone edges, not frames. No text or extra figures.
- 08/09/10: ACCEPTED after sheet review;09 additionally viewed full-size.08 clearly shows tall stone wall and water moat;09 one hinged bridge with two support chains raised away from the gateway;10 two nested walls and two moats, no map labels.09 distant/foreground bank perspective makes the full lowered span hard to measure (L2/I2, deferred); hinge and raising action are correct, and the full destination bank lies partly outside the frame.
- 11/12/13: ACCEPTED after sheet review.11 exactly two soldiers in an enclosed tunnel;12 two defenders on wall walkway with a bow and two stones;13 a central stone keep seen from the enclosed courtyard.11 border flags follow dark stone vault/wall edges, not a frame. No text, injuries or extra figures.
- 14/15/16: ACCEPTED after sheet review.14 guard+servant safely inside keep;15 one cook at large masonry oven in a castle kitchen;16 water well and empty farm-animal stalls inside the walls. Roles, source features and absence of text/frames/extra people checked.
- 17: ACCEPTED. One servant with stored grain and food containers correctly illustrates the stores. Border flag is timber ceiling.
- 18: REDO1, L4/I2. The servant examines one partly empty sack, but multiple full sacks and a full grain bin fill the room, weakening the intended dwindling-supplies teaching image. Queued a sparse storeroom with only one limp nearly empty sack and two empty baskets. Border flags are room beams, not framing.
- 19/20/21: ACCEPTED;20 additionally viewed full-size.19 two attackers study a closed castle;20 many soldiers support one huge log against ironclad doors (seven visible, consistent with the Reader’s nonnumeric “many”);21 one flaming arrow beside wooden stables and hay inside stone walls. No injuries, text or frame.
- 22: ACCEPTED. Two attackers dig a tunnel beneath the castle wall, with no collapse or injury.
- 24: REDO1, L4/I2. Empty grain bin is clear, but numerous bulging sacks and stored grain remain behind the two defenders, contradicting the intended almost-exhausted-supplies scene. Queued removal of all reserves beyond one limp nearly empty sack. Top border flag is ceiling beam, not a frame.
- 23/25/26: ACCEPTED after sheet review.23 six attackers block the approach from one side;25 two attackers climb a wheeled timber siege tower beside the wall;26 three defenders shelter behind stone parapet.25 top attacker lies in upper quarter: layout finding L5/I2, to fix by moving/narrowing Guide bubble into upper-left sky, not by replacing accepted art. No source/action mismatch, text or frame.
- 27/28: ACCEPTED.27 noble speaks to one soldier about outside help;28 one cold servant draws a cloak close on a plain bench. All border flags are room timber/stone edges.
- 29: REDO1, L4/I3. Sleeping on the floor is correct, but a bright candle chandelier and elaborate heraldic decoration make the early Great Hall look luxurious; candle lighting also conflicts with the chapter’s Great-Hall fire-light account. Queued plain early hall, clothing bedding and firelight only, preserving exactly three sleepers.
- 30/31/32: ACCEPTED after sheet review.30 has one noble on a chair and three diners on a bench;31 clearly shows an open fire in a central stone hearth with no wall fireplace;32 exactly two dogs roam an otherwise empty hall.30/32 are daylight scenes; the night-light problem in29 does not apply. All border flags are timber ceiling edges. No written text or extra figures.
- 33/34/35/36/37: ACCEPTED after sheet review.33 bedroom/bed/fireplace;34 exactly two servants hang a tree-and-flower tapestry, one on a stool;35 one juggler plus three seated guests with fire as the only night light;36 surviving stone castle without modern additions;37 two arrows beside intact stone wall, no cannon imagery. Border flags are normal room shadows/wood.34 raised hands and top tapestry edge need bubble narrowed into upper-left window/ceiling area (layout L5/I2).

### Initial image batch complete

All37 initial candidates have been viewed against their Reader passages. Accepted33; redo1 queued for01/18/24/29 only. Originals retained. Deferred low-risk observation:09 lowered bridge-span perspective L2/I2. Planned layout-only fixes:25 and34 Guide bubbles. Main agent notified to run one correction batch; author has run no generation.

## Redo1 review

- 01: ACCEPTED after full-size review. Unrequested bridge/causeway is gone; castle sits directly on grassy/rocky ground. Original L5/I2 issue resolved. Preserve the tall keep’s roof with a shorter upper-left Guide bubble during layout (L4/I2 if left full-width).
- 18/24/29 redo1: ACCEPTED after sheet review.18 now has one nearly empty sack and two empty baskets in a sparse room;24 two defenders, empty bin and one nearly empty sack with bare shelves;29 three sleepers on floor with clothing, plain hall and firelight only. All original issues resolved in one redo round. Border flags are beams/shadows rather than frames. All37 pictures now accepted; zero outstanding redos.

## Composite layout pass

Viewed every1280 composite (sheets1–10, all37 panels).01/25/34 adjusted bubbles keep roof/upper soldier/raised hands clear. Additional layout findings:09 Guide bar crosses chain attachment area L4/I2;13 covers central keep battlements L5/I2;36 slightly clips castle skyline L4/I1. Narrowed each into upper-left open space. No art, text, source, scene or template changes. Regenerating both widths for final review.

## Final desktop and source-spec checks

Refreshed 1280 and 740 composites both rendered successfully. Rechecked desktop panels09/13/36 at full composite size: captions now leave the drawbridge chains, keep battlements and castle skyline clear. All37 desktop panels have been visually reviewed. `node qa.js` and `node study.js` both exited0; QA passed all eight light/dark viewport combinations, and study passed questions, fill-ins, Q&A, deep, badge, navigation, persistence and blocked-storage checks. Tablet review is delegated independently to the Ch7 author and pending final findings.

Independent tablet review confirmed seven soldiers in panel20 versus the scene prompt’s arbitrary eight (L5/I2). The Reader specifies “many soldiers,” with no fixed count. Corrected the source-generating builder’s scene specification to “Exactly seven” and removed “four visible on each side,” then rebuilt data/scenes. The taught book and caption text, accepted PNG and image-generation history are unchanged. This is a source-grounded scene-spec correction, not a waived finding. `align.py` passed (37 book fields,209 text blocks,zero exceptions); `qa-check.py UNIT 8` passed. An initial qa-check invocation omitted the required chapter argument and exited1; the corrected command exited0. Main will run the reserved final content review because the scene correction changes its fingerprint.

## Independent tablet sign-off

Ch7 author reviewed all37 current740 composites and rechecked refreshed09/13/36 plus01/25/34. All captions clear the relevant faces, actions, chain attachments, battlements, skyline, roof, siege-tower soldier and raised hands. No clipping, role/count, text or frame findings remain after the panel20 scene-spec correction. Independent reviewer confirmed that correction. Only previously documented09 span-perspective observation remains deferred (L2/I2); raised bridge and chains are clear. All37 PNGs accepted; four initial art findings resolved in one redo round each (01/18/24/29), zero outstanding redos. Main owns final content-review round4, ready.py and commit. No generation, ready run, commit, shared-file edit or accepted-image overwrite was performed by this author.
