# 2026-12-04: Phone housekeeping

| Field | Value |
|---|---|
| Version | v0.164 |
| Project | Per Annum Sound |

## Decisions
Robert: on the phone, the North Pole's Christmas lights stutter when scrolling, the tuner doesn't move fluidly, tapping the station number should let you type one, and the continent key should step on a tap rather than open a list. Then a wider pass of modern app comforts (proposed, not built yet).

## Changes
- **Lights on scroll.** The garland over the console and the snow on its lid were drawn on the fixed full-screen scene layer at about 30 fps, placed from the console's position on screen. Scrolling moves the console at the screen's rate, so the lights caught up a frame late and stuttered. They now draw on a small layer that sits in the page over the console's top edge (`themeTopCtx`, `.theme-top`), in the same screen coordinates, so they scroll with the console. It follows the scene layer's fade and hiding. The city band's 30 fps throttle now allows for frame jitter (at 120 Hz the old 33 ms cut-off skipped every other frame).
- **Tuner tape.** Follows the finger to the pixel (it used to jump a station at a time behind a .35 s ease), keeps going when flicked, slows on the dial's fast-then-settling curve and lands on a station; each station it passes ticks the haptic. Gives a little past either end and springs back. A tap while it's running catches it. Same on the desktop tape.
- **Type a station number.** Tapping the phone readout raises the number pad; the digits show in the LED readout with a blinking cursor, the name previews as you type, and it tunes when you pause (1.2 s) or at once when no further digit could make a station. Go tunes, Esc or tapping away with nothing typed leaves it; a number past the last station says so. PLAY/STOP above stays the way to start and stop.
- **Continent key on phones.** Each tap moves to the next continent (USA, Europe, Asia, Africa, Latin America, Oceania), no list. The first tap from another range opens the continent it names. Desktop keeps the list.
- Checked at 375 px and 1440 px: garland layer moves with the page, typed entry (valid, too high, Esc, auto-tune), tape drag and fling, continent cycling, no page overflow.
