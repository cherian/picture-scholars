# Ch12 visual review: panels 02–12

Source preparation completed from `read.txt`, `data.js`, and `scenes.tsv`; `images.py --help` read. No candidate in this assigned range was available at preparation time. **Pending means not viewed and not approved.** Candidate reviews must use `view_image` at original resolution, then record the actual image path and verdict here. Main alone changes lifecycle state or image files.

Common checks for every panel: source fidelity, exact named people and roles, medieval clothing/objects, no added text or visible lettering, no drawn frame or white margin, no extraneous buildings, every face and main action below the upper quarter. Report findings with likelihood 1–5 and impact 1–5; defer only when likelihood ≤2 and impact ≤3.

| Panel | Source and required visual evidence | Review result |
| --- | --- | --- |
| 02-hauling-water | p.86: girls did farm work while young and hauled water. Exactly one peasant girl in a plain wool dress carrying a small wooden water bucket on a grassy path; shallow stream. No well, bridge, buildings, other people, or animals. | **Accept.** Viewed `candidates/02-hauling-water.png` at original resolution (1376×768). One young peasant girl carries a small wooden bucket with visible water beside a shallow stream. Plain appropriate clothing; face and action below upper quarter. No extra people/animals/buildings, text, frame, or margin. No findings. |
| 03-crops-and-animals | p.86: girls tended crops and cared for animals. Exactly one peasant girl tending crops and exactly one goat near a low plain wooden rail in an open field. No bucket, buildings, other people, or additional animals. | **Accept.** Viewed `candidates/03-crops-and-animals.png` at original resolution (1376×768). One young peasant girl works among crops and one goat stands behind a low rail. Face and work well below upper quarter. No unwanted people/animals/buildings/bucket, text, frame, or margin. No findings. |
| 04-weaving-cloth | p.88: adult women spent time weaving. Exactly one adult peasant woman seated at a simple wooden loom in a modest stone-and-timber room; plain cloth. No decorative symbols, children, animals, or additional people. | **Accept.** Viewed `candidates/04-weaving-cloth.png` at original resolution (1376×768). One adult woman operates a wooden loom with plain cloth in an appropriate stone-and-timber room; face and hand action below upper quarter. No text, symbols, other people/animals, frame, or margin. The reported `top:line@6` is natural ceiling timber/wood grain, not a frame; do not deframe. |
| 05-cooking-and-care | p.88: adult women cooked and cared for children. Exactly one adult peasant woman preparing food near a low hearth and exactly one young child safely away from it; one cooking pot and one wooden bowl. No animals, additional people, or modern kitchen objects. | **Accept.** Viewed `candidates/05-cooking-and-care.png` at original resolution (1376×768). One adult woman cooks with a pot and wooden food bowl; one child sits safely well away from the hearth. Faces and food preparation below upper quarter. No extra people/real animals, modern objects, lettering, frame, or margin. The reported `top:line@39` belongs to the timber ceiling, not a frame; do not deframe. |
| 06-busy-fields | p.88: women and men worked together in fields during busy times to feed families and the manor lord. Exactly two adult women and two adult men gathering crops; simple baskets and wooden tools. No lord, buildings, animals, or additional people. | **Accept.** Viewed `candidates/06-busy-fields.png` at original resolution (1376×768). Exactly two women and two men harvest grain together with baskets and wooden-handled tools, in plain appropriate clothing. Faces and action below upper quarter. No added people/buildings/animals, text, frame, or margin. No findings. |
| 07-health-in-the-middle-ages | p.88: ideas about health differed; disease shortened many lives. Exactly one living adult woman sitting upright on a bed and exactly one adult woman offering a plain cup; calm support, fully clothed. No severe symptoms, injury, death, medical tools, or modern objects. | **Accept.** Viewed `candidates/07-health-in-the-middle-ages.png` at original resolution (1376×768). One fully clothed upright resting woman and one seated woman offering a plain cup; calm, safe support. No severe symptoms, procedure, death, modern equipment, additional people, or lettering. Faces below upper quarter. Reported `top@6/left@9/right@6` detections are ceiling/wall/door geometry, not a frame; do not deframe. |
| 08-a-better-diet | p.88: nobles and wealthy townspeople were a little healthier because of better and sufficient food. Exactly one wealthy adult woman and one wealthy adult man at a wooden table with several simple food dishes, plain stone room, good but modest wool clothing. No crown, servants, crowd, luxury objects, or writing. | **Accept replacement round 1.** Viewed initial and replacement `candidates/08-a-better-diet.png` separately at original resolution (1376×768). Initial had excessive luxury (likelihood 5, impact 2). Replacement checked against the original scene and actual `picfix.json`: exactly one woman and one man, plain good wool garments, simple unadorned chairs, bare stone walls, plain floor, and plentiful simple food. Gold decoration, ornate chairs, tapestry and patterned rug are removed. Faces and food action are below upper quarter with ample room above. No text, extra people, frame, or margin. Prior finding resolved. |
| 09-the-missing-connection | p.88: people did not understand germs/viruses or connect hygiene with health. Exactly one thoughtful adult woman beside a wooden basin and plain water jug, hands at her sides, modest stone room. No germ drawings, scientific symbols, modern soap bottle, or additional people. | **Accept; adjusted layout verified at both widths.** Viewed `candidates/09-the-missing-connection.png` at original resolution (1376×768). Correct one woman, hands at sides, basin/jug, medieval room; no symbols/writing/extra people/modern objects. Initial composition finding was likelihood 5, impact 3 because face enters upper quarter. Final upper-right bubble at x53,y5,w41 is completely readable and clears her head/face and all main action in both `c09-1280.png` and `c09-740.png`; finding resolved. Reported `left@18` detection is natural doorway/wall geometry, not a frame. |
| 10-risks-for-mothers-and-children | p.88: childbirth and childhood illness created danger and sadness. Safe representative scene: exactly one fully clothed living mother sitting upright with exactly one safely swaddled living baby; exactly one healthy-looking young child beside her. No childbirth depiction, exposed body, illness symptoms, injury, blood, death, or additional people. | **Accept.** Viewed `candidates/10-risks-for-mothers-and-children.png` at original resolution (1376×768). One fully clothed upright mother holds one safely swaddled sleeping baby; one healthy child sits beside her. No symptoms, birth, injury, death, additional people, lettering, or frame. All faces below upper quarter; safe distance from hearth. No findings. |
| 11-a-religious-life | p.88: few career choices; a religious life was one possibility. Exactly one adult woman in brown wool approaching a modest convent doorway and exactly one welcoming nun in dark wool with pale head covering. Low stone buildings, timber roofs, round arches. No castle, battlements, towers, Gothic spires, relatives, animals, writing, or additional people. | **Accept.** Viewed `candidates/11-a-religious-life.png` at original resolution (1376×768). Exactly one plainly dressed woman approaches and one nun welcomes her at an open convent door. Appropriate low stone buildings, timber/shingle roofs and round arches; no fortified features, extra people/animals, lettering, or frame. Faces and main action below upper quarter. No findings. |
| 12-devoted-to-god | p.89: convents were for women who devoted their lives to God. Exactly two adult nuns seated quietly with hands together, dark wool robes and pale head coverings, modest prayer room with round arches. No monks, ornate vestments, supernatural light, visible book text, or additional people. | **Accept.** Viewed `candidates/12-devoted-to-god.png` at original resolution (1376×768). Exactly two seated nuns pray with hands together, plain dark robes/pale coverings in a stone room with round windows. Ordinary daylight/candlelight; no monks, books/text, ornate vestments, supernatural effects, or frame. Faces/action below upper quarter. No findings. |

