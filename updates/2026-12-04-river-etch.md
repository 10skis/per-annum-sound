# 2026-12-04: Rivers under the loupe

| Field | Value |
|---|---|
| Version | v0.163 |
| Project | Per Annum Sound |

## Decisions
Robert: fix the continent maps' rivers turning into lines of dots under the loupe.

## Changes
- **Cause.** On the continent maps, lakes and rivers are cut out of the land dots in the still picture. Since v0.157 the loupe and the beat ripple redraw the dots from data, and that copy didn't know about the cuts: dots a river had partly erased came back whole, so the rivers showed as lines of dots while anything moved.
- **Fix.** The base layer now also keeps a mask of the lakes and rivers (`mapBase.etch`, from `drawGeo` in a mask mode), and the moving dots are cut by it each frame before the borders go on top, exactly as the still picture is. Every dot is kept as data; the mask does the cutting, so a dot a river only partly crosses keeps its uncut part, as in the picture.
- Dot positions are stored at full precision, and the field starts each frame from a clean drawing state.
- Checked: with the field drawing but nothing moving, the continent maps match the still picture to within 0.01-0.03% of pixels (Europe 0.011, USA 0.027, Asia 0.016), down from 0.35-1.6% before the change. The LOCAL map's remaining difference (about 3% of pixels, faint edges of tiny dots) comes from how the browser blends a copied picture, not from rivers. `selfTest.core()` clean.
