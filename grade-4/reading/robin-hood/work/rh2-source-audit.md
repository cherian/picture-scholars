# rh2 source audit

Task 1 audit completed against the Reader and Teacher’s Guide from this lane’s source zip. Cached PDFs match their zip members byte for byte. Direct PDF renderings were inspected for the chapter boundaries, exact titles, all study questions, word-list pages, and official key pages.

## Correct chapter boundaries

| Ch | Exact Reader title | Printed pages | PDF pages | Pages | TG study + discussion |
|---|---|---|---|---:|---|
| 11 | How Robin Hood Came Before Queen Eleanor | 127–139 | 141–153 | 13 | 9 + 3 (TG 30) |
| 12 | How the Outlaws Shot in King Harry’s Tournament | 140–160 | 154–174 | 21 | 14 + 2 (TG 31) |
| 13 | How Robin Hood Was Sought by a Tinker | 161–176 | 175–190 | 16 | 10 + 2 (TG 32) |
| 14 | How Robin Hood Met Sir Richard of the Lea | 177–191 | 191–205 | 15 | 5 + 3 (TG 32,33) |
| 15 | How the Bishop Dined | 192–200 | 206–214 | 9 | 7 + 3 (TG 34) |

Ch16 begins printed201/PDF215: **How the Sheriff Held Another Shooting Match**.

Printed138 is an illustration within Ch11. Printed139 completes the Queen’s sentence from137 and ends with Allan’s songs. Ch12 begins on140. There is no shared narrative page requiring special trimming.

## First and last narrative evidence

### Ch11

First narrative snippet (printed127): One day not long after his meeting with the beggar, Robin decided to go hunting

Last narrative snippet (printed139): And the Queen and all her ladies listened in silence till all the songs were ended.

Both snippets are present in the corrected read.txt and sr.txt; exact first and last extracted content lines and file hashes are stored in rh2-source-verification.json.

### Ch12

First narrative snippet (printed140): The morning of the great archery contest brought a fever of impatience to every citizen of London.

Last narrative snippet (printed160): memory of the greatest day at archery that England has ever seen!

Both snippets are present in the corrected read.txt and sr.txt; exact first and last extracted content lines and file hashes are stored in rh2-source-verification.json.

### Ch13

First narrative snippet (printed161): King Harry kept his word.

Last narrative snippet (printed176): So amid great merriment and good fellowship the outlaws shook Middle by the hand; he took the oath of loyalty and never thought more of the Sheriff’s daughter.

Both snippets are present in the corrected read.txt and sr.txt; exact first and last extracted content lines and file hashes are stored in rh2-source-verification.json.

### Ch14

First narrative snippet (printed177): Months passed as winter dragged wearily through Sherwood Forest.

Last narrative snippet (printed191): So saying, the knight, led by one of Robin’s men, rode down the glade till they were lost to view.

Both snippets are present in the corrected read.txt and sr.txt; exact first and last extracted content lines and file hashes are stored in rh2-source-verification.json.

### Ch15

First narrative snippet (printed192): Not many days after Sir Richard of the Lea came to Sherwood Forest

Last narrative snippet (printed200): Then leading the animal toward the high road, he sent the Bishop, more dead than alive, toward Nottingham.

Both snippets are present in the corrected read.txt and sr.txt; exact first and last extracted content lines and file hashes are stored in rh2-source-verification.json.

## Verified vocabulary and official keys

The following words were read in context. Definitions are editorial explanations; only the cited key answers are official TG answers.

