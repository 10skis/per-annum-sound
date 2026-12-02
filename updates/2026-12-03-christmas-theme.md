# v0.109: Station themes, Christmas

**Date:** 2026-12-03
**Project:** Per Annum Sound

## What changed
- **Station themes.** A station can dress the whole console while it's tuned. Each theme has a palette in the CSS (`[data-station-theme]`, winning over the display mode's colours only while it's on, so the mode's own settings are never changed) and draws on its own overlay canvas, and over the map if it likes. Display → Station themes ON/OFF (on by default); OFF, or tuning away, puts the normal look straight back. The registry is `STATION_THEMES`, keyed by station id.
- **Christmas Vinyl HD** is the first: a red chassis with green lights (the canvases take the colour setting's green turn); snow falling over the page; a garland of swags hung just above the console, bulbs twinkling in turn, bows where the swags meet; pixel trees with twinkling ornaments and a snowman in the margins on wide screens; Santa's sleigh and Rudolph (nose blinking) flying east across the map every half a minute, drawn over the map in their own colours. Still for reduced motion. Phones get the palette, snow and garland.
- Snoopy and Woodstock left out: they're Peanuts characters and the site is public. An original winter dog and bird could stand in; Robert to decide.

- While a theme is on, the Display panel says so: the mode and colour controls still save, and take effect when you tune away or turn themes off.
- VU (v0.108 follow-up): with VU on both screens the needles eased twice a frame; they now move once.

## Why
- Robert asked for a Christmas easter egg on that station, made toggleable, as the first of themed stations.

## Verified
- Desktop 1600 x 900 and phone: palette, snow, garland clear of the header, trees and snowman, Santa visible on the map in red. Turning themes off and tuning away both restore the display mode as it was (checked from Eclipse). No console errors.
- A separate review found five issues, all fixed and retested: Santa kept flying with reduced motion on; the overlay kept its memory after tuning away; the snow fell twice as fast on 120 Hz screens; the browser and iPhone status bar kept the mode's colour; the Display panel's controls looked dead during a theme (now explained by a note). Plus the shared VU needle above.
