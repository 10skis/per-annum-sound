# v0.173: structure pass, dot styles, Irie, forest, stadiums

| Field | Value |
|---|---|
| Date | 2026-12-05 |
| Version | v0.173 |

## What changed
- **Facts:** FUSE is the only reveal, its letters land about twice as fast. TRACE, BEAM and FLAP and their picker are gone.
- **StandBy:** STATION and SCENE; CLOCK removed.
- **The Fan:** Acrisure Stadium (ex-Heinz Field), PNC Park and PPG Paints Arena (Mellon Arena's successor) replace the generic light rigs: lit after dark, named on hover, two of them at the band's ends (`fanStadiums`).
- **Holidays:** `HOL_MOVING` runs to 2040 (sources in `app/dev/hol_moving_2031_2040.json`).
- **Themes:** the six approved genre dot styles on the sigil, halftone art and spectrum; Irie owns the margins (sea, sail, swaying palms, band); the Christmas forest, cleaned up.
- **Structure pass** (no visible change, pixel-fingerprinted before and after each row): map pointer events in one handler each; `drawMap`, `drawBackdrop`, `drawSigilOn`, `render` split into named parts; early `var`s into one `ui` object; city maths helpers (`markNamed`, `nightAmount`, `windowsLit`, `beaconAlpha`, `makeEnv`); explicit `candles`; shape tables with named fields; `mode` renamed `outputMode`, `mapLens` `mapPointer`; displays as one table. Skipped: Austin's seasons as rows, the `st` rename, per-screen display state (reasons in `docs/CODE.md`).
- **Notes:** "busy over empty" is now a design rule in HANDOFF; TODO has a Wishlist (live scores, Bogotá).

## Not checked
On a real iPhone or Mac.
