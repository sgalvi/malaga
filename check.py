"""Eseguire dopo build.py dalla radice del progetto."""
import json
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import parse_qs, urlsplit
from xml.etree import ElementTree

ids, anchors, images, directions = set(), set(), [], []


rides = []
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
        elif url.startswith(("taxify://", "https://m.uber.com/")):
            rides.append(urlsplit(url))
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
destinations = ["home", "kiosko", "home", "nerjabus", "frigi", "home", "banos", "home", "airport"]
assert len(rides) == len(destinations) * 2 == page.count('class="copy-address"') * 2
for key, bolt, uber in zip(destinations, rides[::2], rides[1::2]):
    place = places[key]
    assert (bolt.netloc, bolt.path) == ("action", "/bookaride")
    assert uber.path == "/looking"
    b = parse_qs(bolt.query)
    u = json.loads(parse_qs(uber.query)["drop[0]"][0])
    assert b["pickup"] == ["my_location"]
    assert b["dropoff_title"][0] == u["addressLine1"] == place.get("ride_address", place["q"])
    for axis, coord in zip(("latitude", "longitude"), place["ride"]):
        assert float(b["dropoff_" + axis][0]) == u[axis] == coord
print(len(destinations), "destinazioni Bolt e Uber verificate")
for queries in searches.values():
    assert sorted(queries) == sorted({p["q"] for p in places.values()})
assert all("poi-" + k in ids for k in places)
day = page.split('<section id="mar">')[1].split('</section>')[0]
assert day.count('class="itinerary"') == 2
assert day.index('id="poi-gib"') < day.index('Itinerario mattina') < day.index('>Pranzo<')
assert day.index('id="poi-larios"') < day.index('Itinerario pomeriggio')
assert routes["map-morning"][0].endswith(" gib") and routes["map-afternoon"][0].startswith("walking gib ")
transit = json.loads(Path("data/transit.json").read_text())
legs = [leg for items in routes.values() for leg in items]
trips = [leg.removeprefix("transit ") for leg in legs if leg.startswith("transit ")]
assert len(trips) == 12 and set(trips) == set(transit["trips"])
assert page.count('class="ticket"') == len(trips)
assert "Mezzi pubblici · verifica orari" not in page
for key in trips:
    trip = transit["trips"][key]
    assert all(trip[f] for f in ("line", "path", "time", "when", "cost", "ticket", "verify", "links"))
    assert page.count(f'data-trip="{key}"') == 1
    card = page.split(f'data-trip="{key}"')[1].split("</article>")[0]
    assert trip["ticket"] in card and trip["time"] in card
    for link in trip["links"]:
        url = transit["sources"][link][1]
        assert url.startswith("https://") and url in card
assert routes["map-arrival"] == ["transit airport train", "transit airport bus"]
assert routes["map-thu"] == ["transit train airport"]
print(len(trips), "schede mezzi pubblici con istruzioni e fonti")
assert routes["map-mon"][0] == "walking home fabrica morris bakkano home"
assert len(directions) == 2 * len(legs)
for leg, google, apple in zip(legs, directions[::2], directions[1::2]):
    mode, *keys = leg.split()
    expected = [places[k]["q"] for k in keys]
    if mode == "transit":
        expected = transit["trips"][" ".join(keys)].get("points", expected)
    g, a = parse_qs(google.query), parse_qs(apple.query)
    assert google.hostname == "www.google.com" and g["api"] == ["1"]
    assert apple.hostname == "maps.apple.com"
    assert g["travelmode"] == a["mode"] == [mode]
    via = g["waypoints"][0].split("|") if "waypoints" in g else []
    assert len(via) <= 9
    assert g["origin"] + via + g["destination"] == expected
    assert a["source"] + a.get("waypoint", []) + a["destination"] == expected
print(len(images), "immagini,", len(set(images)), "file,", len(legs), "coppie di link")
