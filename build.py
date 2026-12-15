"""Rigenera la guida statica con Python 3.9+."""
import csv
import json
from html import escape
from pathlib import Path
from urllib.parse import urlencode, quote

root = Path(__file__).resolve().parent


def read(name):
    return json.loads((root / f"data/{name}.json").read_text(encoding="utf8"))


places, maps, routes = map(read, ["places", "maps", "routes"])
modes = {"walking": "A piedi", "transit": "Mezzi pubblici · verifica orari",
         "driving": "Auto o taxi"}
notes = {
    "map-a": "Per la navetta El Chorro → El Kiosko verifica gli orari sul posto. "
             "Dall’accesso nord segui il percorso ufficiale a senso unico fino "
             "all’uscita sud e torna a piedi alla stazione di El Chorro.",
    "map-thu": "Scegli il taxi diretto oppure le due tratte per il treno C1. "
               "Verifica la prima corsa prima di partire.",
}


def buttons(mode, stops):
    start, *via, end = [places[k]["q"] for k in stops]
    google = dict(api=1, origin=start, destination=end, travelmode=mode)
    apple = dict(source=start, destination=end, mode=mode)
    if via:
        assert len(via) <= 3 and mode == "walking"
        google["waypoints"] = "|".join(via)
        apple["waypoint"] = via
    urls = [
        ("google", "Google Maps", "https://www.google.com/maps/dir/?" + urlencode(google)),
        ("apple", "Apple Mappe", "https://maps.apple.com/directions?" +
         urlencode(apple, doseq=True, quote_via=quote)),
    ]
    links = []
    for app, label, url in urls:
        assert len(url) <= 2048
        links.append(f'<a class="app-btn {app}" href="{escape(url)}" '
                     f'rel="noopener" target="_blank">{label}</a>')
    return '<div class="app-pair">' + "".join(links) + "</div>"


page = (root / "src/guide.html").read_text(encoding="utf8")
assert routes.keys() == maps.keys()
for key, legs in routes.items():
    cards = []
    previous = None
    for i, leg in enumerate(legs, 1):
        mode, *stops = leg.split()
        if previous and previous != stops[0]:
            assert (previous, stops[0]) in {("caminito", "chorro"), ("airport", "home")}
        previous = stops[-1]
        title = " → ".join(escape(places[k]["n"]) for k in stops)
        pair = buttons(mode, stops)
        cards.append(f'<div class="route-card"><strong>{i} · {title}</strong>'
                     f'<small>{modes[mode]}</small>{pair}</div>')
    note = f'<p>{notes[key]}</p>' if key in notes else ""
    grid = '<div class="route-grid">' + "\n".join(cards) + "</div>"
    page = page.replace(f"<!--routes-{key}-->", note + grid)

extras = []
for key, place in places.items():
    if f'id="poi-{key}"' in page:
        continue
    query = quote(place["q"])
    extras.append(
        f'<div class="pin-row" id="poi-{key}"><strong>{escape(place["n"])}</strong>'
        f'<div class="app-pair"><a class="app-btn google" target="_blank" rel="noopener" '
        f'href="https://www.google.com/maps/search/?api=1&amp;query={query}">Google Maps</a>'
        f'<a class="app-btn apple" target="_blank" rel="noopener" '
        f'href="https://maps.apple.com/search?query={query}">Apple Mappe</a></div></div>'
    )
page = page.replace("<!--extra-places-->", '<details class="transfers">'
                    '<summary>Alloggio e trasporti</summary>' + "\n".join(extras) + '</details>')
assert "<!--routes-" not in page and "<!--quick-" not in page
(root / "index.html").write_text(page, encoding="utf8")
(root / "assets/js/data.js").write_text(
    "// Generato da build.py\nconst PLACES = " + json.dumps(places, ensure_ascii=False, indent=2)
    + ";\nconst MAPS = " + json.dumps(maps, indent=2) + ";\n", encoding="utf8")
with (root / "data/luoghi.csv").open("w", newline="", encoding="utf-8-sig") as file:
    writer = csv.writer(file)
    writer.writerow(["Nome", "Indirizzo"])
    writer.writerows((p["n"], p["q"]) for p in places.values())
