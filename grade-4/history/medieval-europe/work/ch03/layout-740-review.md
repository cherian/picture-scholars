# Ch3 tablet composite layout review

Result: **PASS after the Chapter 3 author’s coordinate refinements.** All nine tablet sheets, covering all 35 panels, were inspected. No unresolved correction-required or deferred findings remain.

This review covers visible tablet layout at the 740px viewport: bubble readability and placement, faces and actions, important objects, tails, and both SVG maps’ labels and numbered pins. It is not a new full content or source review. This reviewer changed only this report; the Chapter 3 author owns all lesson edits.

## Finding and resolution

| Panel | Finding | Likelihood | Impact | Status |
|---|---|---:|---:|---|
| 19 | The initial wide narration box crossed the central Notre-Dame spire, obscuring part of the main teaching object. | 5 | 2 | Resolved by author_ch03. Refreshed `c19-740.png` uses x=3/y=5/w=45. The complete spire and cathedral details are now visible, and the two-line narration is readable without clipping. |

The coordinator also reported the author’s corresponding dome-preservation adjustment to panel 30. Its refreshed individual tablet capture was inspected: the x=3/y=5/w=45 box is clear of Hagia Sophia’s dome and cross, and both narration lines fit. No additional tablet correction is needed.

No other findings. Nothing is deferred under the likelihood ≤2 and impact ≤3 rule.

## Coverage and observations

Every sheet in `work/ch03/composites740/` was viewed at original detail:

| Sheet | Panels |
|---|---|
| `sheet-740-1.png` | 1–4 |
| `sheet-740-2.png` | 5–8 |
| `sheet-740-3.png` | 9–12 |
| `sheet-740-4.png` | 13–16 |
| `sheet-740-5.png` | 17–20 |
| `sheet-740-6.png` | 21–24 |
| `sheet-740-7.png` | 25–28 |
| `sheet-740-8.png` | 29–32 |
| `sheet-740-9.png` | 33–35 |

Individual refreshed captures inspected: `c19-740.png`, `c30-740.png`, `c34-740.png`, and `c35-740.png`. The current data confirms the final panel 19 and 30 coordinates. The other 33 panels were unchanged during this refresh.

All bubbles fit their text. Faces, hands, actions and teaching objects remain visible. All narration belongs to Guide and has `notail: true`, so no tail incorrectly points to a depicted speaker. No stray lettering or frame artifact affects these composites.

Both SVG map bubbles stay within the reserved upper space and do not cover geography. Europe, Africa, Atlantic Ocean and Mediterranean Sea labels are readable. Panel 34’s Rome pin and panel 35’s four eastern-city pins are legible and distinct; the closely placed Alexandria and Jerusalem pins do not overlap. The small church medallions are intentional. `maps.pins.json` identifies the numbered cities and explicitly describes approximate Reader Church regions and modern reference borders. The map legends and interactive page behavior outside these figure captures remain part of the coordinator’s readiness gate.

The final refreshed tablet layout is approved for the author’s reserved content-review round 4.
