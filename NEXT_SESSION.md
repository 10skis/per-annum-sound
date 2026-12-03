# Per Annum Sound: restart brief

Paste the block below into a new Claude Code chat (working directory `~/Documents/per-annum-sound`) **at or after 12:51 pm EST on 2026-12-03**. Nothing below should start before then: credits are low until that time.

```
Picking up Per Annum Sound, my internet-radio web app, in ~/Documents/per-annum-sound. Read HANDOFF.md, the top of VERSION_CONTROL.md and NEXT_SESSION.md "Up next". Don't read every update file, and don't read all of app/static/index.html: grep for what you need (CITY_PLANS, SKY_SHAPES, CITY_LIFE, FX.city, buildCity).

Where it stands: v0.135 is live at https://10skis.github.io/per-annum-sound/ with 129 stations. Every push to main publishes it. The Raspberry Pi is cancelled; the web app is the product.

How I want to work: build straight into the app, check it in the browser, push and revise. Retro-analog, tactile, alive: things should move with real time, weather and the music, never feel like an overlay. Keep replies short and save credits: targeted greps, no full-file reads, one browser check per change.

First: finish the LOCAL street maps (see "Up next" 1), then animate the city symbols ("Up next" 2).
```

## Up next

1. **Street maps (LOCAL).** A bake of the new cities was running when the last session closed (`cd app && .venv/bin/python -u dev/make_local.py`, which skips cities already done). Check `app/static/local/` for which exist, rerun it for any still missing, then retry Hong Kong and Lima, which the overloaded Overpass servers skipped: first at normal size, then zoomed in with `.venv/bin/python dev/make_local.py --span .06 "Hong Kong" Lima`. Rebuild, run `selfTest.core()`, commit the new `app/static/local/*.json` and the `dev/make_local.py` `--span` change, push. Robert approved pushing the maps.
2. **Animate the city symbols.** Approved by Robert 2026-12-03 ("Let's plan to animate these features"). The v0.135 shapes are static. Prefer life keyed by shape (every lighthouse, every streetcar) over one city at a time, in `CITY_LIFE` style, eased and on local time:
   - Lighthouses (Accra, Havana, Dakar, Tangier, Lima, Kauaʻi, The Hague, Cape Town): a beam sweeping after local dusk.
   - Streetcars (New Orleans, Lisbon Tram 28, Hong Kong): roll along the horizon and stop; trolley spark at night.
   - Boats (steamboats, junks, sailboats, ferries, ships): bob, drift slowly; the steamboat's paddle turns.
   - Austin: bats pour out from under the Congress Avenue Bridge at local dusk.
   - Neon at night: Nashville's and Memphis' guitars, Beale Street.
   - Oil derricks and flare stacks (Lafayette, Opelousas, Port Harcourt): flicker.
   - Smoke from tipis and yurts; palms sway with the wind from the weather feed.
   - Havana's classic car drives through.
3. **Housekeeping** (in `TODO.md`): a feature guide and a code guide in the repo, with a review for patched-on and overly clever code.
4. **Small checks** (in `TODO.md`): confirm La 2x4, Radio Laikorempetiko, KCAW and KKCR by ear; retry Radiónica; iPhone checks.

## Where things are

| Field | Value |
|---|---|
| Version | v0.135 (2026-12-03) |
| Live site | https://10skis.github.io/per-annum-sound/, deployed on every push to `main` |
| Rules and traps | `HANDOFF.md` |
| History | `VERSION_CONTROL.md`, `updates/` |
| Open to-dos | `TODO.md` |
| Local preview | `cd app && .venv/bin/python build_static.py`, then `python3 -m http.server 8091 --directory web` (restart it after each build: the build replaces `web/`) |
| Self-test | copy `app/dev/selftest.js` to `app/web/_selftest.js`, load it in the page, run `selfTest.core()`; delete the copy before committing |
| City gallery | in the page: build each city with `buildCity({W, H, u: {left: W/2 - 4, right: W/2 + 4, top: 0}, outside: () => true}, name, H - 6, .85)` and draw `C.cells` side by side to review skylines |

## Last run (v0.68 to v0.101, 2026-11-04 to 06)

| Version | Change |
|---|---|
| v0.68 | 13 worldwide stations (79 in all); each group sorted by place |
| v0.69 | Map switch order; two-way switches chamfered |
| v0.70 | Map ranges USA, EUROPE, TERRA, GALAXY; galaxy view built in |
| v0.71 | Borders, state lines, rivers and lakes on USA and EUROPE (desktop only since v0.73) |
| v0.72 | NGT is Solarized dark; DSK panel corners fixed |
| v0.73 | Galaxy zooms and pans; no geography on phone maps |
| v0.74 | Signal panel drops the Day & night and listening headings |
| v0.75 to v0.77 | Dial: full-circle ring, caret drawn without pixel rounding, tree centred |
| v0.77 to v0.78 | Panel name tabs removed; padding evened out |
| v0.79 | Lunar, Eclipse and Solar modes, Eclipse tint slider, brightness, display panel |
| v0.80 | Display panel opens without flickering |
| v0.81 | Fluid fits its panel |
| v0.82 | Station search |
| v0.83 | Lunar and Solar tint strips |
| v0.84 | Lunar black to grey; taller Level panel |
| v0.85 | Solid controls and board |
| v0.86 to v0.87 | Textured plate behind the controls, in the panels' glass and lined up with them |
| v0.88 | Code review fixes (ten) |
| v0.89 | Power-off dim; Level grid |
| v0.90 to v0.91 | Sparse dots in the now-playing panel; grid behind the spectrum |
| v0.92 | Galaxy matches Terra |
| v0.93, v0.96-0.101 | Power down/up: a flicker, then a smooth fall and warm-up; PLAY/STOP and the visualisers dim and warm up with the rest; PLAY breathes on standby |
| v0.94 | Dots on the station list |
| v0.95 | Amber-to-green colour setting |

## Worth doing next (Robert's call)

- Add the new address to the iPhone Home Screen, then check (haptics, notch, Spectrum/Level swipe).
- Nine more dial glyphs so every station has its own.
- Open questions in `HANDOFF.md`: Oroko Radio's hiatus, the Chillhop name.
