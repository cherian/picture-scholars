# Ch12 visual review: panels 13–22

Reviewer scope: source/prompt comparison and original-resolution visual inspection only. No image-state mutations or acceptance commands. Source files read: `read.txt`, chapter `data.js`, `scenes.tsv`, and frozen `work/characters.json`.

Status: original-resolution inspection complete for all ten final candidates, panels 13–22, and all 20 final panel/width composites. All pass. Panel 17 passed after one replacement removed the gold circlet from its original candidate. Main owns acceptance and lifecycle commands.

## Shared checks

- Exactly the people named in each scene; correct roles and ages; plain medieval clothing and setting.
- No generated lettering, numbers, musical notes, labels, decorative frame, margin, inset, or blank strip.
- Faces and main action below the upper quarter; background continues to every edge.
- Convents are modest stone settings, without unsupported castles or extra buildings.
- The frozen registry's `NUN` description is a simple dark wool robe and plain pale head covering, with no jewelry or ornate vestments. The registry contains no Hildegard or Jutta entry; their detailed recurring appearance comes from the chapter's explicit scene descriptions.
- Adult Hildegard: thoughtful oval face, brown eyes, plain dark wool robe, ivory head covering. Young Hildegard: girl, brown eyes, brown hair under plain pale head covering, brown wool dress. Jutta: adult, calm face, gray eyes, gray-brown wool robe, ivory head covering. No jewelry, halos, or ornate vestments.
- Hildegard's visions must remain internal: ordinary daylight only, without supernatural figures, visible visions, floating symbols, or glowing head.

## Source and prompt anchors

| Panel | Reader anchor | Required illustration |
| --- | --- | --- |
| 13 prayer-and-help | p. 89: women in convents devoted their lives to prayer and helping people. | One nun offers one plain food bowl to one adult peasant woman at the modest convent doorway. |
| 14 girls-could-join | p. 89: peasant and serf girls could join a convent. | One peasant girl with small cloth bundle stands with one adult nun inside the open convent gate. |
| 15 different-work | p. 89: poorer girls worked in kitchens and fields, similar to their families' jobs outside. | One adolescent girl in brown dress and pale head covering prepares vegetables; empty crop field visible through doorway. |
| 16 the-abbess | p. 89: a convent leader was an abbess. | One mature abbess gestures with an open hand to exactly two adult nuns in a convent courtyard; no crown, staff, or jewelry. |
| 17 making-peace | p. 89: some convent leaders negotiated peace between warring nobles. | One abbess sits between two adult male nobles at an empty simple wooden table; calm listening, no documents, weapons, or crown. |
| 18 a-remembered-composer | p. 89: Hildegard's music survives in modern recordings; she wrote a musical drama. | One adult Hildegard at low desk with quill above closed plain book; no visible page, musical notes, or modern equipment. |
| 19 born-in-germany | p. 90: Hildegard was born in Germany in 1098. | One fully clothed mother sitting upright with one safely swaddled newborn; no childbirth or extra people. |
| 20 hildegards-visions | p. 90: Hildegard's religious visions began in childhood and continued throughout life. | One young Hildegard sitting thoughtfully by a window in ordinary light; no literal or visible vision. |
| 21 jutta-teaches | p. 90: young Hildegard lived with Jutta, who taught her to read and write. | Young Hildegard and adult Jutta sit beside each other; Jutta points at a closed plain book, Hildegard holds a quill. |
| 22 religious-education | p. 90: Hildegard also received religious education from Jutta. | Young Hildegard and adult Jutta face each other on benches; Jutta gestures gently, Hildegard listens; no books or supernatural light. |

## Candidate verdicts

Every finding includes likelihood 1–5 and impact 1–5. Findings with likelihood ≤2 and impact ≤3 are listed as deferred. A pass records no finding; likelihood and impact are not applicable.

### 13-prayer-and-help — PASS

- Inspected `candidates/13-prayer-and-help.png` with `view_image`, original resolution.
- SHA-256: `15ac32ac78f6d44ef614ae4cc19f290f3ee52a6a40b3e25fce7c231c46fd5280`.
- Exactly one adult nun and one adult peasant woman share a single plain food bowl at the convent doorway. Clothing, roles, food-help action, and modest stone setting match the scene and p. 89. No extra figures, animals, letters, or generated frame. Faces and bowl lie below the upper quarter. Natural doorway edges are architectural elements, not an image border.
- Findings: none. No corrective prompt or layout move required on the raw candidate.

### 14-girls-could-join — PASS

- Inspected `candidates/14-girls-could-join.png` with `view_image`, original resolution.
- SHA-256: `a8a091552e054fc99e3dba6eed264f91219c3c4b248085e05aaddc535f28bd7e`.
- Exactly one young peasant girl holds a small cloth bundle beside one adult nun inside an open convent gate. The girl has simple clothing and no jewels; no parents, animals, or extra figures. Medieval convent architecture supports the context. Both faces sit well below the upper quarter; no lettering, blank margins, inset, or frame.
- Findings: none. No corrective prompt or layout move required on the raw candidate.

### 15-different-work — PASS

