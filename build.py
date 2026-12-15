"""Rigenera la guida statica con Python 3.9+."""
import csv
import json
from html import escape
from pathlib import Path
from urllib.parse import urlencode, quote

root = Path(__file__).resolve().parent


def read(name):
    return json.loads((root / f"data/{name}.json").read_text(encoding="utf8"))


places, routes = map(read, ["places", "routes"])
modes = {"walking": "A piedi", "transit": "Mezzi pubblici · verifica orari",
         "driving": "Auto o taxi"}
notes = {
    "map-a": "Per la navetta El Chorro → El Kiosko verifica gli orari sul posto. "
             "Dall’accesso nord segui il percorso ufficiale a senso unico fino "
             "all’uscita sud e torna a piedi alla stazione di El Chorro.",
    "map-thu": "Scegli il taxi o i mezzi pubblici. Per il treno cerca la linea C1. "
               "Verifica la prima corsa prima di partire.",
}


def buttons(mode, stops, google_stops=None):
    start, *via, end = [places[k]["q"] for k in stops]
    google = dict(api=1, origin=start, destination=end, travelmode=mode)
    google_via = [places[k]["q"] for k in google_stops[1:-1]] if google_stops else via
    apple = dict(source=start, destination=end, mode=mode)
    if via:
        assert len(google_via) <= 9 and mode == "walking"
        google["waypoints"] = "|".join(google_via)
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
titles = {
    "map-mon": "Giro dei tre pub",
    "map-day": "Dal centro al mare",
    "map-night": "Tapas, pub e Sala Gold",
    "map-a": "Caminito del Rey",
    "map-b": "Nerja e Frigiliana",
    "map-c": "Passeggiata sul mare",
    "map-wed": "Tapas, James Joyce e ZZ Pub",
    "map-thu": "Dall’appartamento all’aeroporto",
}


def card(mode, stops, heading=None, google_stops=None):
    line = " → ".join(escape(places[k]["n"]) for k in stops)
    title = heading or modes[mode]
    return (f'<div class="route-card"><strong>{title}</strong>'
            f'<small>{line}</small>{buttons(mode, stops, google_stops)}</div>')


def group(heading, items):
    return (f'<details class="legs"><summary>{heading}</summary>'
            '<div class="route-grid">' + "".join(items) + '</div></details>')


for key, legs in routes.items():
    parts = [leg.split() for leg in legs]
    cards = [card(mode, stops) for mode, *stops in parts]
    note = f'<p class="muted">{notes[key]}</p>' if key in notes else ""
    if key == "map-day":
        full = [parts[0][1]]
        for mode, start, *rest in parts:
            assert mode == "walking" and start == full[-1]
            full.extend(rest)
        compact = [k for k in full if k not in ("plaza", "ref")]
        content = card("walking", full, "A piedi · 13 punti", compact)
        content += ('<p class="muted">Apple Mappe riceve tutti i 13 punti. '
                    'Google Maps apre il giro senza le soste in Plaza de la Constitución '
                    'e al Refectorium. Per includerle o se il browser salta delle tappe, '
                    'usa i quattro tratti in ordine.</p>')
        content += group("Tutte le 13 tappe in quattro tratti", cards)
    elif key in ("map-b", "map-c"):
        walk = 4 if key == "map-b" else 1
        content = cards[walk] + group("Trasferimenti di andata e ritorno", cards[:walk] + cards[walk+1:])
    elif key == "map-a":
        content = group("Treno, navetta e accesso a piedi", cards)
    else:
        content = '<div class="route-grid">' + "".join(cards) + '</div>'
    page = page.replace(f"<!--routes-{key}-->", f"<h3>{titles[key]}</h3>" + note + content)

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
with (root / "data/luoghi.csv").open("w", newline="", encoding="utf-8-sig") as file:
    writer = csv.writer(file)
    writer.writerow(["Nome", "Indirizzo"])
    writer.writerows((p["n"], p["q"]) for p in places.values())