| Ch | Word / Reader form | Reader printed page | Context | Official fill-in key |
|---|---|---:|---|---|
| 11 | attire | 131 | it was because of her boy’s attire | List2, I.5: attire (TG60) |
| 11 | uncouth | 136 | The Queen had expected the men to be uncouth in appearance | List2, I.6: uncouth (TG60) |
| 11 | gallant | 136 | in all the court no more gallant men could be found | List2, I.3: gallant (TG60) |
| 12 | invincible | 147 | the King’s wager that his men are invincible | List2, I.2: invincible (TG60) |
| 12 | sinister | 158 | he gave them a short, sinister look and was gone | List2, I.12: sinister (TG60) |
| 13 | fray | 173 | The greenwood rang with the noise of the fray | List2, I.13: fray (TG60) |
| 13 | antagonist | 173 | it was impossible for him to touch his antagonist | List2, I.14: antagonist (TG60) |
| 13 | whim | 169 | He had the whim to stay awhile | List2, I.9: whim (TG60) |
| 14 | impetuous / impetuously | 183 | he said impetuously | List2, I.10: impetuous (TG60) |
| 14 | steadfast | 191 | count on me as a steadfast friend | List2, I.8: steadfast (TG60) |
| 14 | gallant | 189 | health and prosperity to you, gallant Robin | List2, I.3: gallant (TG60) |
| 15 | portly | 194 | out of it came the portly Bishop | List3, I.4: portly (TG61) |

Exclude Ch11 curt and quest: the apparent hits are **curtsied** (135) and **question** (129). Exclude Ch12 curt: the hit is **curtsied** (148). Exclude List2 **court(v)** from Ch11 and14: occurrences mean a royal court or are different words such as courtier and courteously.

Ch11 gallant occurs in the Queen’s view of the men’s appearance and courtly manners. The scene supports a definition such as fine and noble; avoid making the word itself prove a battle or a heroic act.

List2 pages46–49 and official LIST II key60, plus List3 pages50–54 and official LIST3 key61, match every chapter’s tg.txt after page-number and whitespace normalization. All key entries are preserved in the JSON, including inflections faltered and chastising. The official List3 PartIII #3 answer is reward even though reward is absent from List3; that unselected source anomaly is recorded without replacing the key.

## Questions and extraction

All Ch11–15 study and further-discussion questions match the PDF word for word after whitespace/page-number normalization. The JSON stores every question. Ch14 requires the bottom of TG32 and all of33. The Teacher’s Guide supplies no study-question answer key; answers to those questions must be authored and labeled accordingly.

The current read.txt page markers, first and last narrative snippets, sr.txt boundaries, manifest titles, and manifest PDF ranges all passed. The original Ch11/12 boundary defect is resolved in the corrected extracts. No remaining boundary or question-extraction issue was found.

## Findings and disposition

| ID | Likelihood 1–5 | Impact 1–5 | Finding | Disposition |
|---|---:|---:|---|---|
| RH2-SRC-01 | 5 | 4 | Initial Ch11 range stopped mid-sentence at printed137 and initial Ch12 range wrongly included the Ch11 illustration and ending on138–139. | Manifest and re-extracted sources now use Ch11 printed127–139 / PDF141–153 and Ch12 printed140–160 / PDF154–174. |
| RH2-SRC-02 | 5 | 2 | Initial Ch12 and Ch13 titles differed from their Reader headings. | Exact titles now name King Harry’s Tournament and include Robin Hood in Ch13. |
| RH2-SRC-03 | 5 | 3 | Prefix matching falsely admitted curt from curtsied and quest from question. | Excluded curt from Ch11/12 and quest from Ch11; per-chapter allowed word lists recorded above. |
| RH2-SRC-04 | 5 | 3 | The Reader’s court noun and courtier/courtesy/courteously prefixes do not supply List2 court(v). | Excluded List2 court(v) from Ch11 and14. |

No deferred findings. This source audit does not certify future authored answers, activity banks, generated images, or ready gates.

## Evidence and reproducibility

- rh2-source-audit/reader-boundary-sheet.png: Reader printed137–140, visually inspected.
- rh2-source-audit/reader-openers-sheet.png: Reader Ch11/13/14/15/16 openers, visually inspected.
- rh2-source-audit/tg-questions-a-sheet.png and tg-questions-b-sheet.png: TG30–34, visually inspected.
- rh2-source-audit/tg-vocab-sheet.png: TG46,50,60,61, visually inspected.
- Individual page renders and pdftotext output are retained beside these sheets.
- Run `python3 grade-4/reading/robin-hood/work/rh2-source-audit/build_verification.py` from the lane root to reproduce automated text/hash checks.

Automated result: PASS; failures: none.
