# Per Annum Sound: code guide

How the app is put together, where things live, how to add to it, and what the v0.140 code review found. Written at v0.140, updated at v0.141 (2026-12-03). Rules and traps that aren't about structure stay in [HANDOFF.md](../HANDOFF.md); what the app does for a listener is in [FEATURES.md](FEATURES.md).

## Overview

| Part | Where | What it is |
|---|---|---|
| The page | `app/static/index.html` (about 7,000 lines) | The whole front end: one HTML file with a head script, CSS, markup and one large script |
| Station data | `app/stations.yaml` | The only hand-edited data: groups, stations, places, codes, time zones |
| Build | `app/build_static.py` | Turns the yaml and the page into the static site in `app/web/` |
| Deploy | `.github/workflows/pages.yml` | Every push to `main` builds and publishes to GitHub Pages |
| Generated data | `app/static/worldmap.js`, `geo.js`, `local/*.json` | Map land, borders and rivers, and the LOCAL street maps |
| Server mode | `app/server.py` and friends | FastAPI plus MPD, kept from the cancelled Pi; not a target |

One page serves two modes. The build injects `window.PI_RADIO_STATIC = true` at `<!-- static-flag -->`; the `DATA` object then reads `stations.json` and NTS's public feeds directly instead of the server's `/api/*`. Everything the live site does runs in the browser.

## The page, in file order

Line numbers drift; search for the names.

### Head script: colour before first paint

| Name | What it does |
|---|---|
| `store` | JSON wrapper over localStorage, shared by the whole page. Keys all start `piRadio` |
| `avgOf` | The one averaging helper, used by displays, the map and scenes |
| `DISPLAY` | The single source of colour. Mode bases (Lunar, Eclipse, Solar), `TINTS` notch tables, OKLab mixing, `turn()` (amber to green), `STATION_PAL` (station themes), `CITY_PAL` (Pittsburgh). `set()` computes the palette and writes every colour token inline on `<html>`; `DISPLAY.ink` holds the applied colours for canvases, with `ink.v` bumped on every change |

### CSS

Tokens first, then each mode's canvas filters, then components in rough page order, the chamfer system, the display panel, and the desktop grid (`min-width: 960px`, three columns from 1280). Colours are tokens only; a hard-coded amber won't turn with the colour setting.

### Markup

Header, Output switch (hidden in the static build), presets and keys, art and Level (`.artcol`), dial, phone tuner, tape, now-playing strip, volume, the deck (spectrum screens and the map), the display panel, the board (`nav.list`), then the overlays: About, Your year, the sync dialog and help.

### Script

