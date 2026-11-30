# Ch4 desktop composite review

Reviewed all 36 panels against the final chapter text and accepted art. Inspected every desktop contact sheet at original detail: `sheet-1280-1.png`, `sheet-1280-2.png`, `sheet-1280-3.png`, `sheet-1280-4.png`, `sheet-1280-5.png`, `sheet-1280-6.png`, `sheet-1280-7.png`, `sheet-1280-8.png`, and `sheet-1280-9.png` in `composites/`.

All guide text is readable, with no clipped words or accidental tails. Faces, important actions, teaching objects, and clothing remain visible. The chapter has no SVG maps or pin labels. Natural roof, ceiling, shelf, and table edges do not form artificial image frames. No stray shapes or new content/art disagreements were observed.

| Panel | Finding | Likelihood | Impact | Resolution |
|---|---|---:|---:|---|
| 31 | The original full-width guide bubble covered the upper edge of the manuscript being placed on the shelf. | 5 | 2 | Narrowed only the bubble width from 88 to 50 at the existing x=6, y=5. Persisted in `build_data.py`; no text or art changed. Rebuilt page and both composite widths. Reinspected full-size `c31-1280.png` and `c31-740.png`: the complete book, hands, and face are clear, and text remains readable. |

Close checks: panel 5's higher standing figure, panel 30's artist, and panel 34's standing reader all remain clear of their bubbles. The full-size tablet panel 34 was also inspected to confirm its head clears the bubble.

After the panel 31 correction, desktop layout passes. There are no deferred desktop layout findings. The separate L2/I1 distant-roof observation for panel 02 remains documented in `OVERNIGHT.md` as an artwork observation, not a layout defect.

Validation after the coordinate-only change: `build_data.py`, `align.py`, `qa-check.py`, `build-page.py`, both `comp.js` runs, and `qa.js` exited 0. `qa.js` passed at 1280, 740, 660, and 390 pixels in both light and dark modes. Independent tablet review and final fingerprint review are tracked in `OVERNIGHT.md`.
