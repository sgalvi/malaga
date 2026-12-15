"""Eseguire dopo build.py dalla radice del progetto."""
import json
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import parse_qs, urlsplit
from xml.etree import ElementTree

ids, anchors, images, directions = set(), set(), [], []


class Guide(HTMLParser):
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            assert a["id"] not in ids, a["id"]
            ids.add(a["id"])
        if tag == "img":
            assert a["alt"]
            images.append(a["src"])
        url = a.get("href") or a.get("src")
        if not url:
            return
        if url.startswith("#"):
            anchors.add(url[1:])
        elif not urlsplit(url).scheme:
            assert Path(url).is_file(), url
        elif urlsplit(url).path in ("/maps/dir/", "/directions"):
            directions.append(urlsplit(url))


Guide().feed(Path("index.html").read_text())
assert not anchors - ids, anchors - ids
assert len(images) == 56 and all(Path(p).stat().st_size for p in images)
ElementTree.parse("assets/images/theatro.svg")
places = json.loads(Path("data/places.json").read_text())
routes = json.loads(Path("data/routes.json").read_text())
legs = [v[0] for v in routes.values()] + sum(routes.values(), [])
assert len(directions) == 2 * len(legs)
for leg, google, apple in zip(legs, directions[::2], directions[1::2]):
    mode, *keys = leg.split()
    expected = [places[k]["q"] for k in keys]
    g, a = parse_qs(google.query), parse_qs(apple.query)
    assert google.hostname == "www.google.com" and g["api"] == ["1"]
    assert apple.hostname == "maps.apple.com"
    assert g["travelmode"] == a["mode"] == [mode]
    via = g["waypoints"][0].split("|") if "waypoints" in g else []
    assert g["origin"] + via + g["destination"] == expected
    assert a["source"] + a.get("waypoint", []) + a["destination"] == expected
print(len(images), "immagini,", len(set(images)), "file,", len(legs), "coppie di link")
