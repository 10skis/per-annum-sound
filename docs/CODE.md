# Per Annum Sound: code guide

How the app is put together, where things live, how to add to it, and what the v0.140 code review found. Written at v0.140 (2026-12-03). Rules and traps that aren't about structure stay in [HANDOFF.md](../HANDOFF.md); what the app does for a listener is in [FEATURES.md](FEATURES.md).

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
| Art | `halftoneCanvas`, `ditherArt`, `sigilModel`, `drawSigilOn`, `setArt` | Halftone in the browser, matching `art.py`. Sigils are drawn rings with the city code; `kind` (the genre theme) shapes the rings |
| Output and playback | `mode`, `phonePlay`, `startTuning`, `act` | `act` is the single control path (play, toggle, stop, volume) for both outputs. hls.js loads from jsDelivr only for `.m3u8` streams |
| Readouts | `setLine`, `fitLine`, `drawSignal`, `drawProgress` | Marquee lines re-fit on resize |
| `render(s)` | | The hub for every state update: status, title lines, art, dial, tape, volume, row highlight, listening stats |
| Board | `stationGroup`, `build`, `searchStations`, `loadSchedule`, `loadRecent` | `STATION[id] = {st, group, el}`, and `order` (dial order) |
| Controls | dial, `haptic`, `previewDial`, `stepPlay`, presets, favorites | `previewDial` buzzes and redraws the tape, so callers don't |
| Sync | `pack`, `unpack`, `syncLink`, `readSync`, `syncFromAddress` | deflate-raw plus base64url in `#sync2=`; `#st=` tunes to a station |
| Sort | `FAMILIES`, `viewBuckets`, `splitColumns`, `setView` | Moves the same row elements between `#colsMain` and `#colsAlt` |
| Sleep and display | `cycleSleep`, `setDisplay`, `crossFade`, `setMode3` | `crossFade()` wraps the browser's view transition for station themes and mode changes |
| Keys | `KEYS` | One table drives both the keyboard and the help panel |
| Tape and dial | `GLYPH_ART`, `glyphNudge`, `DIAL_GLYPHS`, `buildTapes`, `drawRing` | Group bands on the tape are `.tband` |
| Map | `RANGES`, `decodeLand`, `buildCities`, `mapBaseLayer`, `drawMap`, `zoomStep` | The base layer is an offscreen dot grid cached by key. Map canvases use fixed colours, never the tokens |
| LOCAL | `localState`, `drawLocalBase` | Lazily fetches `static/local/<slug>.json` |
| Pin field | `mapLens` (the pointer), `pinsTick`, `pinH`, `mapPins` | Springs under the pointer, ripples on the bass |
| Galaxy | `buildGalaxy`, `drawGalaxy`, `galaxyHit` | A polar light table built once, sampled on a fixed grid |
| Art motion | `shimmerSoon`, `dotModel`, `drawArtDots`, `DOT_STYLE` | Ripples read the halftone's dots back from the image; genre dot styles (rave, xerox) |
| Level | `LEVEL_MODES`, `drawLevel`, `drawGonio`, `drawPhosphor`, `drawFluid`, `drawReels` | `placeLevel` moves the panel beside Spectrum on phones |
| Fit | `fitDesktop`, `scaleOf` | CSS zoom down to 70%; pointer maths divides by `scaleOf(el)` |
| Signal panel | `drawNext`, `logTrack`, `nearbyChips`, `sunTimes`, `dayNight`, `listenStats` | `fitNext` drops sections from the bottom |
| Crate, About, year | `toggleCrate`, `openTrackMenu`, `openAbout`, `logYear`, `openWrap`, `stationLink` | The year log is the one record of listening time |
| Spectrum | `visLevels`, `simLevels`, `VIS_MODES`, `VIS_DRAW`, `drawVisScreen`, `visLoop` | `visLoop` is the one animation loop: both screens, Level, sigil, art dots, map, backdrop, station theme, city band |
| Backdrop | `bd`, `drawBackdrop` | Throttled to about 30 fps; grid cached; a live mask carves out the console |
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
| A shape | A path function in `SKY_SHAPES`. Terrain also needs `NATURE` and `NATURE_RISE` |
| A moving shape | `MOTION[shape]` returning `{ dx, dy, sway, moving }` for this frame |
| Lights on every landmark of a shape | `SHAPE_LIFE[shape](e, m, P, s)`; `m.o` is a mover's offset this frame |
| One city's own life | `CITY_LIFE[city](e, C, P, s)` |
| A holiday | A row in `HOLIDAYS[city]`: `[name, when, effect, options]`. When is `"MM-DD"`, a range `"MM-DD..MM-DD"` (can wrap the year) or a rule: `{ nth }`, `{ table, span }`, `{ easter }`, `{ orthodox }`, `{ before }`. Options: `at` (hours), `midnight`, `k` (how big), `from` (where fireworks go up), `on` (a landmark), `colours` |
| A holiday effect | `HOL_FX[name] = { back, draw }` and a default time in `HOL_WHEN` |
| A lunar date | `HOL_MOVING`, which runs out after 2030 |

