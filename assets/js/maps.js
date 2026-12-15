let lib;
function loadLeaflet() {
  if (window.L) return Promise.resolve();
  if (lib) return lib;
  lib = new Promise((resolve, reject) => {
    let c = document.createElement("link");
    c.rel = "stylesheet";
    c.href = "https://unpkg.com/leaflet@1.9.4/dist/leaflet.css";
    document.head.append(c);
    let s = document.createElement("script");
    s.src = "https://unpkg.com/leaflet@1.9.4/dist/leaflet.js";
    s.onload = resolve;
    s.onerror = () => {
      lib = null;
      reject(Error("Mappa non disponibile"));
    };
    document.head.append(s);
  });
  return lib;
}
const cache = {};
async function geo(p) {
  if (cache[p.id]) return cache[p.id];
  let u = "https://photon.komoot.io/api/?limit=3&q=" + encodeURIComponent(p.q);
  let r = await fetch(u, {
    signal: AbortSignal.timeout ? AbortSignal.timeout(10000) : undefined,
  });
  if (!r.ok) throw Error("geocode");
  let j = await r.json();
  let f = j.features?.find((f) => {
    let [x, y] = f.geometry.coordinates;
    return x > -5.5 && x < -3.3 && y > 36.3 && y < 37.4;
  });
  if (!f) throw Error("no match");
  let [x, y] = f.geometry.coordinates;
  return (cache[p.id] = [y, x]);
}
const active = {};
document.querySelectorAll(".loadmap").forEach((b) =>
  b.addEventListener("click", async () => {
    let id = b.dataset.map,
      st = document.getElementById("status-" + id),
      el = document.getElementById("canvas-" + id);
    if (active[id]) {
      el.hidden = !el.hidden;
      st.hidden = el.hidden;
      b.setAttribute("aria-expanded", String(!el.hidden));
      b.textContent = el.hidden ? "Mostra tutti i pin" : "Nascondi i pin";
      if (!el.hidden) active[id].invalidateSize();
      return;
    }
    b.disabled = true;
    b.textContent = "Caricamento…";
    st.textContent = "Ricerca dei luoghi sulla mappa…";
    try {
      await loadLeaflet();
      el.hidden = false;
      let m = L.map(el, { scrollWheelZoom: false }).setView([36.72, -4.42], 13);
      active[id] = m;
      L.tileLayer("https://tile.openstreetmap.org/{z}/{x}/{y}.png", {
        maxZoom: 19,
        attribution:
          '© <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors',
      }).addTo(m);
      let bounds = [],
        miss = [];
      for (let [i, k] of MAPS[id].entries()) {
        let p = PLACES[k];
        try {
          let xy = await geo(p);
          bounds.push(xy);
          let ico = L.divIcon({
            className: "map-marker " + p.t,
            html: String(i + 1),
            iconSize: [27, 27],
          });
          const pop = document.createElement("a");
          pop.href = "#poi-" + k;
          pop.textContent = p.n + " · Vai alla scheda";
          L.marker(xy, { icon: ico }).addTo(m).bindPopup(pop);
          m.fitBounds(bounds, { padding: [22, 22], maxZoom: 16 });
        } catch (e) {
          miss.push(p.n);
        }
      }
      st.textContent = miss.length
        ? "Mancano " +
          miss.length +
          " luoghi: " +
          miss.join(", ") +
          ". Usate le schede dei luoghi. Posizioni da verificare."
        : "Posizioni geocodificate automaticamente: verificate l’indirizzo su Maps prima di partire.";
      b.textContent = "Nascondi i pin";
      b.disabled = false;
      b.setAttribute("aria-expanded", String(bounds.length > 0));
      if (!bounds.length) {
        m.remove();
        el.hidden = true;
        delete active[id];
        b.disabled = false;
        b.textContent = "Riprova mappa";
      }
    } catch (e) {
      st.textContent =
        "Mappa online non disponibile. Usate le schede dei luoghi o le tratte.";
      el.hidden = true;
      b.disabled = false;
      b.textContent = "Riprova mappa";
    }
  }),
);