## Findings and corrective prompts

All assigned panels 02–12 have been inspected at original resolution and pass, using replacement round 1 for 08 and the adjusted bubble for 09. Main performs lifecycle promotion. Final composites for all panels 01–12 were visually reviewed at both target widths and pass. Automatic edge detections in 04, 05, 07, initial 08 and 09 are architectural false positives confirmed at original resolution; do not crop their natural architecture.

1. **08: resolved in replacement round 1.** Initial explicit no-luxury prompt conflict was likelihood 5, impact 2, a scene-style mismatch rather than a Reader contradiction or people-count problem. The replacement removes the excessive luxury and passes; no further correction recommended.
2. **09: resolved by bubble layout.** Initial face placement finding was likelihood 5, impact 3. Main set the Guide bubble to `x:53, y:5, w:41`. Direct inspection of both final composites confirms that the complete tail-free bubble and text are readable, unclipped, and clear of her head/face, hands, basin, and jug. No image regeneration required.

No deferred low-likelihood findings.

## Reviewed file hashes

- 02: SHA-256 `ac3cbf74b81ead5af069f04f5d345e075f616de2c5a4217a5522f5271cde61fc`.
- 03: SHA-256 `88acbd0992cb7fd2547dd60fab4728499ab74038c2b25fb392bc1e55e9b1042b`.
- 04: SHA-256 `f38822391580de0c14fcfb350a60a9fff07cc38b3ab162d1eb3c5a4e4a5dd4b9`.
- 05: SHA-256 `2d750d549632a5f517105c6171a13a585c4237a6e83680bf4901dcd4942b9a91`.
- 06: SHA-256 `dbdbcc40f02257545efb8d2342ff7f9a32bf9759dcc49e0d88c7bbb10181fdd9`.
- 07: SHA-256 `fc10c793558813e9c6c2a6f9655b990670f1dc38eb09b9137b416dd180fab4b2`.
- 08 initial candidate: SHA-256 `acdff8dc173812105f9d4cdb469bba1e4ad9430876700958d030331557090777`.
- 08 replacement round 1, **accept**: SHA-256 `5cee56c171c3efdebc286efe9f8557623487f89adf81d7e16bcf1804267cd1bf`.
- 09: SHA-256 `8711bbf5daf09c2a7eac7aba621a1d737c11233dc66af8f1099fc9e0b660f0d1`.
- 10: SHA-256 `8d6d346ace79d5ce38d6ef375e06f3e27afee491924070eee953e709f847f1f2`.
- 11: SHA-256 `f29355503221babfc49747cc3ab445612b13c7f3396e27eaee9ab5bc211686f3`.
- 12: SHA-256 `8314b7ea8f814255664b5d37091fc153970e95b1e8c0d8c3a131a4c8776da450`.

