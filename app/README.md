# Per Annum Sound app

> **2026-12-03: the Raspberry Pi hardware is cancelled.** The web app (live at https://10skis.github.io/per-annum-sound/) is the product. The hardware, server and MPD sections below are kept for the record only.

Control service and web app for Per Annum Sound (the Pi Radio project; renamed 2026-11-02). Before changing anything, read `../HANDOFF.md`: the design rules and the traps already hit. See `../SCOPE.md` for the full design.

| File | What it does |
|---|---|
| `server.py` | Control service and web endpoints |
| `player.py` | Playback: MPD, or a silent mock when MPD isn't running |
| `nts.py` | NTS live show info and mixtape details |
| `art.py` | Renders art as an amber halftone (show and mixtape art) or 1-bit (station logos); 512px for the web, 128px for the OLED |
| `vis.py` | Spectrum analyser reading MPD's FIFO output |
| `stations.yaml` | The station list, in groups |
| `catalog.py` | Loads `stations.yaml`, fills in each station's place, map position, code and genre family, groups radio by sound for the board, and sorts each group by place (then name, Online last), which is also the dial order |
| `make_map.py` | Builds `static/worldmap.js`, the land mask for the map, from Natural Earth data in `dev/` |
| `build_static.py` | Builds the no-server version into `web/` |
| `static/` | The web app; `static/sw.js` keeps the no-server version usable offline |

## Run on the Mac

```
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt   # first time only
./run.sh
```

Open http://localhost:8080. On the iPhone, on the same Wi-Fi, open http://RW-FlowX.local:8080 in Safari, then Share → Add to Home Screen.

Without MPD the app runs on a mock player with no sound. To hear it, install Homebrew and MPD, then start MPD before `run.sh`:

```
brew install mpd
mpd dev/mpd.conf
```

The spectrum shows LIVE when it's reading MPD's audio (the FIFO output in `dev/mpd.conf`) and SIM when it's simulating.

## No-server version (the live site)

`build_static.py` builds a version of the app that needs no server: the page reads the station list from a file, fetches NTS's public feeds itself, renders the halftone art in the browser (station logos are pre-rendered into the folder), and plays everything on the device. Recently played is kept on each device. There's no RADIO output in this version.

```
.venv/bin/python build_static.py
```

Live at https://10skis.github.io/per-annum-sound/. Every push to `main` rebuilds it and publishes it to GitHub Pages (`.github/workflows/pages.yml`), so there's nothing to upload. The build takes a minute or two; progress is on the repo's Actions tab. On the iPhone, open the address in Safari, then Share → Add to Home Screen.

It moved from Netlify (perannum.netlify.app) on 2026-11-22.

## Listening away from home with the server (server mode only)

The Pi was cancelled on 2026-12-03, so this applies only if you run `run.sh` on a machine at home. The OUTPUT switch at the top of the controls picks where sound comes out. RADIO drives the speakers at home. THIS DEVICE plays the stream on the phone or laptop you're holding, and the radio is left alone. The choice is remembered per device. Lock-screen and headphone controls work in THIS DEVICE mode.

To reach the app from outside the home network, use Tailscale, a free private network between your own devices. Nothing is opened to the internet.

1. Install Tailscale on the machine running the app and sign in.
2. Install the Tailscale app on the iPhone and sign in with the same account.
3. In the Tailscale app, find the machine's name (for example `pi-radio`). On the iPhone, open `http://<that name>:8080` in Safari.
4. Share → Add to Home Screen from that address. It works at home and away, so it replaces any icon made from the `.local` address.

The machine at home has to be on and running `run.sh`.

## Adding a station

Add an entry to the Radio list in `stations.yaml` with an id, name, place, stream URL, a `genre` and a short `about` (find streams at radio-browser.info). Where in the list doesn't matter: the board groups stations by sound from their genre (`catalog.py`, `FAMILIES` and `BOARD`) and sorts each group by place. If the place is new, add it under `places:` with its latitude and longitude so it shows on the map, plus `codes:` and `timezones:`. If the station publishes what's playing in a format the app knows (`kexp`, `airtime:`, `radioco:`, `radiocult:`), add an `info:` line. Then run `dev/check_streams.py`, rebuild with `build_static.py` to check it locally, and push: every push to `main` publishes the site.
