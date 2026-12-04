"""The station list from stations.yaml, with each station's place, map position, map label and genre family
filled in, and the radio stations grouped by sound for the board. Used by the server and by build_static.py
so both see the same data."""

import re
import unicodedata
from pathlib import Path

import yaml

# A station's free-text genre folds into a family; the first match wins. The page's Genre sort and station themes
# use the same families (each station carries its own as `family`)
FAMILIES = [
    ("Talk and news", r"talk|news|affairs|ideas"),
    ("Classical", r"classical"),
    ("Electronic and club", r"club|dance|garage|jungle|drum|bass|electronic|techno|house|synthwave"),
    ("Hip-hop and grime", r"hip-hop|rap|grime"),
    ("Ambient and experimental", r"ambient|experimental|sleep"),
    ("Indie and folk", r"indie|alternative|bedroom|folk|americana|country|bluegrass|old-time"),
    ("Jazz, soul and global", r"jazz|soul|brazil|reggae|cosmic|global|roots|world|tarab|rumba|maskandi|gqom|amapiano|dangdut|tango|fado|"
                              r"rebetiko|kompa|zouk|highlife|cuban|pacific|blues|cajun|zydeco|tejano|hawaiian"),
    ("Pop and oldies", r"pop|oldies|chanson|christmas"),
    ("Freeform and community", r"."),
]
# The board's groups for radio, by family, in board order (v0.145)
BOARD = [
    ("Community", ["Freeform and community"]),
    ("Jazz, soul and global", ["Jazz, soul and global"]),
    ("Indie and folk", ["Indie and folk"]),
    ("Electronic", ["Electronic and club", "Hip-hop and grime", "Ambient and experimental"]),
    ("Oldies and classical", ["Pop and oldies", "Classical"]),
    ("Talk", ["Talk and news"]),
]


def family(st: dict) -> str:
    if st.get("kind") == "nts_mixtape":
        return "NTS mixtapes"
    g = unicodedata.normalize("NFKD", (st.get("genre") or "").lower()).encode("ascii", "ignore").decode()
    return next(name for name, rx in FAMILIES if re.search(rx, g)) if g else "Freeform and community"


def load(path: Path) -> dict:
    data = yaml.safe_load(path.read_text())
    places = data.get("places", {})
    zones = data.get("timezones", {})
    codes = data.get("codes", {})
    for g in data["groups"]:
        for st in g["stations"]:
            st.setdefault("place", g.get("place", ""))
            if st["place"] in zones:
                st.setdefault("tz", zones[st["place"]])
            p = st.get("map") or places.get(st["place"])
            if p:
                st["geo"] = [p[0], p[1]]
                st["city"] = p[2] if len(p) > 2 else st["place"]
            city = st.get("city") or st["place"]
            st["code"] = codes.get(city) or "".join(ch for ch in city if ch.isalpha())[:3].upper()
            st["family"] = family(st)
    # NTS keeps its own two groups; radio is regrouped by sound
    nts = [g for g in data["groups"] if all(st.get("kind", "radio") != "radio" for st in g["stations"])]
    radio = [st for g in data["groups"] if g not in nts for st in g["stations"]]
    data["groups"] = nts + [{"name": name, "stations": [st for st in radio if st["family"] in fams]} for name, fams in BOARD]
    ids = [st["id"] for g in data["groups"] for st in g["stations"]]
    assert len(ids) == len(set(ids)), "duplicate station ids"
    assert len(ids) == len(radio) + sum(len(g["stations"]) for g in nts), "a station's family isn't in BOARD"
    for g in data["groups"]:
        # Each group's list (and the dial) runs by place A to Z, then name; Online stations last
        g["stations"].sort(key=lambda st: (st["place"] == "Online", st["place"].lower(), st["name"].lower()))
    return data
