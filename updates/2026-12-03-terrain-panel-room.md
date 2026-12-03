# 2026-12-03: Terrain with form, more room for the city band

| Field | Value |
|---|---|
| Version | v0.122 |
| Project | Per Annum Sound |

## Decisions
Robert asked to free height in the now-playing panel so the city band has more room: Cashmere's recent shows as a sideways-scrolling row, and NTS without the empty space in the middle. He also asked for hills and mountains that read as terrain, not blobs.

## Changes
- Recent tracks (stations that publish what's playing): one row, up to six tracks, which runs sideways only when it's wider than the panel and pauses on hover.
- NTS: the "N MIN LEFT" line under the progress bar is hidden when the schedule shows, since the current show's block already says it. The schedule now sits right under the bar.
- Terrain: peaks have a ridgeline with shoulders and a false summit, and hills a long back with an off-centre crown. Both draw as terrain rather than a wall: a bright ridgeline, snow on the taller peaks, hatching on the lit face that thins with depth, sparser hatching on the shadow face, and trees stippled over hills. Their height is capped against their width, so they stay mountains in a narrow margin instead of turning into spires.
- Checked: `selfTest.core()` clean. Vancouver at 1680 x 1000 shows the North Shore peaks with snow and shoulders. Cashmere at 1440 x 900 with five tracks scrolls in one row. On NTS 1 the line is hidden and the gap is gone.

## Follow-up: phones
Robert asked for the phone check. On a phone the city band had been 3 px tall and switched off since v0.120, because the strip is only as tall as its text and the band only uses space under it. The strip now adds 72 px of floor for the band on phones, so the band is 52 px tall at 375 x 812. At that size hatching broke the mountains into outlines, so in the band they draw as two solid faces, lit and shadow. Checked on Vancouver; `selfTest.core()` clean.
