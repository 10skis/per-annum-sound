"""Builds the no-server version of the app into web/, ready to upload to a static host
(GitHub Pages). Run after changing stations.yaml or the page:
    .venv/bin/python build_static.py
"""

import hashlib
import json
import shutil
import sys
from pathlib import Path


import art
import catalog

HERE = Path(__file__).parent
OUT = HERE / "web"

if OUT.exists():
    shutil.rmtree(OUT)
(OUT / "static").mkdir(parents=True)

stations = catalog.load(HERE / "stations.yaml")

# Pre-dither station logos into the folder. Some logo hosts block browsers from reading
# their images, so the page can't dither those itself.
(OUT / "art").mkdir()
for group in stations["groups"]:
    for st in group["stations"]:
        if st.get("art"):
            png = art.dither(st["art"], "logo") or art.dither(st["art"], "logo")  # one retry: Wikimedia sometimes says 429
            if not png:
                print(f"WARNING: logo for {st['id']} didn't bake; it falls back to the remote address", file=sys.stderr)
            if png:
                (OUT / "art" / f"{st['id']}.png").write_bytes(png)
                st["art"] = f"art/{st['id']}.png"

(OUT / "stations.json").write_text(json.dumps(stations, indent=1))

page = (HERE / "static" / "index.html").read_text()
assert "<!-- static-flag -->" in page
page = page.replace("<!-- static-flag -->", "<script>window.PI_RADIO_STATIC = true;</script>")
(OUT / "index.html").write_text(page)

for name in ("icon-180.png", "icon-512.png", "worldmap.js", "geo.js", "facts.js"):
    shutil.copy(HERE / "static" / name, OUT / "static" / name)
if (HERE / "static" / "local").exists():  # LOCAL map cities (dev/make_local.py), loaded on demand
    shutil.copytree(HERE / "static" / "local", OUT / "static" / "local")
shutil.copy(HERE / "static" / "manifest.webmanifest", OUT / "manifest.webmanifest")
# The offline shell must sit at the root to cover the site. Its cache name carries a stamp of this build, so a deploy
# changes the file, the browser installs it, and the last build's cached files are dropped (v0.160)
stamp = hashlib.sha1((page + (OUT / "stations.json").read_text()).encode()).hexdigest()[:10]
sw = (HERE / "static" / "sw.js").read_text()
assert 'const BUILD = "dev";' in sw
(OUT / "sw.js").write_text(sw.replace('const BUILD = "dev";', f'const BUILD = "{stamp}";'))

count = sum(len(g["stations"]) for g in stations["groups"])
print(f"Built {OUT} with {count} stations.")
