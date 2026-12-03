# 2026-12-03: Night scenes, map lens, title face

| Field | Value |
|---|---|
| Version | v0.124 |
| Project | Per Annum Sound |

## Decisions
Robert asked for Nightride FM and Ambient Sleeping Pill to move more, a slight fluid zoom around the cursor on every map view with a blink when a station is clicked, and the brand title redone to match the rest ("it looks like a placeholder").

## Changes
- Nightride FM: a striped synthwave sun with bands sliding down into the horizon (in the left margin on wide screens, centred in the band), a wireframe ridgeline drifting behind, the grid floor's speed following the music's level, and cars on the outer lanes, headlights coming and tail lights going.
- Ambient Sleeping Pill: a long-exposure sky turning once every 40 minutes round a pole above the screen, each star trailing; the moon in its real phase for today with a halo; low mist in two layers that breathes about six times a minute.
- Maps (World, USA, Europe, Local, Galaxy): a soft barrel lens about 46 px across follows a mouse pointer, easing in and out, sampled smoothly; off while dragging, and not on touch. Clicking a station dot gives three quick blinks and a square ring opening out.
- Title: PER ANNUM SOUND now in VT323 at 22 px with the console glow; Michroma is no longer loaded. HANDOFF's type rule updated.
- Checked: `selfTest.core()` clean; both scenes at 1680 x 1000; lens active over Europe; blink fired selecting Bethlehem; title in the header.
