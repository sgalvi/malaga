"""Eseguire dopo build.py dalla radice del progetto."""
import json
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import parse_qs, urlsplit
from xml.etree import ElementTree

ids, anchors, images, directions = set(), set(), [], []


searches = {"www.google.com": [], "maps.apple.com": []}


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
        elif (urlsplit(url).hostname, urlsplit(url).path) in (("www.google.com", "/maps/search/"), ("maps.apple.com", "/search")):
            parsed = urlsplit(url)
            searches[parsed.hostname].append(parse_qs(parsed.query)["query"][0])
        elif urlsplit(url).path in ("/maps/dir/", "/directions"):
            directions.append(urlsplit(url))


page = Path("index.html").read_text()
assert not any(k in page for k in ("mapcanvas", "loadmap", "maps.js", "Mostra tutti i pin"))
Guide().feed(page)
assert not anchors - ids, anchors - ids
assert images.count("assets/images/bakkano.jpg") == 2 and len(images) == 58 and all(Path(p).stat().st_size for p in images)
ElementTree.parse("assets/images/theatro.svg")
places = json.loads(Path("data/places.json").read_text())
routes = json.loads(Path("data/routes.json").read_text())
for queries in searches.values():
    assert sorted(queries) == sorted({p["q"] for p in places.values()})
assert all("poi-" + k in ids for k in places)
day = page.split('<section id="mar">')[1].split('</section>')[0]
assert day.count('class="itinerary"') == 2
assert day.index('id="poi-gib"') < day.index('Itinerario mattina') < day.index('>Pranzo<')
assert day.index('id="poi-larios"') < day.index('Itinerario pomeriggio')
assert routes["map-morning"][0].endswith(" gib") and routes["map-afternoon"][0].startswith("walking gib ")
legs = []
for key, items in routes.items():
    if key in ("map-b", "map-c"):
        items = sorted(items, key=lambda x: not x.startswith(("walking nerjabus balcon", "walking banos pedre")))
    legs.extend(items)
assert routes["map-arrival"] == ["transit airport home", "driving airport home"]
assert routes["map-mon"][0] == "walking home fabrica morris bakkano home"
assert len(directions) == 2 * len(legs)
for leg, google, apple in zip(legs, directions[::2], directions[1::2]):
    mode, *keys = leg.split()
    expected = [places[k]["q"] for k in keys]
    g, a = parse_qs(google.query), parse_qs(apple.query)
    assert google.hostname == "www.google.com" and g["api"] == ["1"]
    assert apple.hostname == "maps.apple.com"
    assert g["travelmode"] == a["mode"] == [mode]
    via = g["waypoints"][0].split("|") if "waypoints" in g else []
    assert len(via) <= 9
    assert g["origin"] + via + g["destination"] == expected
    assert a["source"] + a.get("waypoint", []) + a["destination"] == expected
print(len(images), "immagini,", len(set(images)), "file,", len(legs), "coppie di link")
