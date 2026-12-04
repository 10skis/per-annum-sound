# 2026-12-04: Wreath, scene facts, info for every station

| Field | Value |
|---|---|
| Version | v0.169 |
| Project | Per Annum Sound |

## Decisions
Robert: animate the Christmas wreath; facts for the stations with a scene but no city, and Pittsburgh sports facts for The Fan; info panes for every station.

## Changes
- **The wreath lives.** It swings a little from its hook, the needles stir out of step, the bow's tails lift at the ends, a spark with a short tail runs round the band, and now and then a berry catches the light. The warm lights still fade on their own beats.
- **Scene facts.** Christmas Vinyl HD (10), The Fan (12, Pittsburgh sports), Ambient Sleeping Pill (8) and Nightride FM (8): click the scene in the margins for the next fact, drawn with the chosen reveal (TRACE, BEAM or FLAP) in the scene's own colours. All 38 were checked by web search; 4 were corrected (Mazeroski's is the only Game 7 walk-off homer, White Christmas credited to Guinness, Eno's liner notes dated 1978, LaGuardia's Marine Air Terminal). They live in `static/facts.js` as `window.SCENE_FACTS`; verdicts in `app/dev/scene_facts_checked.json`. Desktop only for now.
- **Info for every station.** The 16 NTS mixtapes had no description of their own, so About was empty unless the stream was playing. Each now has a one-line profile in `stations.yaml`. All 129 stations have info text.
- No station called Luma was found; asked Robert which he meant.
- Checked in the browser: the scene card draws in Christmas Vinyl's margin, the wreath draws without errors, and the facts file is served.
