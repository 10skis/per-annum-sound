# 2026-12-07: Faster fact card

| Field | Value |
|---|---|
| Version | v0.176 |
| Date | 2026-12-07 |

## Changes
Robert asked for the fact card's pop-up to be quicker, not only its text. The FUSE reveal now runs about twice as fast. The beam climbs in 0.14 s (was 0.3), the card opens from its line by 0.24 s (was 0.48), and the letters start flapping and landing straight after, with the same per-word rhythm as v0.173. The close takes 0.2 s (was 0.32).

## Checks
Captured frames in the browser after a click on The Fan's band: the line is out at 0.18 s and the card is open with letters landing at 0.4 s. The self-test passes (129 stations, 20 displays, no errors). Not checked on the Mac or iPhone.
