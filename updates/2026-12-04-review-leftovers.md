# 2026-12-04: Review leftovers

| Field | Value |
|---|---|
| Version | v0.161 |
| Project | Per Annum Sound |

## Decisions
Robert: get to all the items the v0.160 review left open. Two were kept as they are: the map following the station's continent (what he asked for; a hand pick holds until the next tune) and Bogotá's unused place and street map (ready for a Bogotá station).

## Changes
- **Weather per place.** Cached by the station's location, not the station, so another station in the same city has its weather, tint and temperature at once instead of fading out and back.
- **No city rebuilds on scroll.** Cells behind the console are skipped as they're drawn rather than left out when the city is built, so the city's key no longer includes the console's position. Scrolling rebuilt the whole city every frame (five full-screen masks and the windows reset to dark); now it rebuilds only on a resize or a new city. The wings keep their buildings relative to the horizon for the same reason.
- **One palette** for the city, the band and the wings (`cityPal`): the slim band and the wings now carry a city's own colours (Pittsburgh's gold) and follow display changes. The wings' windows and lights fade in at dusk like the city instead of switching.
- **Per-frame costs.** The city's cells are grouped by kind when it's built (edges, windows, trees), so holiday lights, lamps, pumpkins, petals and bridge lights loop over the cells they light, not all of them. The console test that every scene dot runs is unrolled. The aurora skips the middle the console hides.
- **Lunar dates** can hold two in a year: Ramadan begins on 5 January and again about 26 December 2030.
- Checked at 1800 x 1000: `selfTest.core()` clean; scrolling the page rebuilt the city zero times; Ramadan on in January and late December 2030, off in July; no layer failures.