- Inspected `candidates/15-different-work.png` with `view_image`, original resolution.
- SHA-256: `23cea6fd88430fa49ec4f1b5e86e50e6e2aebe521a638eab255d0517818b409c`.
- Exactly one adolescent girl in a plain brown dress and pale head covering prepares vegetables at a wooden table. The open doorway shows an empty cultivated field; the hearth, crockery, and tools fit the modest medieval kitchen. No extra people, animals, lettering, or generated framing. Her face and vegetable preparation sit well below the upper quarter; ceiling beams and door jamb belong to the room and need no crop.
- Findings: none. No corrective prompt or layout move required on the raw candidate.

### 16-the-abbess — PASS

- Inspected `candidates/16-the-abbess.png` with `view_image`, original resolution.
- SHA-256: `5a8f0bc1350f76a97e2df5794de7e9e171637d2bc7b174b4e5a955871bc10054`.
- Exactly one mature abbess gestures with an open hand while two adult nuns listen in a modest convent courtyard. Their plain robes and head coverings follow the registry; no staff, crown, jewelry, letters, or extra people. Faces and action lie below the upper quarter, with natural scene content continuing to the edges.
- Findings: none. No corrective prompt or layout move required.

### 17-making-peace — ORIGINAL REJECTED; ROUND 1 PASS

- Inspected `candidates/17-making-peace.png` with `view_image`, original resolution.
- SHA-256: `b982e80c0a1e8947888608a48ddfac22a1c824bf7bcf893d70f97621cf9312cc`.
- Correct central abbess and two listening adult male nobles at an empty table. No document, weapon, battle, extra person, or lettering. Faces and gestures are clear and below the upper quarter. Border scan's `top:line@6` is ceiling timber geometry, not a drawn image border; do not crop it.
- Finding: the right-hand noble wears a conspicuous gold crown-like circlet across his hair, contrary to the prompt's explicit `no crown` and potentially implying a royal rank absent from the source. Likelihood 5/5; impact 3/5. This is not in the deferred category.
- Corrective prompt: `Keep exactly one abbess seated between exactly two adult male nobles at an empty wooden table, listening calmly. Both nobles must have completely bare heads with only natural hair visible: remove the gold circlet from the man on the right, and include no crown, coronet, circlet, tiara, headband, or metal head ornament on either man. Retain the plain dark robe and pale head covering on the abbess, medieval wool tunics, faces below the upper quarter, continuous full-bleed stone room, and no text, documents, weapons, additional people, frame, or border.`

Round 1 replacement:

- Inspected the replacement `candidates/17-making-peace.png` with `view_image`, original resolution, against the original scene and current `picfix.json`.
- SHA-256: `41f1d73648aadf89ef5928fd768299534513cffe58be2b19737c4967f1e4e427`.
- PASS. Exactly one abbess sits between exactly two male nobles at an empty wooden table. Both men have entirely bare heads with natural hair and no crown, circlet, diadem, headband, coronet, hat, or head ornament. The abbess's plain dark robe and pale head covering, calm negotiation, and modest medieval room match the prompt. No documents, weapons, extra figures, or lettering. All faces and gestures sit below the upper quarter.
- Border scan's `bottom:line@35` follows the table's horizontal front beam, and `right:line@7` follows natural door/furniture geometry. The image has continuous scene content to its edges; neither flag indicates a generated border. Do not crop.
- Original crown finding is resolved. No remaining findings or corrective prompt.

### 18-a-remembered-composer — PASS

- Inspected `candidates/18-a-remembered-composer.png` with `view_image`, original resolution.
- SHA-256: `a4af8cc5cd1fa2dc2e7a91edcfea5c6a714fd65e1f6be86484263d17eb3b1dbc`.
- One adult Hildegard in a plain dark robe and ivory head covering sits at the desk with quill over a closed plain book. Her thoughtful oval face and brown eyes match the scene description. There are no visible written pages, musical notes, modern objects, halo, jewelry, or additional living people. The wall crucifix is a static religious furnishing. Natural light and the simple stone room support the setting; face and main action are below the upper quarter. No generated border or lettering.
- Findings: none. No corrective prompt or layout move required.

### 19-born-in-germany — PASS

- Inspected `candidates/19-born-in-germany.png` with `view_image`, original resolution.
- SHA-256: `3106c3aed5a2088724ac0d4eaa2cdce0a7ca4d1626cfd963685f2faccdcb644a`.
- Exactly one fully clothed mother sits upright holding one swaddled newborn in a modest medieval household. The quiet scene does not depict childbirth, injury, exposed body, illness, maps, royal objects, or extra people. Faces and hands sit below the upper quarter. No lettering or framing; ceiling beams belong to the room.
- Findings: none. No corrective prompt or layout move required.

### 20-hildegards-visions — PASS

- Inspected `candidates/20-hildegards-visions.png` with `view_image`, original resolution.
- SHA-256: `a062aeadca7ce886241d37c915a4d526b60f068c7a6dc4c3456bed4bf4bfb125`.
- Exactly one young Hildegard sits thoughtfully by a window. Brown eyes, brown hair, plain pale head covering, and brown wool dress match the recurring description. Ordinary daylight enters the room: no visible vision, halo, angel, glowing head, floating symbol, or supernatural figure. The open book is blank, with no letters or musical notes. Her face and hands are below the upper quarter; no border, inset, or blank margin.
- Findings: none. No corrective prompt or layout move required.