| Section | Key names | Notes |
|---|---|---|
| Data | `cachedJSON`, `LIVE_INFO`, `ntsFeed`, `STN`, `DATA`, `logLocalHistory` | `DATA` is the server/static switch. Live track info from KEXP, Airtime, radio.co, Radiocult |
| Art | `halftoneCanvas`, `ditherArt`, `sigilModel`, `drawSigilOn` (`sigilMatrix`, `sigilBehind`, `sigilRings`, `sigilMark`), `setArt` | Halftone in the browser, matching `art.py`. Sigils are drawn rings with the city code; `kind` (the genre theme) shapes the rings |
| Output and playback | `outputMode`, `setOutputMode`, `phonePlay`, `startTuning`, `act` | `act` is the single control path (play, toggle, stop, volume) for both outputs. hls.js loads from jsDelivr only for `.m3u8` streams |
| Readouts | `setLine`, `fitLine`, `drawSignal`, `drawProgress` | Marquee lines re-fit on resize |
| `render(s)` | `ui`, `renderListening`, `renderTransport`, `renderLines`, `renderTuning`, `renderVolume` | The hub for every state update: status, title lines, art, dial, tape, volume, row highlight, listening stats. `ui` (made first, so `render()` can run early) holds the listening session, dial, tape and tuner drags, sleep timer, presets, hearts and the board's view |
| Board | `stationGroup`, `build`, `searchStations`, `loadSchedule`, `loadRecent` | `STATION[id] = {st, group, el}`, and `order` (dial order) |
| Controls | dial, `haptic`, `previewDial`, `stepPlay`, presets, favorites | `previewDial` buzzes and redraws the tape, so callers don't |
| Sync | `pack`, `unpack`, `syncLink`, `readSync`, `syncFromAddress` | deflate-raw plus base64url in `#sync2=`; `#st=` tunes to a station |
| Sort | `family`, `viewBuckets`, `splitColumns`, `setView` (families come with each station from `catalog.py`) | Moves the same row elements between `#colsMain` and `#colsAlt` |
| Sleep and display | `cycleSleep`, `setDisplay`, `crossFade`, `setMode3` | `crossFade()` wraps the browser's view transition for station themes and mode changes |
| Keys | `KEYS` | One table drives both the keyboard and the help panel |
| Tape and dial | `GLYPH_ART`, `glyphNudge`, `DIAL_GLYPHS`, `buildTapes`, `drawRing` | Group bands on the tape are `.tband` |
| Map | `RANGES`, `decodeLand`, `buildCities`, `mapBaseLayer`, `drawMap` (`drawMapCorners`, `mapClusters`, `drawMapMarkers`, `drawMapLabels`, `drawLocalNote`), `zoomStep`, `mapXY` | The base layer is an offscreen dot grid cached by key. Map canvases use fixed colours, never the tokens |
| LOCAL | `localState`, `drawLocalBase` | Lazily fetches `static/local/<slug>.json` |
| Pin field | `mapPointer`, `pinsTick`, `pinH`, `mapPins`, `mapBlinkStep` | Springs under the pointer, ripples on the bass |
| Galaxy | `buildGalaxy`, `drawGalaxy`, `galaxyHit` | A polar light table built once, sampled on a fixed grid |
| Art motion | `shimmerSoon`, `dotModel`, `drawArtDots`, `DOT_STYLE` | Ripples read the halftone's dots back from the image; genre dot styles (rave, xerox) |
| Level | `LEVEL_DISPLAYS` (`{ name, draw }`), `drawLevel`, `drawTrace`, `drawMeter`, `drawNeedle`, `drawLoudness`, `drawGonio`, `drawPhosphor`, `drawFluid`, `drawReels` | `placeLevel` moves the panel beside Spectrum on phones |
| Fit | `fitDesktop`, `scaleOf` | CSS zoom down to 70%; pointer maths divides by `scaleOf(el)` |
| Signal panel | `drawNext`, `logTrack`, `nearbyChips`, `sunTimes`, `dayNight`, `listenStats` | `fitNext` drops sections from the bottom |
| Crate, About, year | `toggleCrate`, `openTrackMenu`, `openAbout`, `logYear`, `openWrap`, `stationLink` | The year log is the one record of listening time |
| Spectrum | `visLevels`, `simLevels`, `VIS_DISPLAYS` (`{ name, draw, dim }`; `VIS_MODES` is its names), `drawVisScreen`, `visLoop`, `FRAME_LAYERS` | `visLoop` is the one animation loop; it runs each layer in `FRAME_LAYERS` (both screens, Level, sigil, art dots, map, backdrop, station theme, city band) behind a guard. `visDt` is the frame's length in seconds, for easing |
| Backdrop | `bd`, `drawBackdrop`, `backdropGrid`, `backdropGlobe`, `backdropMask`, `backdropWaves`, `backdropCrosshairs`, `backdropRings`, `backdropRulers`, `bd*` helpers | Throttled to about 30 fps; grid cached; a live mask carves out the console. The parts take the frame `F` |
| Scenes kit | `dots`, `SPRITES`, `FX` (snow, rain, stars, clouds, fog, club, street, ambient, city), `localSun`, `ground` | Every effect takes the environment `e` and its own state object |
| Skyline shapes | `SKY_SHAPES` | About 100 path functions, one per landmark, building or landform |
| City layer | `CITY_PLANS`, `buildCity`, `CITY_LIFE`, `MOTION`, `SHAPE_LIFE`, `FX.city`, `drawCityBand`, `drawCityWings` | See below |
| Holidays | `HOL_INK`, `HOL_MOVING`, `holOn`, `holActive`, `HOL_FX`, `HOLIDAYS` | See below |
| Themes | `SPECIAL_THEMES`, `GENRE_THEMES`, `drawStationTheme` | One overlay canvas; layers drawn city, then scene, then weather |
| Weather | `weatherAt`, `skyOf`, `drawWeather`, `tintFor` | Open-Meteo, no key, cached 15 minutes per station |
| Startup | `build().then(...)` | Presets, view, tapes, land, cities, map range, last station, `visLoop`; polling every 3 s (state), 15 s (recent), 60 s (schedule) |

