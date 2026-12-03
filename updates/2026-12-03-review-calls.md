# 2026-12-03: Review calls

| Field | Value |
|---|---|
| Version | v0.141 |
| Project | Per Annum Sound |

## Decisions
Robert: do all seven open review findings as recommended in `docs/CODE.md`.

## Changes
- The animation loop asks for its next frame first, and each layer (`FRAME_LAYERS`) is guarded: an error in one is logged once and skipped, so the console keeps moving.
- The older displays ease by time (`visDt`), not by frame: the level fall-off, the simulation, the VU needle and Mirror's peaks now move the same on 60 and 120 Hz screens.
- CITY is its own key in Station themes (it rode on WEATHER). Off hides the city everywhere: margins, band, wings and inside genre scenes. X toggles all four. Stored with the other kinds; defaults on.
- The backdrop rests while the theme layer shows anything (a scene, weather or the city), as HANDOFF described.
- Server mode kept as is.
- CI installs the pinned `app/requirements-build.txt`; `requirements.txt` adds the server's packages to it.
- The weather wash is recorded as the one agreed exception to the colour-token rule.
- Checked: `selfTest.core()` clean with 129 stations; with one layer made to throw, the loop kept running; the CITY key toggles and the four keys fit the panel; the deploy run after the push.
