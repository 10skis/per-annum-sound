# v0.185: Visualisers reworked, Indie cassette

| Field | Value |
|---|---|
| Date | 2026-12-07 |
| Version | v0.185 |

Robert: the visualiser windows in SIM looked elementary next to the newer animation. 12 (Spectrogram), 2 (Waterfall), 4 (VU) and 7 (Ridges) stay as they are; the other eight are reworked.

## The groove
In SIM the levels are noise round a slope, which made the displays twitch. A beat model now drives the eight reworked displays (the four kept ones still read the old levels, so they don't change): about 118 bpm, kick on the beat, snare on two and four, offbeat hats, a four-note bass line, and sections that build and break down every eight bars, with a hard hit after each breakdown. `visSmooth` is the levels with a quick attack and slow fall. Scope and Lissajous draw into a per-display phosphor buffer that fades.

| # | Display | Now |
|---|---|---|
| 1 | Spectrum | Smoothed bars; peak caps that fall under gravity; the top cell glows on the kick |
| 3 | Scope | A phosphor trace built from the groove, steady on the beat, fainter where the beam moves fast, with a glow |
| 5 | Polar | Turns with the groove, nudged by each kick; a core glows; every kick sends an echo ring out |
| 6 | Mirror | Spectrum above, its reflection on water below with a ripple that quickens on the kick, a bright waterline |
| 8 | Glyph Rain | Longer trails that fade smoothly, glyphs changing as they fall, flickering heads, columns flashing on the kick |
| 9 | Lissajous | A continuous phosphor beam turning in depth, near parts brighter, sized by the bass, flaring on the kick |
| 10 | Starfield | Warp streaks; cruise set by the music, a punch to warp on each drop; the view rolls and drifts |
| 11 | Tunnel | Rounded rings rushing at you and twisting, each ring the spectrum wrapped round it, the path swaying |

## Indie cassette
The cassette is smaller so it sits inside the clear centre, and it draws behind the rings, so any edge that meets them goes under the dots.

Self-test clean (129 stations, 20 displays).
