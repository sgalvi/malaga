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
transit = read("transit")
notes = {
    "map-a": "Controllate prima il treno di ritorno. Per un ingresso alle 12:00 dovete essere al controllo nord entro le 11:30. Se il rientro non è disponibile, valutate il tour con transfer.",
    "map-b": "Comprate insieme i due viaggi ALSA. Il bus locale per il borgo si paga a parte sia all’andata sia al ritorno.",
    "map-c": "Linea 3 in entrambe le direzioni. Comprate il biglietto a bordo a ogni salita. Totale per due persone A/R circa 6 €.",
}


def buttons(mode, stops, points=None):
    start, *via, end = points or [places[k]["q"] for k in stops]
    google = dict(api=1, origin=start, destination=end, travelmode=mode)
    apple = dict(source=start, destination=end, mode=mode)
    if via:
        assert len(via) <= 9 and mode == "walking"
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
titles = {
    "map-arrival": "Arrivo",
    "map-mon": "Giro dei tre pub",
    "map-morning": "Itinerario mattina",
    "map-afternoon": "Itinerario pomeriggio",
    "map-night": "Tapas, pub e Sala Gold",
    "map-a": "Caminito del Rey",
    "map-b": "Nerja e Frigiliana",
    "map-c": "Passeggiata sul mare",
    "map-wed": "Tapas, James Joyce e ZZ Pub",
    "map-thu": "Dall’appartamento all’aeroporto",
}


def card(mode, stops):
    if mode == "walking":
        line = " → ".join(escape(places[k]["n"]) for k in stops)
        return (f'<div class="route-card"><strong>A piedi</strong>'
                f'<small>{line}</small>{buttons(mode, stops)}</div>')
    key = " ".join(stops)
    trip = transit["trips"][key]
    links = []
    for source in trip["links"]:
        label, url = transit["sources"][source]
        links.append(f'<a class="ext" href="{escape(url)}" target="_blank" '
                     f'rel="noopener">{escape(label)} ↗</a>')
    t = {field: escape(value) for field, value in trip.items() if isinstance(value, str)}
    return f"""<article class="route-card transit" data-trip="{key}">
      <span class="kicker">{t['direction']}</span>
      <h4>{t['line']}</h4>
      <strong>{t['path']}</strong>
      <p class="departure">{t['time']}</p><p>{t['when']}</p>
      <div class="ticket"><strong>Biglietto · {t['cost']}</strong><p>{t['ticket']}</p></div>
      <p><strong>Dove verificare</strong> · {t['verify']}</p>
      <div>{' '.join(links)}</div>{buttons(mode, stops, trip.get('points'))}
    </article>"""


rides = {
    "map-arrival": [("home", "Calle Salitre 19")],
    "map-a": [("kiosko", "El Kiosko · accesso nord"), ("home", "Rientro a Málaga")],
    "map-b": [("nerjabus", "Nerja · stazione bus"), ("frigi", "Frigiliana · ingresso al borgo"),
              ("home", "Rientro a Málaga")],
    "map-c": [("banos", "Baños del Carmen"), ("home", "Rientro a Málaga")],
    "map-thu": [("airport", "AGP · partenze")],
}


def ride_card(key, title):
    place = places[key]
    lat, lon = place["ride"]
    address = place.get("ride_address", place["q"])
    bolt = "taxify://action/bookaride?" + urlencode({
        "pickup": "my_location", "dropoff_latitude": lat, "dropoff_longitude": lon,
        "dropoff_title": address}, quote_via=quote)
    drop = dict(latitude=lat, longitude=lon, addressLine1=address)
    uber = "https://m.uber.com/looking?" + urlencode({
        "drop[0]": json.dumps(drop, ensure_ascii=False)}, quote_via=quote)
    return (f'<div class="route-card ride"><strong>{escape(title)}</strong>'
            f'<small>{escape(address)}</small><div class="app-pair">'
            f'<a class="app-btn bolt" href="{escape(bolt)}">Bolt</a>'
            f'<a class="app-btn uber" href="{escape(uber)}">Uber</a></div>'
            '<button type="button" class="copy-address" aria-live="polite" hidden>'
            'Copia indirizzo</button></div>')


for key, legs in routes.items():
    parts = [leg.split() for leg in legs]
    cards = [card(mode, stops) for mode, *stops in parts]
    note = f'<p class="muted">{notes[key]}</p>' if key in notes else ""
    layout = "journey" if key in rides else "route-grid"
    content = f'<div class="{layout}">' + "".join(cards) + '</div>'
    if key in rides:
        options = "".join(ride_card(k, label) for k, label in rides[key])
        content += ('<details class="ride-options"><summary>In auto · Bolt o Uber</summary>'
                    '<p>Partenza dalla posizione attuale. Controllate destinazione e prezzo '
                    'prima di confermare. Se Bolt non si apre o perde la destinazione, '
                    'copiate l’indirizzo e incollatelo nell’app.</p>'
                    f'<div class="route-grid">{options}</div></details>')
    page = page.replace(f"<!--routes-{key}-->", (f"<h3>{titles[key]}</h3>" if key != "map-arrival" else "") + note + content)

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