## The rest of the repo

| File | What it does |
|---|---|
| `catalog.py` | Loads the yaml, fills each station's place, time zone, position, city and code, and sorts each group by place, then name, Online last: the dial order |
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

### Open: owner's call

| # | Finding | Recommendation |
|---|---|---|
| 1 | One error in any drawing layer stops every animation: `visLoop` asks for the next frame last | Ask for the next frame first and guard each layer, so one bad scene can't freeze the console |
| 2 | Older displays ease per frame, not per second (Spectrum bars, VU, peaks), so on a 120 Hz screen they move twice as fast as on 60 Hz | Move them to time-based easing like the newer displays. This changes the feel on ProMotion Macs and iPhones |
| 3 | The WEATHER key also turns the city skyline on and off (except for Electronic, Hip-hop and Ambient) | Give the city its own key in the display panel, or put it under GENRE |
| 4 | The backdrop keeps drawing under every scene, though HANDOFF says it shows only when nothing else does | Skip it while a scene or city is showing; saves work every frame |
| 5 | Server mode (about 550 lines of Python plus the page's `/api` paths and `art.py`'s halftone) serves only the cancelled Pi | Keep for now unless you want it gone; it costs nothing on the live site |
| 6 | CI installs unpinned packages while `requirements.txt` is pinned, so a Pillow update could change baked logos silently | A small `requirements-build.txt` used by CI |
| 7 | Weather tints are see-through colours outside the `DISPLAY` tokens | Allow as a documented exception, or make them tokens |
| 8 | Structure: patched-on code worth a dedicated pass | See the list below |

### Structure pass (proposed)

These work today but are where the code reads as patched on. Each is a refactor with no change a listener would see.

| Area | Now | Better |
|---|---|---|
| Map pointer events | Three `pointermove`, two `pointerdown` and two `pointerleave` handlers, each partly mouse or touch, with the same position maths five times | One handler per event and a `mapXY(e)` helper |
| Long functions | `drawMap` (seven jobs), `drawBackdrop` (170 lines, a dozen closures rebuilt each frame), `drawSigilOn` (8 parameters, genre branches inline), `render()` | Split into named parts |
| Early state | Eight `var`s exist so `render()` can run before their line | One `ui` state object created first |
| Repeated city maths | "Find a landmark by name" in a dozen places; the night curve and window-light curve copied three times with drifting numbers (`.06` and `.08`); the aviation-light envelope twice; three environment objects built by hand with different fields | `markNamed`, `nightAmount`, `windowsLit`, `beaconAlpha`, `makeEnv` |
| Holiday effects | Composite effects call each other directly, so fireworks inside Diwali draw in front of the skyline; `lamps` picks candles when no other option is set, so a new option turns candles on by accident | Expand sub-effects in `holActive`; an explicit `candles` default |
| Two seasonal systems | Austin's seasons are code in `CITY_LIFE`; everyone else's are rows in `HOLIDAYS` | A dusk time window in `holActive` would let Austin's be rows too |
| Shape tables | `NATURE`, `NATURE_RISE` and `TERRAIN_BASE` are parallel tables read by index; `STATION_PAL` entries are arrays read by index | Objects with named fields |
| Naming | `st` is the station in some functions and a state object in others; `mode` is the output, `DISPLAY.state.mode` the colour mode; `mapLens` is the pointer since the lens was removed | Rename |
| Displays | Mode names and draw functions in two parallel lists; two state conventions (module globals and per-screen state) | One table of `{ name, draw, dim }`; per-screen state throughout |
