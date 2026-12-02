# v0.110: Themes for special stations, weather and genre

**Date:** 2026-12-03
**Project:** Per Annum Sound

## What changed
- **Dot-matrix art.** The Christmas trees, snowman, Santa's sleigh and Rudolph are redrawn the console's way: lit dots on a pitch with a soft glow, not solid blocks. The snow floor is a dotted strip.
- **Snoopy and Woodstock.** Snoopy lies on his red doghouse in a Santa hat, Woodstock perched on the roof, in the right margin of the Christmas theme. (They're Peanuts characters; Robert chose to include them knowing the site is public.)
- **Three kinds of theme**, each its own key in Display → Station themes (all on by default; all off is the normal look). The old single switch's OFF carries over as all three off.
  - **SPECIAL** (a station's own scene): Christmas Vinyl HD; Nightride FM, a purple chassis with pink lights and cyan lines, a neon grid floor running to the horizon, stars; Ambient Sleeping Pill, dim lavender on navy, a starry sky with the odd shooting star; Yumi Co. Radio, plum with peach and teal, a low halftone sun and a city skyline whose windows light up; Irie FM, deep green with gold, sun rays from the top corners and dot palms in the margins.
  - **WEATHER** (live, where the station is): from Open-Meteo, once a station has stayed tuned for a moment, kept 15 minutes. Rain, drizzle, snow, a storm's flashes, fog, clouds, stars on a clear night, floating light on a clear day; a readout in the margin's corner ("LONDON · DRIZZLE · 9°C"). Made-up places and stations with their own sky have none.
  - **GENRE** (a palette, sometimes a small effect): Electronic and club, violet with light bars pulsing on the beat beside the console; Hip-hop and grime, gold on black; Jazz, soul and global, blue with rising smoke; Indie and folk, cream with fireflies; Pop and oldies, pink on teal; Classical, brass on oxblood with dust in the light; Ambient and experimental, aqua with an aurora; Talk and news, ice on slate. Freeform and community and the NTS mixtapes keep the normal look.
- Everything stays off the console and list, holds still for reduced motion, and the phone gets palettes and the lighter effects (no margin scenes).

## Why
- Robert liked the Christmas content but not its blocky look, asked for Snoopy and Woodstock, and for themes A (special), B (weather) and C (genre) from the scope, all toggleable.

## Verified
- All 79 stations stepped through with no errors; every palette appears where expected (38 stations keep the normal look). Christmas, Nightride, Yumi, Irie, Classical and London's live weather checked on desktop, Yumi on a phone. Each key switches its kind off and is saved; Christmas falls back to its genre palette with SPECIAL off.
- The review agent hit the account's usage limit, so the review was done in the session against the same checklist: weather-only stations leave the display mode alone, the readout follows the tuned station, failed or slow fetches recover, all kinds off restores the look and frees the overlay, server mode is safe. It found the aurora, smoke and electronic pulse still moving under reduced motion; fixed.
- Once the usage limit reset, the review agent finished on the deployed v0.110 and found four small issues, fixed in a follow-up: changing Display during a theme reset the status bar's colour; a failed weather refresh threw away the last good reading; a hung request could stop a station's weather refreshing for the session (now a 10 s timeout); a partial reading could show "NaN°C". All 79 stations stepped through again with no errors.
- Open-Meteo answered for London (drizzle, 9 °C). Stepping through every station at once tripped its rate limit, so fetches now wait until a station has stayed tuned 1.5 s; stepping through all 79 again made no requests.
