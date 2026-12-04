# 2026-12-04: Phone gestures, fact reveals

| Field | Value |
|---|---|
| Version | v0.168 |
| Project | Per Annum Sound |

## Decisions
Robert's list after using v0.167 on the phone and Mac. Landscape standby, the wreath, scene facts and The Fan's facts follow in the next version.

## Changes
- **Docked player swipes.** Flick it left or right to change station; the name slides in from the side you flicked.
- **Help panel** fits the screen and scrolls; tighter type on phones. About and the other cards scroll too.
- **Sigil gestures.** On a phone a tap on the art opens About, a hold (480 ms, with a tick) stills its motion. On a computer a click on the sigil's city code opens About (the pointer turns to a hand there); elsewhere a click holds as before.
- **Station name opens About** on both; hold the name to still its scroll.
- **Volume.** iPhones are now detected properly: iOS reads the volume back but the speaker ignores it, so the bar gives way to the hardware-buttons note. Elsewhere the slider moves in steps of 1, the sound follows the finger at once, one tick per lit segment, and full reads FL instead of stopping at 99.
- **Board on phones.** An open group scrolls on its own (up to 58% of the screen tall), so a long list doesn't drag the page.
- **Fact reveals.** Three to pick from under Display → Landmark facts: TRACE (a CRT line opens into the card, letters strike hot and cool like phosphor, a cursor waits at the end), BEAM (light rises from the landmark, words surface out of a glow), FLAP (letters spin through glyphs and land left to right). Each has an exit instead of vanishing. TRACE is the default.
- Help list and `docs/FEATURES.md` updated for the new gestures.
- Checked in the browser at phone and desktop sizes: swipe changes station, help scrolls, all three reveals run without errors.
