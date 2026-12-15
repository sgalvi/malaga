// Generato da build.py
const PLACES = {
  "home": {
    "id": "home",
    "n": "Appartamento",
    "q": "Calle Salitre 19, Málaga, España",
    "t": "base",
    "d": "La vostra base tra Perchel e Soho.",
    "b": "",
    "im": "",
    "credit": ""
  },
  "fabrica": {
    "id": "fabrica",
    "n": "La Fábrica",
    "q": "La Fábrica Cruzcampo, Calle Trinidad Grund 29, Málaga, España",
    "t": "pub",
    "d": "Birreria artigianale in Soho, comoda se siete stanchi. Chiusura ordinaria all’01:00.",
    "b": "",
    "im": "",
    "credit": ""
  },
  "morris": {
    "id": "morris",
    "n": "Morrissey’s Irish Pub",
    "q": "Morrissey’s Irish Pub, Calle Méndez Núñez 5, Málaga, España",
    "t": "pub",
    "d": "Irish sports bar: birre, atmosfera anglofona. Chiusura ordinaria alle 02:00.",
    "b": "",
    "im": "",
    "credit": ""
  },
  "bakkano": {
    "id": "bakkano",
    "n": "Bakkano 2.0",
    "q": "Bakkano 2.0, Calle Hernán Ruiz 13, Málaga, España",
    "t": "pub",
    "d": "Bar internazionale, atmosfera giovane ed Erasmus; il lunedì pubblicizza beer pong, evento del 21 non verificato. Chiusura ordinaria alle 02:00.",
    "b": "",
    "im": "",
    "credit": ""
  },
  "aranda": {
    "id": "aranda",
    "n": "Casa Aranda",
    "q": "Casa Aranda, Calle Herrería del Rey 2, Málaga, España",
    "t": "food",
    "d": "Churros e cioccolata o pitufo con caffè.",
    "b": "3–6 €",
    "im": "",
    "credit": ""
  },
  "market": {
    "id": "market",
    "n": "Mercado de Atarazanas",
    "q": "Mercado Central de Atarazanas, Málaga, España",
    "t": "sight",
    "d": "Mercato coperto, vetrata storica, pesce, olive e jamón. Assaggiate qualcosa dai banchi.",
    "b": "",
    "im": "https://stonepath.eu/img/malaga/mercado-de-atarazanas.webp?v=f2b0c5bc",
    "credit": "Stonepath"
  },
  "plaza": {
    "id": "plaza",
    "n": "Plaza de la Constitución",
    "q": "Plaza de la Constitución, Málaga, España",
    "t": "sight",
    "d": "Piazza centrale del casco antiguo; da qui esplorate i vicoli.",
    "b": "",
    "im": "",
    "credit": ""
  },
  "cat": {
    "id": "cat",
    "n": "Cattedrale",
    "q": "Catedral de Málaga, Málaga, España",
    "t": "sight",
    "d": "La Manquita: facciata, torre incompleta e Plaza del Obispo. Basta ammirarla da fuori.",
    "b": "",
    "im": "",
    "credit": ""
  },
  "roman": {
    "id": "roman",
    "n": "Teatro Romano",
    "q": "Teatro Romano de Málaga, Málaga, España",
    "t": "sight",
    "d": "Resti romani ai piedi della fortezza; tappa rapida.",
    "b": "",
    "im": "",
    "credit": ""
  },
  "alc": {
    "id": "alc",
    "n": "Alcazaba",
    "q": "Alcazaba de Málaga, Málaga, España",
    "t": "sight",
    "d": "Fortezza moresca, giardini, archi e cortili.",
    "b": "10 € con Gibralfaro",
    "im": "https://www.destinoarte.com/imagen/blog/1/2/galeria-alcazaba-malaga.jpg",
    "credit": "Destino Arte"
  },
  "gib": {
    "id": "gib",
    "n": "Castillo de Gibralfaro",
    "q": "Castillo de Gibralfaro, Málaga, España",
    "t": "sight",
    "d": "Salita ripida, mura e panorama su arena, porto e Mediterraneo.",
    "b": "",
    "im": "https://www.cervezasalhambra.com/storage/app/uploads/public/652/eb4/d03/652eb4d039ff7816193958.jpg",
    "credit": "Cervezas Alhambra"
  },
  "ref": {
    "id": "ref",
    "n": "El Refectorium Malagueta",
    "q": "El Refectorium Malagueta, Calle Cervantes 8, Málaga, España",
    "t": "food",
    "d": "Ristorante di tradizione e prodotto. Per contenere la spesa, tapas o porzioni al bancone se disponibili.",
    "b": "20–30 €",
    "im": "",
    "credit": ""
  },
  "laska": {
    "id": "laska",
    "n": "Tasca láska Malagueta",
    "q": "Tasca láska Malagueta, Calle Fernando Camino 15, Málaga, España",
    "t": "food",
    "d": "Tapas e piatti da condividere a pochi passi dalla spiaggia; controllate la carta.",
    "b": "15–25 €",
    "im": "",
    "credit": ""
  },
  "street": {
    "id": "street",
    "n": "Campero da asporto",
    "q": "Calle Puerto, Málaga, España",
    "t": "food",
    "d": "Cercate una cafetería per un campero o un bocadillo: è una zona, non un locale specifico.",
    "b": "5–10 €",
    "im": "",
    "credit": ""
  },
  "beach": {
    "id": "beach",
    "n": "Playa de la Malagueta",
    "q": "Playa de la Malagueta, Málaga, España",
    "t": "sight",
    "d": "Passeggiata sulla spiaggia, palme e pausa al sole se il meteo lo permette.",
    "b": "",
    "im": "",
    "credit": ""
  },
  "farola": {
    "id": "farola",
    "n": "La Farola",
    "q": "La Farola de Málaga, Málaga, España",
    "t": "sight",
    "d": "Faro bianco e panorama sul porto.",
    "b": "",
    "im": "https://www.cestee.fr/images/43/10/94310-2560.jpeg",
    "credit": "Cestee"
  },
  "muelle": {
    "id": "muelle",
    "n": "Muelle Uno",
    "q": "Muelle Uno, Málaga, España",
    "t": "sight",
    "d": "Passeggiata sul porto, terrazze e aperitivo vista mare.",
    "b": "",
    "im": "",
    "credit": ""
  },
  "larios": {
    "id": "larios",
    "n": "Calle Larios",
    "q": "Calle Marqués de Larios, Málaga, España",
    "t": "sight",
    "d": "Luminarie natalizie: tornate qui quando fa buio.",
    "b": "",
    "im": "https://cadenaser.com/resizer/v2/HLACVWZNAJCQBC6DLY7ARVPJ5Y.jfif?auth=e6b6b877e68cc82e7182a16a65bf545bd57a65f3f6eb5440cf5b556d341a4661&height=900&quality=70&smart=true&width=1200",
    "credit": "Cadena SER · foto d’archivio"
  },
  "tranca": {
    "id": "tranca",
    "n": "La Tranca",
    "q": "La Tranca, Calle Carretería 92, Málaga, España",
    "t": "food",
    "d": "Tapas, vermut, empanadas, montaditos e musica spagnola. Ambiente informale, spesso vivace.",
    "b": "15–20 €",
    "im": "",
    "credit": ""
  },
  "lola": {
    "id": "lola",
    "n": "Casa Lola",
    "q": "Casa Lola, Calle Granada 46, Málaga, España",
    "t": "food",
    "d": "Tapas, pintxos e vermut nel cuore del centro.",
    "b": "15–25 €",
    "im": "",
    "credit": ""
  },
  "garrison": {
    "id": "garrison",
    "n": "The Garrison Tavern",
    "q": "The Garrison Tavern, Calle Comedias 10, Málaga, España",
    "t": "pub",
    "d": "Irish pub con biliardo e freccette; alternativa anglofona a Morrissey’s.",
    "b": "",
    "im": "",
    "credit": ""
  },
  "uncibay": {
    "id": "uncibay",
    "n": "Plaza Uncibay",
    "q": "Plaza Uncibay, Málaga, España",
    "t": "pub",
    "d": "Zona di locali concentrati in poche strade. Passate anche da Calle Beatas.",
    "b": "",
    "im": "",
    "credit": ""
  },
  "beatas": {
    "id": "beatas",
    "n": "Calle Beatas",
    "q": "Calle Beatas, Málaga, España",
    "t": "pub",
    "d": "Via della movida, utile per scegliere sul momento.",
    "b": "",
    "im": "",
    "credit": ""
  },
  "crawl": {
    "id": "crawl",
    "n": "Pub crawl internazionale",
    "q": "Plaza de la Constitución, Málaga, España",
    "t": "pub",
    "d": "Giro dei pub in gruppo con altri viaggiatori; punto di incontro da confermare sul biglietto. L’organizzatore prevede il servizio ogni sera salvo alcune festività.",
    "b": "15–25 € stimati",
    "im": "",
    "credit": ""
  },
  "gold": {
    "id": "gold",
    "n": "Sala Gold",
    "q": "Sala Gold, Calle Luis de Velázquez 5, Málaga, España",
    "t": "club",
    "d": "Prima scelta martedì: Saint Blanc Tuesday del 22 è già in calendario. Discoteca, musica commerciale e feste a tema.",
    "b": "Tariffa sul biglietto",
    "im": "",
    "credit": ""
  },
  "theatro": {
    "id": "theatro",
    "n": "Theatro Club",
    "q": "Theatro Club, Calle Lazcano 5, Málaga, España",
    "t": "club",
    "d": "Alternativa vicinissima a Sala Gold. Controllate il programma e l’età minima della serata.",
    "b": "",
    "im": "",
    "credit": ""
  },
  "amazon": {
    "id": "amazon",
    "n": "Amazonia by Wengé",
    "q": "Amazonia by Wengé, Calle Santa Lucía 11, Málaga, España",
    "t": "club",
    "d": "Alternativa per ballare reggaeton e musica latina; serata specifica da verificare.",
    "b": "",
    "im": "",
    "credit": ""
  },
  "train": {
    "id": "train",
    "n": "Stazione María Zambrano",
    "q": "Estación Málaga María Zambrano, Málaga, España",
    "t": "transport",
    "d": "Treni verso El Chorro e aeroporto.",
    "b": "",
    "im": "",
    "credit": ""
  },
  "chorro": {
    "id": "chorro",
    "n": "El Chorro – stazione",
    "q": "Estación El Chorro Caminito del Rey, Álora, España",
    "t": "transport",
    "d": "Treno, navetta per accesso nord, ritorno dalla zona sud.",
    "b": "",
    "im": "",
    "credit": ""
  },
  "kiosko": {
    "id": "kiosko",
    "n": "El Kiosko",
    "q": "Restaurante El Kiosko, Ardales, Málaga, España",
    "t": "food",
    "d": "Caffè e bocadillo vicino all’accesso nord. Da qui occorre camminare fino al controllo biglietti.",
    "b": "",
    "im": "",
    "credit": ""
  },
  "caminito": {
    "id": "caminito",
    "n": "Caminito del Rey",
    "q": "Acceso Norte Caminito del Rey, Ardales, Málaga, España",
    "t": "sight",
    "d": "Passerelle nel canyon; percorso a senso unico verso El Chorro.",
    "b": "10 € / 18 € guidato",
    "im": "https://www.taxiairporttonerja.com/fotos/31/taxi-nerja-caminito-del-rey.jpg",
    "credit": "Taxi Airport to Nerja"
  },
  "bus": {
    "id": "bus",
    "n": "Stazione autobus Málaga",
    "q": "Estación de Autobuses de Málaga, Paseo de los Tilos, Málaga, España",
    "t": "transport",
    "d": "Partenza ALSA, vicino all’alloggio.",
    "b": "",
    "im": "",
    "credit": ""
  },
  "nerjabus": {
    "id": "nerjabus",
    "n": "Stazione autobus Nerja",
    "q": "Estación de Autobuses de Nerja, Nerja, España",
    "t": "transport",
    "d": "Coincidenza con il bus locale per Frigiliana.",
    "b": "",
    "im": "",
    "credit": ""
  },
  "frigi": {
    "id": "frigi",
    "n": "Frigiliana – centro storico",
    "q": "Calle Real, Frigiliana, Málaga, España",
    "t": "sight",
    "d": "Borgo bianco tra colline, vicoli e terrazze panoramiche.",
    "b": "",
    "im": "https://www.nextleveloftravel.com/data/blog/7990/frigiliana-village-near-nerja-spain-40.jpg",
    "credit": "Next Level of Travel"
  },
  "bodega": {
    "id": "bodega",
    "n": "La Bodeguilla",
    "q": "Restaurante La Bodeguilla de Calle Chorruelo, Frigiliana, España",
    "t": "food",
    "d": "Cucina casalinga andalusa: migas, capretto e patate, piatti tradizionali.",
    "b": "12–20 €",
    "im": "",
    "credit": ""
  },
  "casino": {
    "id": "casino",
    "n": "El Casino",
    "q": "Restaurante El Casino, Calle Real 95, Frigiliana, España",
    "t": "food",
    "d": "Terrazza panoramica sul borgo, campagna e mare.",
    "b": "20–30 €",
    "im": "",
    "credit": ""
  },
  "balcon": {
    "id": "balcon",
    "n": "Balcón de Europa",
    "q": "Balcón de Europa, Nerja, España",
    "t": "sight",
    "d": "Terrazza sul Mediterraneo, scogliere e vista sulla costa.",
    "b": "",
    "im": "https://cdn.projectexpedition.com/photos/5eb91e484fd8e_sized.jpg",
    "credit": "Project Expedition"
  },
  "calahonda": {
    "id": "calahonda",
    "n": "Playa de Calahonda",
    "q": "Playa de Calahonda, Nerja, España",
    "t": "sight",
    "d": "Piccola spiaggia sotto il Balcón de Europa.",
    "b": "",
    "im": "",
    "credit": ""
  },
  "alameda": {
    "id": "alameda",
    "n": "Alameda Principal",
    "q": "Alameda Principal, Málaga, España",
    "t": "transport",
    "d": "Autobus EMT 3 o 11 verso il litorale orientale.",
    "b": "",
    "im": "",
    "credit": ""
  },
  "banos": {
    "id": "banos",
    "n": "Baños del Carmen",
    "q": "Baños del Carmen, Málaga, España",
    "t": "sight",
    "d": "Inizio della passeggiata sulla costa orientale.",
    "b": "",
    "im": "",
    "credit": ""
  },
  "pedre": {
    "id": "pedre",
    "n": "Pedregalejo",
    "q": "Playa de Pedregalejo, Málaga, España",
    "t": "sight",
    "d": "Case di pescatori, chiringuitos e atmosfera mediterranea.",
    "b": "",
    "im": "https://images.myguide-cdn.com/malaga/companies/pedregalejo-food-tour-explore-malagas-most-iconic-quarter/large/pedregalejo-food-tour-explore-malagas-most-iconic-quarter-6287033.jpg",
    "credit": "My Guide Málaga"
  },
  "cabra": {
    "id": "cabra",
    "n": "El Cabra",
    "q": "Restaurante El Cabra, Pedregalejo, Málaga, España",
    "t": "food",
    "d": "Pesce alla brace, espetos e fritto sul lungomare.",
    "b": "15–25 €",
    "im": "",
    "credit": ""
  },
  "palo": {
    "id": "palo",
    "n": "El Palo",
    "q": "Playa de El Palo, Málaga, España",
    "t": "sight",
    "d": "Quartiere marinaro e spiagge, perfetto per una pausa.",
    "b": "",
    "im": "",
    "credit": ""
  },
  "tintero": {
    "id": "tintero",
    "n": "El Tintero",
    "q": "Restaurante El Tintero, Málaga, España",
    "t": "food",
    "d": "I camerieri annunciano i piatti che portano ai tavoli: scegliete quelli che vi ispirano.",
    "b": "20–30 €",
    "im": "",
    "credit": ""
  },
  "orellana": {
    "id": "orellana",
    "n": "La Farola de Orellana",
    "q": "La Farola de Orellana, Calle Moreno Monroy 5, Málaga, España",
    "t": "food",
    "d": "Bar di tapas tradizionale nel centro storico.",
    "b": "15–20 €",
    "im": "",
    "credit": ""
  },
  "pimpi": {
    "id": "pimpi",
    "n": "El Pimpi",
    "q": "Bodega El Pimpi, Calle Granada 62, Málaga, España",
    "t": "food",
    "d": "Bodega storica e turistica: ci andrei per un bicchiere di vino locale, non per una cena costosa.",
    "b": "",
    "im": "",
    "credit": ""
  },
  "joyce": {
    "id": "joyce",
    "n": "James Joyce Irish Pub",
    "q": "James Joyce Irish Pub, Calle Álamos 45, Málaga, España",
    "t": "pub",
    "d": "Apertura annunciata per il 18 dicembre: nuova alternativa anglofona, non ancora visitabile alla data della verifica.",
    "b": "",
    "im": "",
    "credit": ""
  },
  "zz": {
    "id": "zz",
    "n": "ZZ Pub",
    "q": "ZZ Pub, Calle Tejón y Rodríguez 6, Málaga, España",
    "t": "pub",
    "d": "Concerto Putovizio, rock in spagnolo, annunciato per mercoledì 23.",
    "b": "",
    "im": "",
    "credit": ""
  },
  "merced": {
    "id": "merced",
    "n": "Plaza de la Merced",
    "q": "Plaza de la Merced, Málaga, España",
    "t": "pub",
    "d": "Terrazze e bar: zona da esplorare liberamente.",
    "b": "",
    "im": "",
    "credit": ""
  },
  "airport": {
    "id": "airport",
    "n": "Aeroporto AGP",
    "q": "Aeropuerto de Málaga Costa del Sol, Málaga, España",
    "t": "transport",
    "d": "Taxi prenotato o treno C1 se compatibile con il volo.",
    "b": "",
    "im": "",
    "credit": ""
  }
};
const MAPS = {
  "map-mon": [
    "home",
    "fabrica",
    "morris",
    "bakkano"
  ],
  "map-day": [
    "home",
    "aranda",
    "market",
    "plaza",
    "cat",
    "roman",
    "alc",
    "gib",
    "ref",
    "laska",
    "street",
    "beach",
    "farola",
    "muelle",
    "larios"
  ],
  "map-night": [
    "tranca",
    "lola",
    "garrison",
    "morris",
    "uncibay",
    "beatas",
    "crawl",
    "gold",
    "theatro",
    "amazon"
  ],
  "map-a": [
    "home",
    "train",
    "chorro",
    "kiosko",
    "caminito"
  ],
  "map-b": [
    "bus",
    "nerjabus",
    "frigi",
    "bodega",
    "casino",
    "balcon",
    "calahonda"
  ],
  "map-c": [
    "alameda",
    "banos",
    "pedre",
    "cabra",
    "palo",
    "tintero"
  ],
  "map-wed": [
    "orellana",
    "pimpi",
    "joyce",
    "zz",
    "merced",
    "bakkano",
    "gold",
    "amazon",
    "theatro",
    "home"
  ],
  "map-thu": [
    "home",
    "train",
    "airport"
  ]
};
