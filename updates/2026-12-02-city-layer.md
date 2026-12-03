# 2026-12-02: City layer for every station, Ambient scene

| Field | Value |
|---|---|
| Version | v0.114 |
| Project | Per Annum Sound |

## Decisions
Robert wants the location systems (city, weather, local time) and the genre systems (palette, dot, scene) to work together. The layering: weather over everything, the genre's scene in the margins, the city on the horizon in the genre's palette, and the backdrop grid only when nothing else shows. Ambient gets a real scene and keeps its colours. Paris and Tbilisi looked generic and static in the mockup, so every city is drawn and has some life. Robert also changed the workflow: for this kind of work, build straight into the app, push and revise live, instead of mocking up first (2026-12-02). He asked to keep pushing toward cutting-edge UI and UX.

## Changes
- City layer (`FX.city`, `CITY_PLANS`, `buildCity`): every station with a real place gets its city on the horizon; 36 cities, all with drawn landmarks from a shared kit in `SKY_SHAPES`. A place not listed grows a skyline from its name, with the name on the horizon. Shown with the WEATHER key (location); skipped for special stations and Hip-hop, which draws its own city in front.
- City life: windows by local time with a few switching to the music; aviation lights on the tallest tops after dark; a plane every 45 s; pointing at a landmark wipes in its name. Per city (`CITY_LIFE`): Eiffel beacon and the hourly sparkle in Paris, Tbilisi's cable car, TV tower lights and Bridge of Peace, the U1 over Berlin's Oberbaum Bridge, the London Eye and other wheels turning, Pittsburgh's Duquesne Incline, mast lights and bridge lights in Tokyo, New York, Sydney, Lisbon, Kyiv, Munich and Rotterdam.
- Ambient scene (`FX.ambient`, replacing `FX.aurora`): aurora in two depths, brighter with the music and strongest at night in the station's time; the city on the horizon; still water mirroring it in the margins; mist.
- Mockup kept for reference: `mockups/ambient-city.html`.
- Checked: all 36 cities build and draw without errors; `selfTest.core()` clean; renders of Tbilisi, Paris, Rio, Sydney and Seattle at 2400 px.
