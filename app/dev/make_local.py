"""Bakes the LOCAL map: for each city on the board, its major roads, rivers, lakes, coast and parks from
OpenStreetMap (via the Overpass API), simplified and written to static/local/<slug>.json, loaded only when
someone opens LOCAL for that city. Run once, and again when a city is added:

    .venv/bin/python dev/make_local.py            # every city missing a file
    .venv/bin/python dev/make_local.py Paris Lyon # just these (overwrites)
    .venv/bin/python dev/make_local.py --span .06 "Hong Kong"  # a tighter area, for a dense city the servers time out on

Only each city's bounding box is sent. Map data (c) OpenStreetMap contributors, ODbL; the page credits it.
"""
import json, math, re, sys, time, urllib.parse, urllib.request
from pathlib import Path
import yaml

HERE = Path(__file__).resolve().parent.parent
OUT = HERE / "static" / "local"
MIRRORS = ["https://overpass-api.de/api/interpreter", "https://overpass.kumi.systems/api/interpreter",
           "https://overpass.private.coffee/api/interpreter"]
UA = "per-annum-sound-build/1.0 (static map bake)"
LAT_SPAN = .12          # about 13 km tall
ASPECT = 2.4            # the map panel, width to height
GRID = 1000             # x runs 0..GRID, y 0..GRID/ASPECT
TOL = 1.6               # simplification tolerance in grid units

QUERY = """[out:json][timeout:120];
(
  way["highway"~"^(motorway|trunk|primary|secondary)$"]({b});
  way["waterway"~"^(river|canal)$"]({b});
  way["natural"="coastline"]({b});
  way["natural"="water"]({b});
  relation["natural"="water"]({b});
  way["leisure"="park"]({b});
);
out geom;"""


def slug(name):
    return re.sub(r"[^a-z]+", "-", name.lower()).strip("-")


def cities():
    data = yaml.safe_load((HERE / "stations.yaml").read_text())
    out = {}
    for place, v in data["places"].items():
        lat, lon = v[0], v[1]
        city = v[2] if len(v) > 2 else place
        if city in ("North Pole",) or (city in out and place != city):  # the city's own place wins over a neighbourhood
            continue
        out[city] = (lat, lon)
    return out


def fetch(q):
    body = urllib.parse.urlencode({"data": q}).encode()
    wait = 10
    for attempt in range(8):
        url = MIRRORS[attempt % len(MIRRORS)]
        try:
            req = urllib.request.Request(url, data=body, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=180) as r:
                return json.loads(r.read())
        except Exception as e:  # busy, rate limited or timed out: back off and try the next mirror
            print(f"    {url.split('/')[2]}: {str(e)[:60]}; waiting {wait}s")
            time.sleep(wait)
            wait = min(120, wait * 2)
    raise RuntimeError("all mirrors failed")


def rdp(pts, tol):
    if len(pts) < 3:
        return pts
    (x0, y0), (x1, y1) = pts[0], pts[-1]
    dx, dy = x1 - x0, y1 - y0
    n = math.hypot(dx, dy) or 1e-9
    i, dmax = 0, 0.0
    for k in range(1, len(pts) - 1):
        d = abs(dy * pts[k][0] - dx * pts[k][1] + x1 * y0 - y1 * x0) / n
        if d > dmax:
            i, dmax = k, d
    if dmax > tol:
        return rdp(pts[: i + 1], tol)[:-1] + rdp(pts[i:], tol)
    return [pts[0], pts[-1]]


def bake(lat, lon, span=LAT_SPAN):
    lon_span = span * ASPECT / math.cos(math.radians(lat))
    s, n, w, e = lat - span / 2, lat + span / 2, lon - lon_span / 2, lon + lon_span / 2
    data = fetch(QUERY.format(b=f"{s:.5f},{w:.5f},{n:.5f},{e:.5f}"))
    H = GRID / ASPECT
    proj = lambda p: (round((p["lon"] - w) / (e - w) * GRID, 1), round((n - p["lat"]) / (n - s) * H, 1))
    out = {"bbox": [round(s, 5), round(w, 5), round(n, 5), round(e, 5)], "grid": [GRID, round(H, 1)],
           "roads": {"1": [], "2": [], "3": []}, "rivers": [], "water": [], "coast": [], "parks": []}
    rank = {"motorway": "1", "trunk": "1", "primary": "2", "secondary": "3"}

    def add(lst, geom):
        pts = rdp([proj(p) for p in geom if p], TOL)
        if len(pts) < 2:
            return
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        if max(xs) - min(xs) + max(ys) - min(ys) < 3:
            return
        lst.append([round(v) for p in pts for v in p])

    for el in data.get("elements", []):
        t = el.get("tags", {})
        geoms = [el["geometry"]] if el["type"] == "way" and "geometry" in el else \
                [m["geometry"] for m in el.get("members", []) if m.get("role") == "outer" and "geometry" in m]
        for gm in geoms:
            if t.get("highway") in rank:
                add(out["roads"][rank[t["highway"]]], gm)
            elif "highway" in t:
                continue
            elif "waterway" in t:
                add(out["rivers"], gm)
            elif t.get("natural") == "coastline":
                add(out["coast"], gm)
            elif t.get("natural") == "water":
                add(out["water"], gm)
            elif t.get("leisure") == "park":
                add(out["parks"], gm)
    return out


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    args = sys.argv[1:]
    span = LAT_SPAN
    if "--span" in args:  # the app reads each map's area from its file, so a tighter one lines up on its own
        i = args.index("--span"); span = float(args[i + 1]); del args[i:i + 2]
    wanted = args
    for city, (lat, lon) in cities().items():
        path = OUT / f"{slug(city)}.json"
        if wanted and city not in wanted:
            continue
        if not wanted and path.exists():
            continue
        print(f"{city}...", flush=True)
        try:
            d = bake(lat, lon, span)
        except RuntimeError as err:  # one city the servers can't serve right now doesn't stop the rest; rerun later
            print(f"  skipped: {err}", flush=True)
            continue
        path.write_text(json.dumps(d, separators=(",", ":")))
        print(f"  {path.name}: {path.stat().st_size // 1024} KB, roads {sum(len(v) for v in d['roads'].values())}, rivers {len(d['rivers'])}, water {len(d['water'])}")
        time.sleep(6)  # be polite to the public servers


if __name__ == "__main__":
    main()
