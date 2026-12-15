# Málaga · 21–24 dicembre 2026

Apri index.html direttamente. Per condividere la guida conserva insieme index.html, assets/ e data/luoghi.csv. La guida contiene l'indirizzo dell'alloggio.

## Modifiche

- src/guide.html contiene testi, schede, link ai singoli luoghi e segnaposto per le tratte.
- data/places.json contiene i luoghi. La proprietà q è la ricerca usata per gli itinerari, il CSV. Se cambi indirizzo aggiorna anche le schede statiche in src/guide.html.
- data/routes.json ordina le tratte. Ogni stringa indica modalità, partenza, eventuali soste e arrivo.
- assets/images contiene i file condivisi tra le schede. Le foto illustrative dei piatti possono ricorrere in più locali.
- assets/css/style.css, e assets/js/images.js gestiscono stile e immagini.

Dalla cartella del progetto con Python 3.9 o successivo esegui `python3 build.py && python3 check.py`. Vengono rigenerati index.html e data/luoghi.csv. I controlli verificano file, ancore e corrispondenza delle tratte. La navigazione avviene solo nelle app esterne.

## Roadmap

- [x] Separare risorse, contenuti e dati mantenendo l'apertura locale.
- [x] Eliminare le dipendenze remote per le immagini e verificare i riferimenti.
- [x] Generare percorsi e collegamenti rapidi per entrambe le app. Martedì i due itinerari a piedi si raccordano al Castillo de Gibralfaro. Entrambe le app ricevono le stesse tappe. Ogni trasferimento con mezzi ha un link separato.
- [ ] Sostituire l'illustrazione del Theatro con una foto verificata. Fonte originaria non scaricabile durante la revisione [Citas en la web](https://citasenlaweb.com/wp-content/uploads/2021/11/theatro-club-en-m%C3%A1laga.jpg).
- [ ] Provare su iPhone e Android le destinazioni effettive e le soste, soprattutto la salita a Gibralfaro. Verificare navetta del Caminito, bus per Frigiliana e prima C1 del 24 con i gestori. La guida non garantisce coincidenze.

## Bolt e Uber

Le schede dei trasferimenti leggono latitudine e longitudine da `ride` e l’indirizzo da `ride_address` oppure `q` in data/places.json. Per Uber si usa il [link universale](https://developer.uber.com/docs/riders/ride-requests/tutorials/deep-links/introduction). Per Bolt si usa uno [schema iOS non ufficiale](https://gist.github.com/byshako-dev/a1af801af5b019386d048ddf3c0d8197). Controllare sulle app destinazione, luogo di incontro e prezzo. Il pulsante di copia supporta anche la selezione manuale se il browser blocca gli appunti.

## Mezzi pubblici

Ogni tratta transit di data/routes.json ha una scheda in data/transit.json, identificata dalle chiavi di partenza e arrivo. In trips si aggiornano orari, direzione, prezzo, istruzioni di pagamento e verifiche. La proprietà points indica le fermate effettive quando differiscono dai luoghi della visita. In sources si mantengono i link ai gestori. Gli orari sono statici e vanno verificati per il giorno del viaggio. Il controllo segnala le schede mancanti e confronta le destinazioni di entrambe le app.
