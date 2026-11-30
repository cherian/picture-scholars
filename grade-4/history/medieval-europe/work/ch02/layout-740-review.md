# Ch2 tablet composite layout review

Result: PASS after the author's bubble-position refinements. All 34 panels were inspected at the 740px viewport. No unresolved correction-required or deferred findings remain.

This was a visual layout review against the current Ch2 `data.js`, not a new content or source review. It covered bubble readability and placement, faces and important objects, map labels and pins, unwanted shapes or frame artifacts, and agreement between the depicted action and panel text. The only file written by this reviewer is this report.

## Findings and verification

| Panel | Finding | Likelihood | Impact | Status |
| --- | --- | --- | --- | --- |
| 4 | The original wide bubble occupied part of the Roman arches. The desktop reviewer narrowed it to width 44. | 5 | 2 | Resolved by author_ch02; refreshed `c04-740.png` confirms clear arches, faces, and readable text. |
| 12 | The original wide bubble covered the upper sail and mast. The desktop reviewer narrowed it to width 52. | 5 | 2 | Resolved by author_ch02; refreshed `c12-740.png` confirms the full sail/mast and loading action remain visible. |
| 34 | The original wide bubble touched or covered part of the pitcher rim. The desktop reviewer narrowed it to width 60. | 5 | 2 | Resolved by author_ch02; refreshed `c34-740.png` confirms clear pitcher rim and ingredients with readable text. |

No additional tablet findings. There are no items to defer under the likelihood ≤2 and impact ≤3 rule.

All bubbles fit their text without clipping. Faces, hands, tools, and the main teaching objects are visible. The Guide bubbles use no tails, so no tail points at a depicted person. Panel 9 has a small but clear gap between the bubble and the man's head. The panel 30 map title and numbered pins are readable and unobscured; its small location medallion is intentional and matches `maps.json`. No unwanted lettering, stray shapes, or frame-like artifacts were identified.

## Inspected files

All sheets in `work/ch02/composites/` were viewed at original image detail:

| Sheet | Panels |
| --- | --- |
| `sheet-740-1.png` | 1–4 |
| `sheet-740-2.png` | 5–8 |
| `sheet-740-3.png` | 9–12 |
| `sheet-740-4.png` | 13–16 |
| `sheet-740-5.png` | 17–20 |
| `sheet-740-6.png` | 21–24 |
| `sheet-740-7.png` | 25–28 |
| `sheet-740-8.png` | 29–32 |
| `sheet-740-9.png` | 33–34 |

Individual images inspected for detail: `c09-740.png`, `c12-740.png`, and `c30-740.png`. After author_ch02 confirmed the refresh, the three changed images were rechecked individually: `c04-740.png`, `c12-740.png`, and `c34-740.png`. No other data or art changed during that refresh.

The composite images show the artwork, SVG map, and bubble overlays. Interactive map behavior and complete page layout were outside this inspection.
