# 2026-12-03: Nearby row, hills on landmarks, touch names, taller phone band

| Field | Value |
|---|---|
| Version | v0.123 |
| Project | Per Annum Sound |

## Decisions
Robert approved all four follow-ups proposed after v0.122.

## Changes
- Nearby & similar: one row that runs sideways only when it doesn't fit, like the recent tracks. The looping copy's chips still tune. The band on Cashmere at 1440 x 900 went from about 75 to 100 px.
- Hills under landmarks (Mount Washington, Mtatsminda, Narikala and São Jorge's hill, Montmartre, Corcovado under the Redeemer) are drawn as terrain too: the building stays solid and the hill gets the ridgeline and trees.
- Touch: tapping the city band names the landmark there for 3 seconds, with a wider hit area than a mouse pointer.
- Phone band: the strip gives it 92 px of floor when its text is short and 68 px otherwise, so the band is 88 px on CBC Radio One and NTS 1 (was 52).
- Checked: `selfTest.core()` clean; Pittsburgh in the margin at 1680 x 1000; terrain cells present for Tbilisi, Pittsburgh, Rio, Paris and Lisbon; tap names "North Shore Mountains" on Vancouver at phone size.
