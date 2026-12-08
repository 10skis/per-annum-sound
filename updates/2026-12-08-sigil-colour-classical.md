# v0.191: Electronic and Ambient in cream, Classical's baton fixed

| Field | Value |
|---|---|
| Date | 2026-12-08 |
| Version | v0.191 |

## Electronic and Ambient
Robert: remove Electronic's pulsing and make its colour consistent with the rest, same colour fix for Ambient. Electronic C's oscilloscope no longer throws outward or flashes on the kick; it holds its size and keeps its drifting phase and bright running head. Both motifs now draw in cream like the other motifs (they were mint green), so the theme's colour filter turns them the same way as the rest.

## Classical glitching
The baton's beat was `T * (speed from the music level)`, with T the full clock time and the level read raw every frame, so each level change threw the beat to a random point and the baton jumped around the window. The beat now accumulates frame by frame per canvas (`CLASSICAL_BEAT`), so the tempo still follows the music but the baton moves smoothly. Tested with the level randomised every frame.
