# 2026-12-04: Sigils grow, HOLD mark, continent list

| Field | Value |
|---|---|
| Version | v0.152 |
| Project | Per Annum Sound |

## Decisions
Robert: a HOLD mark so a held sigil explains itself; real growth from the middle out (option A: fixed dots, no jitter) instead of v0.149's wave of light; the continent key lists the six on tap and follows the station's location.

## Changes
- **Sigil growth.** Each ring now really expands from the centre, fades out at the rim and is reborn small, about one ring's spacing every three seconds and a little quicker with the music (smoothed). Each ring keeps the same dots its whole life (counted for the middle of its run), so the gaps widen as it grows and nothing reshuffles: v0.148's jitter came from recounting dots every frame. Christmas, Hip-hop and Ambient keep their own motion.
- **HOLD.** While the art is held (tap the art), HOLD shows in the art panel's top-right corner.
- **Continents.** The continent key opens a list of all six to pick from (Esc or a tap elsewhere closes it). Tuning to a station moves a continent view to that station's continent, and the key remembers it for next time even when another range is showing.
- Checked: `selfTest.core()` clean; Tokyo moved the map to ASIA and Rio to LATIN AMERICA; the list picks AFRICA and closes; growth measured smooth (only 12 anti-aliased pixels of 48,000 jump on a tiny step at test size); HOLD on screen.