## The city layer

A plan becomes dots once per size and place; everything else happens per frame.

| Step | Where | What happens |
|---|---|---|
| Plan | `CITY_PLANS[city] = { L: [...], R: [...] }` | Each item is `[shape, x, width, height, windows, name, opt]`: x and width as fractions of the margin, height of the city's; `opt` takes `{ front }` and `{ lift }` |
| Build | `buildCity(e, name, hz, scale)` | Draws each item into a mask (body, windows, front, land, snow), samples a 4 px grid (3 px in the band) and classes each cell: edge, wall, win, front, or a terrain kind. Moving shapes (`MOTION`) become their own sprites; neon shapes (`OWN_CELLS`) get a rim. Returns `{ cells, marks, movers }` |
| Frame | `FX.city(e, st, hz, scale)` | Rebuilds when the size or city changes; works out `s` (time, night, fade, wind, hours since sunset, horizon); then draws holidays behind, the old city fading, eased windows, the city and its movers, aviation lights, `CITY_LIFE`, `SHAPE_LIFE`, holidays in front, and landmark names |
| Band | `drawCityBand`, `drawCityWings` | Under 110 px of margin, or on a phone, the city draws along the bottom of the now-playing panel; the wings carry its outskirts into the margins |

### Adding to it

| To add | Do this |
|---|---|
| A city | A row in `CITY_PLANS`. Landmark names must match exactly anywhere they're used (life, holidays) |
| A shape | A path function in `SKY_SHAPES`. Terrain also needs a `NATURE` entry (`peakX`, `rise`); a landmark on a hill a `TERRAIN_BASE` entry (`peakX`, `shape`) |
| A moving shape | `MOTION[shape]` returning `{ dx, dy, sway, moving }` for this frame |
| Lights on every landmark of a shape | `SHAPE_LIFE[shape](e, m, P, s)`; `m.o` is a mover's offset this frame |
| One city's own life | `CITY_LIFE[city](e, C, P, s)` |
| A holiday | A row in `HOLIDAYS[city]`: `[name, when, effect, options]`. When is `"MM-DD"`, a range `"MM-DD..MM-DD"` (can wrap the year) or a rule: `{ nth }`, `{ table, span }`, `{ easter }`, `{ orthodox }`, `{ before }`. Options: `at` (hours), `midnight`, `k` (how big), `from` (where fireworks go up), `on` (a landmark), `colours` |
| A holiday effect | `HOL_FX[name] = { back, draw }` and a default time in `HOL_WHEN` |
| A lunar date | `HOL_MOVING`, which runs out after 2030 |

## The rest of the repo