### 21-jutta-teaches — PASS

- Inspected `candidates/21-jutta-teaches.png` with `view_image`, original resolution.
- SHA-256: `4ccb35bfdf1175270d8b55c2f8d22477b1b80e8255e54a171629f8db50214269`.
- Exactly one young Hildegard and one adult Jutta sit beside each other at the desk. Jutta points to the closed plain book while Hildegard holds a quill and listens. The girl's brown hair, brown eyes, pale head covering, and simple brown dress agree with panel 20; Jutta has a calm adult face, gray-brown robe, and ivory covering. No parents, jewelry, halo, visible letters, notes, or extra people. Both faces remain below the upper quarter, with no generated framing.
- Findings: none. No corrective prompt or layout move required.

### 22-religious-education — PASS

- Inspected `candidates/22-religious-education.png` with `view_image`, original resolution.
- SHA-256: `7492d83ca75b116e630f145e3a8440c4d0d9cc9e3c4b22131232d72294efb94a`.
- Exactly one young Hildegard and one adult Jutta face each other on simple benches. Jutta speaks with an open hand; Hildegard listens. Their clothing, age distinction, face/hair appearance, and head coverings remain consistent with panel 21. The modest stone prayer room has ordinary daylight and a candle, without books, letters, supernatural light, or extra figures. Faces and action sit below the upper quarter; no border, inset, or blank margin.
- Findings: none. No corrective prompt or layout move required.

## Final composite review: complete 10 × 2 coverage

Viewed with `view_image` at original resolution: `composites/sheet-1280-4.png`, `sheet-740-4.png`, `sheet-1280-5.png`, `sheet-740-5.png`, `sheet-1280-6.png`, and `sheet-740-6.png`. The assigned panels occupy sheets 4–5 and the upper row of sheet 6. Also individually viewed `c15-1280.png`, `c15-740.png`, `c21-1280.png`, and `c21-740.png` to check the longer line of text and Jutta's head clearance directly.

Each row below explicitly records both viewport widths. All bubble text was readable, fully contained in its bubble, and clear of the panel's outer edges. No bubble obscures a character's face, hands, or the main action.

| Panel | 1280-width composite viewed | 740-width composite viewed | Visual evidence and verdict |
| --- | --- | --- | --- |
| 13 prayer-and-help | `c13-1280.png` in sheet 4 | `c13-740.png` in sheet 4 | PASS both: “Their lives included helping others.” fully visible; both faces and the shared food bowl remain clear. |
| 14 girls-could-join | `c14-1280.png` in sheet 4 | `c14-740.png` in sheet 4 | PASS both: “Girls from poor families could join, too.” fully visible; girl's bundle and both faces unobstructed. |
| 15 different-work | `c15-1280.png` in sheet 4 and individually | `c15-740.png` in sheet 4 and individually | PASS both: the complete longer sentence fits on one line; the girl's face, hands, knife, vegetables, and crop-field doorway remain clear. |
| 16 the-abbess | `c16-1280.png` in sheet 4 | `c16-740.png` in sheet 4 | PASS both: “An abbess led the convent.” fully visible; all three faces and the abbess's open-hand gesture are clear. |
| 17 making-peace, replacement 1 | `c17-1280.png` in sheet 5 | `c17-740.png` in sheet 5 | PASS both: “Some leaders helped nobles make peace.” fully visible; replacement image shows two bareheaded nobles and the abbess, with unobstructed faces, gestures, and empty table. |
| 18 a-remembered-composer | `c18-1280.png` in sheet 5 | `c18-740.png` in sheet 5 | PASS both: “Her work is remembered today.” fully visible; Hildegard's face, quill, hands, and closed book remain clear. |
| 19 born-in-germany | `c19-1280.png` in sheet 5 | `c19-740.png` in sheet 5 | PASS both: “Her story began in Germany.” fully visible; mother, newborn, and holding action remain clear. |
| 20 hildegards-visions | `c20-1280.png` in sheet 5 | `c20-740.png` in sheet 5 | PASS both: the complete definition “A vision is an image others cannot see.” remains readable; young Hildegard's thoughtful face is unobstructed. |
| 21 jutta-teaches | `c21-1280.png` in sheet 6 and individually | `c21-740.png` in sheet 6 and individually | PASS both: “Jutta helped Hildegard learn.” fully visible; bubble clears Jutta's head covering as well as both faces, quill, pointing hand, and book. |
| 22 religious-education | `c22-1280.png` in sheet 6 | `c22-740.png` in sheet 6 | PASS both: “Her learning included religion.” fully visible; both faces and Jutta's open-hand teaching gesture remain clear. |

Composite findings: none; likelihood and impact not applicable. No clipping, overflow, face obstruction, or main-action obstruction found. No layout move requested. No deferred findings remain in this batch. No candidate state, image file, chapter data, lifecycle file, or test state was modified by this reviewer.
