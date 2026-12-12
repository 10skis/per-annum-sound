# Per Annum Sound: restart brief

Paste the block below into a new Claude Code chat (working directory `~/Documents/per-annum-sound`).

```
Picking up Per Annum Sound, my internet-radio web app, in ~/Documents/per-annum-sound. Read HANDOFF.md, the top of VERSION_CONTROL.md and NEXT_SESSION.md "Up next". Don't read every update file, and don't read all of app/static/index.html: grep for what you need (CITY_PLANS, SKY_SHAPES, CITY_LIFE, SHAPE_LIFE, MOTION, HOLIDAYS, HOL_FX, FX.city, buildCity).

Where it stands: v0.196 is live at https://10skis.github.io/per-annum-sound/ with 135 stations. Every push to main publishes it. The Raspberry Pi is cancelled; the web app is the product.

How I want to work: build straight into the app, check it in the browser, push and revise. Retro-analog, tactile, alive: things should move with real time, weather and the music, never feel like an overlay. Keep replies short and save credits: targeted greps, no full-file reads, one browser check per change.

First: whatever I say; otherwise "Up next" in order.
```

## Up next
Rewritten from `TODO.md` at every wrap-up (since v0.181), so it never lags behind.

1. **Look at the panel's floor on the Mac** (recent tracks, the dimmer sky strip, the fact teleprinter on trackless stations; wide screens only); tune or keep.
2. **Try the North Pole style maps in practice** with `?maps=np` (remembered on the device; `?maps=` to go back); keep, tune or drop. Then the visualisers' look follows the maps.
3. **Look at the reworked visualisers** (1, 3, 5, 6, 8, 9, 10, 11) on the Mac and phone; click a visualiser to step through them.
4. **Try the reconnect on the phone:** airplane mode for a few seconds mid-play; it should say RECONNECTING and come back.
5. **Look over v0.173 to v0.196 on the Mac and iPhone,** including the off-the-map LOCAL charts and Santa's new team.
6. **Draw city plans for Ibiza, Toronto and Birmingham,** new with the house stations; their skylines are generic for now.
7. **Restore The Pit when NTS brings it back** on mixtape34 (Xmas Crackers holds it for the season); the scene and facts are still in the code.

## Where things are

| Field | Value |
|---|---|
| Version | v0.194 (2026-12-08) |
| Live site | https://10skis.github.io/per-annum-sound/, deployed on every push to `main` |
| Rules and traps | `HANDOFF.md` |
| History | `VERSION_CONTROL.md`, `updates/` |
| Open to-dos | `TODO.md` |
| Local preview | `cd app && .venv/bin/python build_static.py`, then `python3 -m http.server 8091 --directory web` (restart it after each build: the build replaces `web/`) |
| Self-test | copy `app/dev/selftest.js` to `app/web/_selftest.js`, load it in the page, run `selfTest.core()`; delete the copy before committing |
| City gallery | in the page: build each city with `buildCity({W, H, u: {left: W/2 - 4, right: W/2 + 4, top: 0}, outside: () => true}, name, H - 6, .85)` and draw `C.cells` side by side to review skylines |

## Last run (v0.173 to v0.194, 2026-12-05 to 08)

| Version | Change |
|---|---|
| v0.173 | Six genre dot styles, Irie's sea, the Christmas forest, structure pass |
| v0.174 to v0.175 | The Fan: Mellon Arena; stadiums moved into the band's gap |
| v0.176 to v0.177 | Fact card opens twice as fast; letters start while it opens |
| v0.178 | Sigil motifs for every genre and special station, on the #sigils sheet |
| v0.179 | Centre window so the quieter motifs read |
| v0.180 | AI protection: licence, noai tag, crawler block at 10skis.github.io |
| v0.181 | Jazz B and Talk B picked, ten motifs live; new Electronic, Ambient and Indie variants; Fan B, Yumi palm and VHS band reworked |
| v0.182 | Electronic C, Fan B, Indie A, Ambient B live; 80s VHS reworked |
| v0.183 | UX audit fixes: reconnect, NEXT on NO SIGNAL, storage kept, backup reminder, tap areas; Sleeping Pill filled out |
| v0.184 | Christmas sigil centre (three to pick), Santa's team, LOCAL charts for the online stations |
| v0.185 | Eight visualisers reworked on a groove model; Indie cassette behind the rings |
| v0.186 | Christmas sigil picked (village with garland); Classical's baton with a stave of notes |
| v0.187 | Visualisers calmed (no beat pulse), Spectrum finer, Tunnel fixed; Classical's wand removed; North Pole open water |
| v0.188 | Lissajous back to perforated dots |
| v0.189 | Displays on the map's grid (trial, off); North Pole-style maps mocked up; pole patch removed |
| v0.190 | Visualisers on the approved blueprint; North Pole maps behind ?maps=np |
| v0.191 | Electronic and Ambient motifs in cream, no Electronic pulse; Classical's baton glitch fixed |
| v0.192 | Margin facts close on any click |
| v0.193 | Recent tracks list and live sky strip on the panel's floor (wide screens) |
| v0.194 | Day sky strip unlit; fact teleprinter for stations without tracks |

## Worth doing next (Robert's call)

- Nine more dial glyphs so every station has its own.
- Open questions in `HANDOFF.md`: Oroko Radio's hiatus, the Chillhop name.
