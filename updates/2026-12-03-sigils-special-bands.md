# 2026-12-03: Sigils by genre, special station and city; every special scene in the band

| Field | Value |
|---|---|
| Version | v0.119 |
| Project | Per Annum Sound |

## Decisions
Robert asked for the sigil to change with region and genre, and for Yumi and every other special station to get the same treatment as Christmas on narrow windows (their scene in the panel band).

## Changes
- Sigil (`drawSigilOn` gains `kind` and `pal`): genre shapes the rings. Hip-hop is a spinning record (grooves, a sheen, a label); Ambient rings drift outward as ripples; Talk becomes broadcast arcs; Classical fine engraved rings; Pop bubbles that swell with the bass; Indie hand-printed wobble; Jazz a soft glow; Electronic keeps diamonds and lasers. Christmas's outer rings are a wreath with red berries; Yumi has a striped city pop sunset behind the code.
- Region: the city's tallest named landmark sits faintly behind the code (`sigilEmblem`, from `CITY_PLANS`). Cities with their own colours draw in them: Pittsburgh's sigil is black and gold.
- Themed stations' sigils draw in the theme's palette with no canvas filter, so explicit colours (berries, gold) stay true.
- Bands: every special station (Christmas Vinyl HD, Yumi Co. Radio, Irie FM, Ambient Sleeping Pill, Nightride FM) draws its scene in the panel band when the margins are too narrow; Christmas keeps its own layout.
- Checked: `selfTest.core()` clean; each sigil variant measured against the plain sigil off-screen; bands and sigils drawn for ten stations without errors.