| File | What it does |
|---|---|
| `catalog.py` | Loads the yaml, fills each station's place, time zone, position, city, code and genre family (`FAMILIES`), regroups radio by sound for the board (`BOARD`), and sorts each group by place, then name, Online last: the dial order |
| `build_static.py` | Recreates `web/`, writes `stations.json`, pre-renders logos from hosts that block browsers (`art.py`), injects the static flag, copies icons, map data, LOCAL maps, the manifest and `sw.js` |
| `art.py` | Halftone and 1-bit logo rendering with Pillow and numpy; the sigil for server mode. Mirrors the page's JS |
| `static/sw.js` | Service worker: network first, cache on failure. Precaches the shell; caches fonts, NTS data and art, and LOCAL maps once opened; never audio |
| `make_map.py` | `worldmap.js` from Natural Earth 1:110m land, run-length encoded |
| `make_geo.py` | `geo.js`: borders, state lines, rivers and lakes clipped to the USA and EUROPE ranges (its `BOXES` must cover the page's `RANGES`) |
| `dev/make_local.py` | `static/local/<city>.json` from OpenStreetMap via Overpass; `--span` for a tighter area |
| `make_icons.py`, `dev/icon.js` | The app icon, drawn by the page and saved back |
| `dev/check_streams.py` | Validates the yaml and fetches the start of every stream |
| `dev/selftest.js` | `selfTest.core()`, `.play()`, `.layout()` in the built page |
| `server.py`, `player.py`, `nts.py`, `vis.py`, `run.sh` | Server mode: FastAPI on :8080, MPD or a silent mock, live FFT from MPD's FIFO |

## Testing

| Check | How |
|---|---|
| Page | Build, serve `web/` on port 8091 (restart the server after each build), copy `dev/selftest.js` to `web/_selftest.js`, load it, run `selfTest.core()`; delete the copy before committing |
| Streams | `.venv/bin/python dev/check_streams.py` from `app/` |
| City and holidays | In the page, override `localDay` and `localSun`, build a canvas environment and call `FX.city` (the v0.139 update shows the harness). Animation needs frames drawn at chosen times: a hidden pane pauses `requestAnimationFrame` |

## Code review, v0.140

Five passes over the whole repo, checked against the code. "Fixed" went in with v0.140; the rest are open.

### Fixed in v0.140

| Finding | What changed |
|---|---|
| Sigil rings drawn twice | The v0.31 plain-amber pass still ran after the themed one added in v0.113, painting over genre colours (the Christmas sigil's berries, Ambient's fade). Removed |
| Double buzz on the dial | Dragging or scrolling the dial vibrated twice per station and redrew the tape twice |
| Tape bands used the switches' class | `.seg` on the tape's group bands picked up switch styles; now `.tband` |
| Duplicate helpers | Six local copies of an average now use `avgOf`; the grid-cell hash is one `hash2` |
| Dead code | An unused backdrop field, `s.lvl`, the `--wide` token, an unmatched `.group h2` rule, needless `typeof` guards, `resume()` in the server's players, unused parameters in `drawFluid` and `make_local.py` |
| Stale comments and docs | Presets 1-6 (there are 12), the galaxy as the fourth range, the signal panel hiding, the Hip-hop skyline and `SKY_SHAPES` headers describing code v0.128 replaced, a garbled terrain comment, the README's Pi plans, Netlify references, the OLED note in `art.py`, setup now `pip install -r requirements.txt` |

### Decided in v0.141

| # | Finding | What was done |
|---|---|---|
| 1 | One error in any drawing layer stopped every animation | `visLoop` asks for the next frame first; each layer in `FRAME_LAYERS` is guarded, and a failing one is reported once in the console and skipped |
| 2 | Older displays eased per frame, so 120 Hz screens ran them twice as fast | `visDt` (seconds since the last frame) drives the level fall-off, the simulation's decay, the VU needle and the Mirror peaks |
| 3 | The WEATHER key also hid the city | A CITY key of its own in Station themes; it hides the city in every scene, the band and the wings |
| 4 | The backdrop drew under every scene | It rests under a scene; with weather it draws as before, and with the city it lies over the skyline (v0.142) |
| 5 | Server mode serves only the cancelled Pi | Kept as is: it costs nothing on the live site |
| 6 | CI ignored the pinned versions | `app/requirements-build.txt` (four pinned packages) is what CI installs; `requirements.txt` adds the server's |
| 7 | Weather tints sit outside the colour tokens | An agreed exception, noted in HANDOFF and beside `WEATHER_TINTS` |

### Structure pass (2026-12-05)

Refactors with no change a listener or viewer would see, one commit per row on the `structure-pass` branch. Checked after each row with `selfTest.core()` and a pixel fingerprint: the clock and `Math.random` frozen, then every city scene (8 dates, with weather), the holiday cities on their holiday nights, the sigils in every kind and dot style, every map range, the backdrop (with a tune's rings), all 20 displays and every station palette over every mode, hashed before and after. All matched.

| Area | Result | What changed |
|---|---|---|
| Map pointer events | Done | One handler per pointer event on the map and a `mapXY(e)` helper |
| Long functions | Done | `drawMap` calls `drawMapCorners`, `mapClusters`, `drawMapMarkers`, `drawMapLabels`, `drawLocalNote`. `drawBackdrop`'s closures are top-level `bd*` helpers taking the frame, its parts `backdropGrid`, `backdropGlobe`, `backdropMask`, `backdropWaves`, `backdropCrosshairs`, `backdropRings`, `backdropRulers`. `drawSigilOn` keeps its signature and calls `sigilMatrix`, `sigilBehind`, `sigilRings` (`sigilMark` for dot styles). `render()` calls `renderListening`, `renderTransport`, `renderLines`, `renderTuning`, `renderVolume` |
| Early state | Done | `ui`, made first, holds `listen`, `drag`, `tuneEdit`, `tapeDrag`, `sleep`, `presets`, `favs`, `view`, `favOnly`; `selftest.js` reads `ui.presets` |
| Repeated city maths | Done | `markNamed`, `nightAmount(sun, edge = .06)`, `windowsLit`, `beaconAlpha`, `makeEnv`. Yumi Co. Radio's scene keeps its `.08` as `nightAmount(sun, .08)` |
| Holiday effects | Partly | `lamps` draws candles only when asked; Nauryz (Almaty, Bishkek), Ramadan and Tabaski (Dakar) now say `candles: 1`. Sub-effects are not expanded: fireworks and sky lanterns are back-layer effects drawn from inside front-layer ones (Diwali, Orthodox Easter, Loy Krathong), so expanding them would move them behind the skyline. That fix is a visible change, for Robert to decide |
| Two seasonal systems | Skipped | Austin's bats and grackles fade on hours since sunset rather than a time window, and draw before `SHAPE_LIFE` while front holidays draw after it; as `HOLIDAYS` rows they would draw in a different order |
| Shape tables | Done | `NATURE` entries are `{ peakX, rise }` (`NATURE_RISE` is gone); `TERRAIN_BASE` entries `{ peakX, shape }`; `STATION_PAL` entries `{ bg, screen, amber, mid, dim, ghost, gglass, line, hueTurn }` via `stationPal()` |
| Naming | Partly | `mode` is `outputMode` (`setOutputMode`, `drawOutputMode`); `mapLens` is `mapPointer`; `mapLensStep` is `mapBlinkStep`. `st` is left: it is the station in about 400 places and an effect's state across `FX` and the scenes, too many to rename safely by hand |
| Displays | Partly | `VIS_DISPLAYS` of `{ name, draw, dim }` and `LEVEL_DISPLAYS` of `{ name, draw }` (the Level branches are now `drawTrace`, `drawMeter`, `drawNeedle`, `drawLoudness`); `VIS_MODES` and `LEVEL_MODES` remain as the names. Per-screen state is not done: Spectrum's peaks and VU's needles are shared by both screens, so splitting them would change a display shown on both |