## Final composite review: panels 01–12 at both widths

Actual viewed image files, all through `view_image` at original resolution:

- `composites/sheet-1280-1.png` and `composites/sheet-740-1.png`: panels 01–04 in the four quadrants.
- `composites/sheet-1280-2.png` and `composites/sheet-740-2.png`: panels 05–08 in the four quadrants.
- `composites/sheet-1280-3.png` and `composites/sheet-740-3.png`: panels 09–12 in the four quadrants.
- `composites/c09-1280.png` and `composites/c09-740.png`: additional direct close review of the moved bubble.

Coverage is **12 panels × 2 widths = 24 composite checks**. The table identifies each covered composite; except panel 09, the individual composites were reviewed within their corresponding 2×2 sheets rather than opened separately.

| Panel | 1280 composite coverage | 740 composite coverage | Result |
| --- | --- | --- | --- |
| 01 | `c01-1280.png` via sheet 1, top left | `c01-740.png` via sheet 1, top left | Pass: complete readable bubble in sky; both faces and farm tools clear. |
| 02 | `c02-1280.png` via sheet 1, top right | `c02-740.png` via sheet 1, top right | Pass: complete readable bubble; girl, bucket, and stream clear. |
| 03 | `c03-1280.png` via sheet 1, bottom left | `c03-740.png` via sheet 1, bottom left | Pass: complete readable bubble in sky; girl, crops, and goat clear. |
| 04 | `c04-1280.png` via sheet 1, bottom right | `c04-740.png` via sheet 1, bottom right | Pass: complete readable bubble across upper room; face, hands, cloth, and loom work area clear. |
| 05 | `c05-1280.png` via sheet 2, top left | `c05-740.png` via sheet 2, top left | Pass: complete readable bubble across upper room; mother, child, pot, and food preparation clear. |
| 06 | `c06-1280.png` via sheet 2, top right | `c06-740.png` via sheet 2, top right | Pass: complete readable bubble in sky; all four workers, faces, and harvest action clear. |
| 07 | `c07-1280.png` via sheet 2, bottom left | `c07-740.png` via sheet 2, bottom left | Pass: complete readable bubble above both women; faces and offered cup clear. |
| 08 | `c08-1280.png` via sheet 2, bottom right | `c08-740.png` via sheet 2, bottom right | Pass: replacement image present; complete readable bubble above both faces and food. |
| 09 | `c09-1280.png` via sheet 3, top left, and directly | `c09-740.png` via sheet 3, top left, and directly | Pass: x53,y5,w41 bubble is safely to the right of head/face, fully within image, text unclipped; basin/jug and hands clear. |
| 10 | `c10-1280.png` via sheet 3, top right | `c10-740.png` via sheet 3, top right | Pass: complete readable bubble above all three faces; mother, baby, and child unobstructed. |
| 11 | `c11-1280.png` via sheet 3, bottom left | `c11-740.png` via sheet 3, bottom left | Pass: complete readable bubble above both people; welcome gesture and convent entrance clear. |
| 12 | `c12-1280.png` via sheet 3, bottom right | `c12-740.png` via sheet 3, bottom right | Pass: full devotion sentence readable/unclipped; both faces and praying hands clear. |

No new findings at either width. No unresolved or deferred layout findings remain in panels 01–12. Review only; no image/lifecycle/data changes or additional tests performed in this pass.
