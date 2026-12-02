# v0.105: Favorites, filter, per-mode display

**Date:** 2026-12-02
**Project:** Per Annum Sound

## What changed
- **Favorites.** A pixel heart at the end of every station row, outlined when off and lit when on. The presets are hearted the first time; saving a preset hearts its station; any heart can be taken off. Kept on each device (`piRadioFavs`).
- **Filter.** A FILTER key beside search opens a panel like Display's. Sort: Group (the board as built), Genre, Place, A–Z, Recent. Show: All or Favorites. It works with search, and the key shows the sort and a heart when either is set.
  - Genre folds the 46 free-text genres into ten families (Electronic and club, Hip-hop and grime, Jazz soul and global, Indie and folk, Pop and oldies, Classical, Ambient and experimental, Freeform and community, NTS mixtapes, Talk and news).
  - Place: London on its own (26 stations), then regions from each station's time zone, then Off the map for the fictional places.
  - A–Z and Recent split into letter runs so the three columns balance; columns are cut for the shortest longest column.
  - Rows move between views rather than being copied, so what's on, the playing marker and the hearts follow them. The NTS schedule goes under NTS 1's section.
- **Display modes are independent.** Lunar, Eclipse and Solar each keep their own brightness and colour (tint already was). Existing settings seed all three.
- **Overlap check.** No UI overlaps on desktop (1024 to 1920 wide) or phones (320 to 430, plus landscape), stopped or playing. The one clip was the tuner tape's NTS LIVE label in its two-station band, which now reads NTS.
- **Backdrop mockup.** `mockups/backdrop.html`: five subtle backdrops for the space around the console on a wide screen (Graticule, Signal, Globe, Rulers, Glyphs), with a strength slider and a NEXT key to see Globe and Rulers follow the station. Not built into the app.

## Why
- Robert asked for favorites with a filter next to search, independent display modes, a clipping check and a backdrop mockup, and for a review before deploying.

## Verified
- Every view holds all 79 stations exactly once; returning to Group restores the board exactly, schedule included; search and Favorites combine; display modes keep separate values. No console errors.
- A separate review of the diff found three bugs, all fixed and retested: a quick second sort could be overwritten by a slow Recent; Favorites-only hid the NTS schedule and stopped groups collapsing; the schedule was unreachable outside Group. Recent now updates as stations are played.

## Next steps
- Pick a backdrop, and check the phone. See `TODO.md`.
