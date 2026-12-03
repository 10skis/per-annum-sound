# 2026-12-03: Backdrop with weather and the city

| Field | Value |
|---|---|
| Version | v0.142 |
| Project | Per Annum Sound |

## Decisions
Robert: let the backdrop draw under weather (v0.141 rested it whenever the theme layer showed anything, which with live weather meant almost always), and put it above the city when both show.

## Changes
- The backdrop rests only under a scene (a special station's or a genre's); it draws with weather and with the city.
- With the city in the margins, the backdrop canvas moves over the theme layer (`.backdrop.over`, z-index 9 over 8), so its grid, globe and rulers lie over the skyline; its mask still keeps it off the console and list. Without the city it stays under the page as before.
- `themeScene` and `themeCity`, set by the theme layer, tell the backdrop what's showing.
- Checked at 1700 px: Radio Wave (Prague, a genre scene) rests the backdrop; NTS 1 (London, weather and city) shows it over the skyline; `selfTest.core()` clean.
