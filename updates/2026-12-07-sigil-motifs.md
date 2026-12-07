# 2026-12-07: Sigil motifs

| Field | Value |
|---|---|
| Version | v0.178 |
| Date | 2026-12-07 |

## Decisions
Robert approved a motif for each genre and special station, keeping the rings, bloom, flow, land and code. The Fan takes hockey and baseball as well as football. Yumi's change is to its sigil.

## Changes
- `sigilMotif` draws one motif per kind over the rings and under the code, in cream so it reads against the amber. Each dot cuts a dark halo into the rings beneath it.
- Two variants each: Jazz (A smoke, B spotlight), Talk (A mast with arcs, B VU meter), Electronic (A strobe beam, B flashing floor), The Fan (A one sport by Pittsburgh's season, swapping every few minutes where seasons overlap; B all three small, turning round the code).
- The Fan's sports: football laces and three four-point stars, a puck circling a rink with crossed sticks, a baseball's red stitches with the bases lighting in turn.
- One motif each: Indie misregistered print, Classical baton, Ambient tide, Christmas snow, Irie sun rays, Nightride grid, Sleeping Pill crescent and stars, the 60s stations a 45 rpm record, Disco 70s a mirror ball, Synth 80s a VHS tracking band. Yumi's sunset stripes scroll with the beat, a palm sways beside it and tail lights cross the horizon.
- `#sigils` on the page opens a moving comparison sheet; tap to close.
- `SIGIL_MOTIFS_LIVE` is off, so the live sigils are unchanged until the picks are made.

## Checks
Checked on the comparison sheet in the browser. Talk (both), Jazz A, Electronic (both), Classical, Ambient, Disco, Nightride, the 80s band and The Fan read clearly. Irie's sun, the 45 record and Sleeping Pill's moon are still lost in the packed rings: the rings fill the plate, which is structural. The self-test passes (129 stations, 20 displays, no errors).

## Open
How the rings make room for the quieter motifs (Robert's call).
