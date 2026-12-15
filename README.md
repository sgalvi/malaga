# Málaga · 21–24 dicembre 2026

Apri index.html direttamente. Per condividere la guida conserva insieme index.html, assets/ e data/luoghi.csv. La guida contiene l'indirizzo dell'alloggio.

## Modifiche

- src/guide.html contiene testi, schede, link ai singoli luoghi e segnaposto per le tratte.
- data/places.json contiene i luoghi. La proprietà q è la ricerca usata per gli itinerari, i pin interattivi e il CSV. Se cambi indirizzo aggiorna anche le schede statiche in src/guide.html.
- data/maps.json ordina i pin, comprese le alternative. data/routes.json ordina le tratte. Ogni stringa indica modalità, partenza, eventuali soste e arrivo.
- assets/images contiene i file condivisi tra le schede. Le foto illustrative dei piatti possono ricorrere in più locali.
- assets/css/style.css, assets/js/maps.js e assets/js/images.js gestiscono stile, mappe e immagini.

Dalla cartella del progetto con Python 3.9 o successivo esegui `python3 build.py && python3 check.py`. Vengono rigenerati index.html, assets/js/data.js e data/luoghi.csv. I controlli verificano file, ancore e corrispondenza delle tratte. Le mappe interattive richiedono internet e usano Leaflet, Photon e OpenStreetMap.

## Roadmap

- [x] Separare risorse, contenuti e dati mantenendo l'apertura locale.
- [x] Eliminare le dipendenze remote per le immagini e verificare i riferimenti.
- [x] Generare percorsi e collegamenti rapidi per entrambe le app. Massimo tre soste intermedie a piedi. Ogni trasferimento con mezzi ha un link separato.
- [ ] Sostituire l'illustrazione del Theatro con una foto verificata. Fonte originaria non scaricabile durante la revisione [Citas en la web](https://citasenlaweb.com/wp-content/uploads/2021/11/theatro-club-en-m%C3%A1laga.jpg).
- [ ] Provare su iPhone e Android le destinazioni effettive e le soste, soprattutto la salita a Gibralfaro. Verificare navetta del Caminito, bus per Frigiliana e prima C1 del 24 con i gestori. La guida non garantisce coincidenze.
- [ ] Verificare le coordinate dei pin e conservarle localmente per evitare ricerche ambigue.
