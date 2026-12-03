# 2026-12-03: City wings, a richer band, Pittsburgh in black and gold, Christmas in the band

| Field | Value |
|---|---|
| Version | v0.118 |
| Project | Per Annum Sound |

## Decisions
From Robert's 13-inch screenshot: the margins were empty and the band could be more refined and cutting edge. Pittsburgh stations should carry black and gold while keeping nods to their genre. On a narrow window Christmas's friends should move into the same band as the skylines.

## Changes
- Band: horizon lifted to 80% with the city mirrored in rippling water below a lit shoreline; a faint far row behind the landmarks (the band clears behind its cells so depth reads); soft ends into the panel.
- City wings (`drawCityWings`, `.city-wings`, under the page like the backdrop): with the city in the band, its outskirts carry on into both margins on the same horizon, lower and fainter toward the screen edges, windows by local time, a warning light on the tallest roof, a faint reflection.
- City colours (`CITY_COLOURS`, `[data-city]`): Pittsburgh's city layer is black and gold, the Three Sisters in their real gold; around the console the page goes near-black with gold panel lines. The genre keeps its lettering, displays and scene.
- Christmas: the friends (`xmasBuddies`) are shared between the margins and a band of their own (`band` on a special theme), with snow falling onto a snowy floor, when the margins are too narrow.
- Checked: `selfTest.core()` clean; band and wings measured in the page at 1470 x 830 for WZUM and Christmas Vinyl.
