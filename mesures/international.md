# Trains internationaux absents du fichier SNCF : mesure n° 2

Mesuré le 2026-12-25 18:24 (heure de Paris), sans rien publier. Jour étudié : 2026-12-25.

## Gares et trains du fichier SNCF

Fichier SNCF : 3409 gares avec un code UIC et des coordonnées ; trains le 2026-12-25 : 1.
_(durée : 3 s)_

## Catalogue transport.data.gouv.fr

823 jeux de données dans le catalogue.
- champs d'un jeu : `['community_resources', 'covered_area', 'created_at', 'datagouv_id', 'id', 'legal_owners', 'licence', 'offers', 'page_url', 'publisher', 'resources', 'slug', 'sub_types', 'tags', 'title', 'type', 'updated']`
- champs d'une ressource : `['datagouv_id', 'format', 'id', 'is_available', 'original_url', 'page_url', 'schema_name', 'schema_version', 'title', 'type', 'updated', 'url']`
_(durée : 2 s)_

## Eurostar

**Réseau européen Eurostar** · `eurostar-gtfs-plan-de-transport-et-temps-reel` · producteur : Eurostar · licence : lov2 · mis à jour : 2026-12-24T17:34:47.000000Z
- page : https://transport.data.gouv.fr/datasets/eurostar-gtfs-plan-de-transport-et-temps-reel
- ressource « Info temps reel, delais et numeros de voie » · format gtfs-rt · https://www.data.gouv.fr/api/1/datasets/r/9c3a3d5c-a52c-451e-89c8-32822af20bee · mise à jour 2026-12-24T17:34:47.000000Z
  - temps réel lu : 504887 octets, type « application/octet-stream », début `0a0d0a03322e30100018a1cdbad90612d6010a1030303931`
- ressource « Eurostar GTFS a partir du 16/09/2025 » · format GTFS · https://www.data.gouv.fr/api/1/datasets/r/bfd97acd-63f3-4ea4-bfe8-70e4c7fd8d13 · validité 2026-12-25 → 2027-03-24 · mise à jour 2026-12-24T00:30:03.000000Z

### Fichier « Eurostar GTFS a partir du 16/09/2025 » (0.6 Mo)

- agency.txt : 0.00 Mo décompressés
- calendar_dates.txt : 0.21 Mo décompressés
- routes.txt : 0.00 Mo décompressés
- shapes.txt : 1.39 Mo décompressés
- stop_times.txt : 1.94 Mo décompressés
- stops.txt : 0.02 Mo décompressés
- trips.txt : 0.60 Mo décompressés
- agency.txt : `{"agency_id": "THALYS", "agency_name": "Eurostar", "agency_url": "https://www.eurostar.com", "agency_timezone": "Europe/Brussels", "agency_lang": "en", "agency_phone": "+32 (0)2 400 67 76", "agency_fare_url": "https://eurostar.com", "agency_email": "info@eurostar.com"}`
- agency.txt : `{"agency_id": "EUROSTAR_CHANNEL", "agency_name": "Eurostar", "agency_url": "https://www.eurostar.com", "agency_timezone": "Europe/Brussels", "agency_lang": "en", "agency_phone": "+32 (0)2 400 67 76", "agency_fare_url": "https://eurostar.com", "agency_email": "info@eurostar.com"}`
- agency.txt : `{"agency_id": "EUROSTAR_CONTINENTAL", "agency_name": "Eurostar", "agency_url": "https://www.eurostar.com", "agency_timezone": "Europe/Brussels", "agency_lang": "en", "agency_phone": "+32 (0)2 400 67 76", "agency_fare_url": "https://eurostar.com", "agency_email": "info@eurostar.com"}`
- circulations du 2026-12-25 au 2027-03-24
- lignes : 27 · BEBMI -> FRPNO Bruxelles-Midi -> Paris-Nord; BEBMI -> FRQBM Bruxelles-Midi -> Bourg-St-Maurice; BEBMI -> GBSPX Bruxelles-Midi -> St-Pancras-Intern…; BEBMI -> NLAMA Bruxelles-Midi -> Amsterdam-Centraa…; DEBEC -> FRPNO Düsseldorf Hbf -> Paris-Nord; DEDTM -> FRPNO Dortmund Hbf -> Paris-Nord; DEKOH -> FRPNO Köln Hbf -> Paris-Nord; FRMLV -> BEBMI Marne-la-Vallée-Chessy -> Bruxelles…
- colonnes de trips.txt : `route_id, service_id, trip_id, trip_headsign, trip_short_name, direction_id, shape_id, wheelchair_accessible` ; premier trajet : `{"route_id": "GBSPX-FRPNO", "service_id": "9002-0102", "trip_id": "9002-0102", "trip_headsign": "Paris-Nord", "trip_short_name": "9002", "direction_id": "0", "shape_id": "", "wheelchair_accessible": "1"}`
- première ligne : `{"route_id": "BEBMI-FRPNO", "agency_id": "EUROSTAR_CONTINENTAL", "route_short_name": "BEBMI -> FRPNO", "route_long_name": "Bruxelles-Midi -> Paris-Nord", "route_type": "2", "route_color": "B5273D", "route_text_color": "FFFFFF", "checkin_duration": "0"}`
- numéro de train pris dans : trip_short_name × 9920
- trajets : 9920 ; forme des numéros : `9999` × 9920
- exemples : `9002` → Paris-Nord (id `9002-0102`); `9002` → Paris-Nord (id `9002-0109`); `9002` → Paris-Nord (id `9002-0116`); `9002` → Paris-Nord (id `9002-0123`)
- trains par jour : 12-24 0, 12-25 45, 12-26 98, 12-27 121, 12-28 115, 12-29 111, 12-30 114, 12-31 104, 01-01 112
- arrêts : 173 ; champs remplis : `location_type, parent_station, platform_code, stop_code, stop_id, stop_lat, stop_lon, stop_name, stop_timezone`
- rapprochés par le nom (à moins de 3 km) : Albertville → Albertville (927 m)
- arrêts rapprochés d'une gare du fichier SNCF (moins de 400 m) : 63, soit 11 gares : Marne-la-Vallée Chessy (87111849), Lille Europe (87223263), Paris Gare du Nord (87271007), Aéroport Charles de Gaulle 2 TGV (87271494), Chambéry - Challes-les-Eaux (87741009), Albertville (87741645), Moûtiers-Salins-Brides-les-B. (87741728), Aime - La Plagne (87741769), Landry (87741777), Bourg-Saint-Maurice (87741793), Bruxelles Midi (88140010)
  - `aime_la_plagne_batiment_voyageurs` « Aime-La-Plagne Bâtiment Voyageurs » → Aime - La Plagne 87741769 à 6 m
  - `aime_la_plagne_batiment_voyageurs_statio…` « Aime-La-Plagne Bâtiment Voyageurs » → Aime - La Plagne 87741769 à 6 m
  - `albertville` « Albertville » → Albertville 87741645 à 927 m
  - `albertville_station_area` « Albertville » → Albertville 87741645 à 927 m
  - `bourg_st_maurice` « Bourg-St-Maurice » → Bourg-Saint-Maurice 87741793 à 83 m
  - `bourg_st_maurice_station_area` « Bourg-St-Maurice » → Bourg-Saint-Maurice 87741793 à 83 m
  - `bruxelles_midi` « Bruxelles-Midi » → Bruxelles Midi 88140010 à 73 m
  - `bruxelles_midi_1` « Bruxelles-Midi » → Bruxelles Midi 88140010 à 73 m
  - `bruxelles_midi_10` « Bruxelles-Midi » → Bruxelles Midi 88140010 à 73 m
  - `bruxelles_midi_11` « Bruxelles-Midi » → Bruxelles Midi 88140010 à 73 m
  - `bruxelles_midi_12` « Bruxelles-Midi » → Bruxelles Midi 88140010 à 73 m
  - `bruxelles_midi_13` « Bruxelles-Midi » → Bruxelles Midi 88140010 à 73 m
- arrêts sans gare SNCF proche (hors de France le plus souvent) : 110 : Aachen Hbf (`aachen_hbf`), Aachen Hbf (`aachen_hbf_station_area`), Amsterdam-Centraal (`amsterdam_centraal`), Amsterdam-Centraal (`amsterdam_centraal_1`), Amsterdam-Centraal (`amsterdam_centraal_10`), Amsterdam-Centraal (`amsterdam_centraal_10a`), Amsterdam-Centraal (`amsterdam_centraal_10b`), Amsterdam-Centraal (`amsterdam_centraal_11`), Amsterdam-Centraal (`amsterdam_centraal_11a`), Amsterdam-Centraal (`amsterdam_centraal_11b`), Amsterdam-Centraal (`amsterdam_centraal_13`), Amsterdam-Centraal (`amsterdam_centraal_13a`), Amsterdam-Centraal (`amsterdam_centraal_13b`), Amsterdam-Centraal (`amsterdam_centraal_14`), Amsterdam-Centraal (`amsterdam_centraal_14a`), Amsterdam-Centraal (`amsterdam_centraal_14b`), Amsterdam-Centraal (`amsterdam_centraal_15`), Amsterdam-Centraal (`amsterdam_centraal_15a`), Amsterdam-Centraal (`amsterdam_centraal_15b`), Amsterdam-Centraal (`amsterdam_centraal_2`), Amsterdam-Centraal (`amsterdam_centraal_2a`), Amsterdam-Centraal (`amsterdam_centraal_2b`), Amsterdam-Centraal (`amsterdam_centraal_4`), Amsterdam-Centraal (`amsterdam_centraal_4a`), Amsterdam-Centraal (`amsterdam_centraal_4b`), Amsterdam-Centraal (`amsterdam_centraal_5`), Amsterdam-Centraal (`amsterdam_centraal_5a`), Amsterdam-Centraal (`amsterdam_centraal_5b`), Amsterdam-Centraal (`amsterdam_centraal_7`), Amsterdam-Centraal (`amsterdam_centraal_7a`)
- passages dans les gares du fichier SNCF : 12-24 0, 12-25 91, 12-26 213, 12-27 214, 12-28 195, 12-29 187, 12-30 191, 12-31 180, 01-01 189
- par gare le 2026-12-28 : Paris Gare du Nord 94, Bruxelles Midi 84, Lille Europe 17
- passages déjà dans les horaires publiés (même numéro, même gare, à 5 min près) : 12-24 0, 12-25 0, 12-26 0, 12-27 0, 12-28 0, 12-29 0, 12-30 0, 12-31 0, 01-01 0
- trains dont le numéro existe aussi dans le fichier SNCF le même jour : 12-24 0, 12-25 0, 12-26 0, 12-27 0, 12-28 0, 12-29 0, 12-30 0, 12-31 0, 01-01 0
_(durée : 6 s)_

## Trenitalia France

**Réseau national Trenitalia France** · `horaires-des-trains-trenitalia-france` · producteur : TRENITALIA FRANCE · licence : lov2 · mis à jour : 2026-12-25T02:06:25.121935Z
- page : https://transport.data.gouv.fr/datasets/horaires-des-trains-trenitalia-france
- ressource « GTFS RT Trenitalia France » · format gtfs-rt · https://proxy.transport.data.gouv.fr/resource/trenitalia-gtfs-rt · mise à jour 2026-12-25T02:06:25.121935Z
  - temps réel lu : 7032 octets, type « application/x-protobuf », début `0a0d0a03322e30100018b0cdbad9061291010a01301a8b01`
- ressource « GTFS Trenitalia France » · format GTFS · https://www.data.gouv.fr/api/1/datasets/r/bdecea2c-ebc9-4f22-812d-927e4a2e4bad · validité 2026-12-24 → 2027-06-24 · mise à jour 2026-12-23T16:32:06.225163Z

### Fichier « GTFS Trenitalia France » (0.1 Mo)

- agency.txt : 0.00 Mo décompressés
- calendar_dates.txt : 0.06 Mo décompressés
- feed_info.txt : 0.00 Mo décompressés
- routes.txt : 0.00 Mo décompressés
- stop_times.txt : 0.44 Mo décompressés
- stops.txt : 0.00 Mo décompressés
- trips.txt : 0.06 Mo décompressés
- agency.txt : `{"agency_id": "TI", "agency_name": "Trenitalia", "agency_url": "https://www.trenitalia.com/", "agency_timezone": "UTC"}`
- feed_info.txt : `{"feed_publisher_name": "Trenitalia France", "feed_publisher_url": "https://www.trenitalia.com/trenitalia-france.html", "feed_lang": "fr"}`
- circulations du 2026-12-25 au 2027-06-25
- lignes : 27 · Paris-Gare-de-Lyon/Lyon-Perrache-Voyageurs Paris-G…; Paris-Gare-de-Lyon/Marseille-St-Charles Paris-Gare…; Lyon-Perrache-Voyageurs/Paris-Gare-de-Lyon Lyon-Pe…; Paris-Gare-de-Lyon/Marseille-St-Charles Paris-Gare…; Paris-Gare-de-Lyon/Lyon-Perrache-Voyageurs Paris-G…; Lyon-Perrache-Voyageurs/Paris-Gare-de-Lyon Lyon-Pe…; Paris-Gare-de-Lyon/Lyon-Perrache-Voyageurs Paris-G…; Marseille-St-Charles/Paris-Gare-de-Lyon Marseille-…
- colonnes de trips.txt : `route_id, service_id, trip_id` ; premier trajet : `{"route_id": "6651", "service_id": "57941", "trip_id": "74961"}`
- première ligne : `{"route_id": "6651", "agency_id": "TI", "route_short_name": "Paris-Gare-de-Lyon/Lyon-Perrache-Voyageurs", "route_long_name": "Paris-Gare-de-Lyon/Lyon-Perrache-Voyageurs", "route_type": "2"}`
- numéro de train pris dans : aucun × 3270
- trajets : 3270 ; forme des numéros : `` × 3270
- exemples : `` → None (id `74961`); `` → None (id `74962`); `` → None (id `74964`); `` → None (id `74966`)
- trains par jour : 12-24 0, 12-25 20, 12-26 22, 12-27 18, 12-28 22, 12-29 22, 12-30 20, 12-31 20, 01-01 20
- arrêts : 14 ; champs remplis : `stop_id, stop_lat, stop_lon, stop_name`
- arrêts rapprochés d'une gare du fichier SNCF (moins de 400 m) : 12, soit 12 gares : Avignon TGV (87318964), Aix-en-Provence TGV (87319012), Paris Gare de Lyon Hall 1 - 2 (87686006), Lyon Perrache (87722025), Lyon Part Dieu (87723197), Chambéry - Challes-les-Eaux (87741009), Lépin-le-Lac - La Bauche (87741439), Modane (87742007), Saint-Jean-de-Maurienne Arvan (87742320), Marseille Saint-Charles (87751008), Lyon Saint-Exupéry TGV (87762906), Valence TGV Rhône-Alpes Sud (87763029)
  - `10007` « Paris-Gare-de-Lyon » → Paris Gare de Lyon Hall 1 - 2 87686006 à 27 m · code à 8 chiffres dans l’arrêt : 84472222
  - `10006` « Lyon-Part-Dieu » → Lyon Part Dieu 87723197 à 71 m · code à 8 chiffres dans l’arrêt : 76000000
  - `10009` « Lyon-Perrache-Voyageurs » → Lyon Perrache 87722025 à 26 m · code à 8 chiffres dans l’arrêt : 74833333
  - `10016` « Avignon-TGV » → Avignon TGV 87318964 à 6 m
  - `10015` « Aix-en-Provence-TGV » → Aix-en-Provence TGV 87319012 à 0 m
  - `10014` « Marseille-St-Charles » → Marseille Saint-Charles 87751008 à 77 m
  - `10010` « Lyon-St-Exupéry-TGV » → Lyon Saint-Exupéry TGV 87762906 à 68 m · code à 8 chiffres dans l’arrêt : 72101383
  - `10005` « Chambéry-Challes-les-Eaux » → Chambéry - Challes-les-Eaux 87741009 à 13 m · code à 8 chiffres dans l’arrêt : 57138889
  - `10004` « St-Jean-de-Maurienne-Arvan » → Saint-Jean-de-Maurienne Arvan 87742320 à 26 m · code à 8 chiffres dans l’arrêt : 27777778
  - `10003` « Modane » → Modane 87742007 à 107 m · code à 8 chiffres dans l’arrêt : 19277778
  - `10057` « Lépin-le-Lac-La Bauche » → Lépin-le-Lac - La Bauche 87741439 à 45 m
  - `10017` « Valence-TGV » → Valence TGV Rhône-Alpes Sud 87763029 à 18 m
- arrêts sans gare SNCF proche (hors de France le plus souvent) : 2 : St-Cassin-la-Cascade (`10008`, 53305556), Pressins (`10056`, 52646445)
- passages dans les gares du fichier SNCF : 12-24 0, 12-25 78, 12-26 84, 12-27 72, 12-28 84, 12-29 84, 12-30 78, 12-31 78, 01-01 78
- par gare le 2026-12-28 : Paris Gare de Lyon Hall 1 - 2 22, Lyon Part Dieu 18, Lyon Perrache 10, Marseille Saint-Charles 6, Aix-en-Provence TGV 6, Avignon TGV 6, Chambéry - Challes-les-Eaux 4, Saint-Jean-de-Maurienne Arvan 4, Modane 4, Lyon Saint-Exupéry TGV 4
- passages déjà dans les horaires publiés (même numéro, même gare, à 5 min près) : 12-24 0, 12-25 0, 12-26 0, 12-27 0, 12-28 0, 12-29 0, 12-30 0, 12-31 0, 01-01 0
- trains dont le numéro existe aussi dans le fichier SNCF le même jour : 12-24 0, 12-25 0, 12-26 0, 12-27 0, 12-28 0, 12-29 0, 12-30 0, 12-31 0, 01-01 0
_(durée : 4 s)_

## Renfe (AVE Espagne-France)

**Réseau européen AVE Renfe** · `horaires-ave-espagne-france` · producteur : RENFE VIAJEROS SOCIEDAD MERCANTIL ESTATAL SA · licence : lov2 · mis à jour : 2026-12-25T01:15:55.000000Z
- page : https://transport.data.gouv.fr/datasets/horaires-ave-espagne-france
- ressource « Information en temps réel - position des trains » · format gtfs-rt · https://www.data.gouv.fr/api/1/datasets/r/cb62a16d-f879-44e6-8e8b-8eafded361b7 · mise à jour 2026-12-24T17:53:26.000000Z
  - temps réel lu : 14292 octets, type « application/octet-stream », début `0a0b0a03322e3018acb1bad90612450a0856505f30303639`
- ressource « Horaires des trains en temps réel » · format gtfs-rt · https://www.data.gouv.fr/api/1/datasets/r/db9c89fb-c174-4c38-b861-5c51cc1d8856 · mise à jour 2026-12-25T01:15:55.000000Z
  - temps réel lu : 17857 octets, type « application/octet-stream », début `0a0b0a03322e3018bccdbad906124a0a1954555550444154`
- ressource « Horaires AVE Espagne -France » · format GTFS · https://www.data.gouv.fr/api/1/datasets/r/eae0fa46-087a-4018-ada9-d8add124e635 · validité 2026-12-24 → 2027-01-24 · mise à jour 2026-12-25T00:05:32.000000Z

### Fichier « Horaires AVE Espagne -France » (0.0 Mo)

- agency.txt : 0.00 Mo décompressés
- calendar.txt : 0.01 Mo décompressés
- calendar_dates.txt : 0.00 Mo décompressés
- routes.txt : 0.00 Mo décompressés
- stop_times.txt : 0.12 Mo décompressés
- stops.txt : 0.01 Mo décompressés
- trips.txt : 0.01 Mo décompressés
- agency.txt : `{"agency_id": "1071", "agency_name": "RENFE OPERADORA", "agency_url": "http://www.renfe.com", "agency_timezone": "Europe/Madrid", "agency_lang": "ES", "agency_phone": "902320320"}`
- circulations du 2026-12-24 au 2027-01-24
- lignes : 10 · AVE; AVE; AVE; AVE; AVE; AVE; AVE; AVE
- colonnes de trips.txt : `route_id, service_id, trip_id, trip_headsign, trip_short_name, direction_id, block_id, shape_id, wheelchair_accessible` ; premier trajet : `{"route_id": "6000087089AV016", "service_id": "2026-12-242027-01-10097251", "trip_id": "0972512026-12-24", "trip_headsign": "", "trip_short_name": "09725", "direction_id": "", "block_id": "", "shape_id": "", "wheelchair_accessible": "1"}`
- première ligne : `{"route_id": "6000087089AV016", "agency_id": "1071", "route_short_name": "AVE", "route_long_name": "", "route_desc": "", "route_type": "2", "route_url": "", "route_color": "F2F5F5", "route_text_color": ""}`
- numéro de train pris dans : trip_short_name × 38
- trajets : 38 ; forme des numéros : `9999` × 38
- exemples : `9725` →  (id `0972512026-12-24`); `9725` →  (id `0972512027-01-11`); `9725` →  (id `0972512027-01-12`); `9725` →  (id `0972512027-01-15`)
- trains par jour : 12-24 8, 12-25 8, 12-26 10, 12-27 10, 12-28 10, 12-29 10, 12-30 10, 12-31 10, 01-01 10
- arrêts : 16 ; champs remplis : `stop_id, stop_lat, stop_lon, stop_name, stop_timezone, wheelchair_boarding`
- arrêts rapprochés d'une gare du fichier SNCF (moins de 400 m) : 12, soit 12 gares : FIGUERES-VILAFANT (71043075), Barcelone-Sants (71718010), GIRONA (71793000), Avignon TGV (87318964), Aix-en-Provence TGV (87319012), Lyon Part Dieu (87723197), Marseille Saint-Charles (87751008), Valence TGV Rhône-Alpes Sud (87763029), Montpellier Saint-Roch (87773002), Nîmes Centre (87775007), Narbonne (87781104), Perpignan (87784009)
  - `87089` « Estación de tren Marseille St Charles » → Marseille Saint-Charles 87751008 à 174 m
  - `87912` « Estación de tren Aix en Provence » → Aix-en-Provence TGV 87319012 à 25 m
  - `87814` « Estación de tren Avignon » → Avignon TGV 87318964 à 26 m
  - `87302` « Estación de tren NIMES » → Nîmes Centre 87775007 à 3 m
  - `87173` « Estación de tren Montpellier » → Montpellier Saint-Roch 87773002 à 19 m · code à 8 chiffres dans l’arrêt : 88049100
  - `87088` « Estación de tren Narbonne » → Narbonne 87781104 à 41 m · code à 8 chiffres dans l’arrêt : 00571600
  - `87374` « Estación de tren Perpignan » → Perpignan 87784009 à 91 m · code à 8 chiffres dans l’arrêt : 88038100
  - `04307` « Estación de tren Figueres Vilafant » → FIGUERES-VILAFANT 71043075 à 48 m · code à 8 chiffres dans l’arrêt : 94354700
  - `79300` « Estación de tren Girona » → GIRONA 71793000 à 2 m · code à 8 chiffres dans l’arrêt : 81693689
  - `71801` « Estación de tren Barcelona-Sants » → Barcelone-Sants 71718010 à 141 m · code à 8 chiffres dans l’arrêt : 14101688
  - `87303` « Estación de tren Lyon Part Dieu » → Lyon Part Dieu 87723197 à 46 m
  - `87810` « Estación de tren Valence » → Valence TGV Rhône-Alpes Sud 87763029 à 40 m
- arrêts sans gare SNCF proche (hors de France le plus souvent) : 4 : Estación de tren Madrid Pta.Atocha - Almudena Grandes (`60000`), Estación de tren Camp Tarragona (`04104`, 27266600), Estación de tren Zaragoza-Delicias (`04040`), Estación de tren Guadalajara - Yebes (`04007`)
- passages dans les gares du fichier SNCF : 12-24 52, 12-25 52, 12-26 70, 12-27 70, 12-28 70, 12-29 70, 12-30 70, 12-31 70, 01-01 70
- par gare le 2026-12-28 : FIGUERES-VILAFANT 8, Perpignan 8, Narbonne 8, Montpellier Saint-Roch 8, Nîmes Centre 8, Barcelone-Sants 6, GIRONA 4, Avignon TGV 4, Aix-en-Provence TGV 4, Marseille Saint-Charles 4, Valence TGV Rhône-Alpes Sud 4, Lyon Part Dieu 4
- passages déjà dans les horaires publiés (même numéro, même gare, à 5 min près) : 12-24 0, 12-25 0, 12-26 0, 12-27 0, 12-28 0, 12-29 0, 12-30 0, 12-31 0, 01-01 0
- trains dont le numéro existe aussi dans le fichier SNCF le même jour : 12-24 0, 12-25 0, 12-26 0, 12-27 0, 12-28 0, 12-29 0, 12-30 0, 12-31 0, 01-01 0
_(durée : 5 s)_

## European Sleeper

Aucun jeu de données sur transport.data.gouv.fr.
- repli : catalogue Mobility Database, https://files.mobilitydatabase.org/mdb-3107/latest.zip

### Fichier « Mobility Database » (3.8 Mo)

- agency.txt : 0.00 Mo décompressés
- attributions.txt : 0.00 Mo décompressés
- calendar_dates.txt : 0.01 Mo décompressés
- routes.txt : 0.00 Mo décompressés
- shapes.txt : 12.32 Mo décompressés
- stop_times.txt : 0.57 Mo décompressés
- stops.txt : 0.00 Mo décompressés
- trips.txt : 0.05 Mo décompressés
- agency.txt : `{"agency_id": "es", "agency_name": "European Sleeper", "agency_url": "https://www.europeansleeper.eu", "agency_timezone": "Europe/Amsterdam", "agency_fare_url": "https://booking.europeansleeper.eu/"}`
- circulations du 2026-12-24 au 2027-12-10
- lignes : 6 · ES 400; ES 401; ES 452; ES 453; ES 475; ES 476
- colonnes de trips.txt : `route_id, service_id, shape_id, trip_id` ; premier trajet : `{"route_id": "ES-400", "service_id": "ES-400-2026-12-25", "shape_id": "shp_105_18", "trip_id": "ES-400-2026-12-25"}`
- première ligne : `{"route_long_name": "", "route_short_name": "ES 400", "agency_id": "es", "route_type": "105", "route_id": "ES-400", "route_color": "40002C", "route_text_color": "FFFFFF"}`
- numéro de train pris dans : route_short_name × 894
- trajets : 894 ; forme des numéros : `999` × 894
- exemples : `400` → None (id `ES-400-2026-12-25`); `400` → None (id `ES-400-2027-01-04`); `400` → None (id `ES-400-2027-01-27`); `400` → None (id `ES-400-2027-01-29`)
- trains par jour : 12-24 3, 12-25 3, 12-26 0, 12-27 3, 12-28 3, 12-29 3, 12-30 0, 12-31 0, 01-01 3
- arrêts : 47 ; champs remplis : `stop_id, stop_lat, stop_lon, stop_name`
- arrêts rapprochés d'une gare du fichier SNCF (moins de 400 m) : 8, soit 8 gares : Berlin Ostbahnhof (80030049), Berlin Hbf-Lehrter Bahnhof Nord (80659698), MILANO PORTA GARIBALDI (83016451), Paris Gare du Nord (87271007), Aulnoye-Aymeries (87295600), Saint-Quentin (87296004), Bruxelles Midi (88140010), Mons (88810000)
  - `8729560` « Aulnoye-Aymeries » → Aulnoye-Aymeries 87295600 à 42 m
  - `8065969` « Berlin Hbf » → Berlin Hbf-Lehrter Bahnhof Nord 80659698 à 35 m
  - `8003004` « Berlin Ostbf » → Berlin Ostbahnhof 80030049 à 25 m
  - `8814001` « Bruxelles-Midi - Brussel-Zuid » → Bruxelles Midi 88140010 à 25 m
  - `8301645` « Milano Porta Garibaldi (superficie) » → MILANO PORTA GARIBALDI 83016451 à 48 m
  - `8881000` « Mons » → Mons 88810000 à 5 m
  - `8727102` « Paris Gare du Nord » → Paris Gare du Nord 87271007 à 235 m
  - `8729600` « Saint-Quentin » → Saint-Quentin 87296004 à 8 m
- arrêts sans gare SNCF proche (hors de France le plus souvent) : 39 : 's-Hertogenbosch (`'s-Hertogenbosch`), Aachen Hauptbahnhof (`8015345`), Aarau (`8502113`), Amersfoort Centraal (`8400055`), Amsterdam Centraal (`8400058`), Antwerpen-Berchem (`8821121`), Antwerpen-Centraal (`8821006`), Arnhem Centraal (`8400071`), Arth-Goldau (`8505004`), Bad Schandau (`8006006`), Bellinzona (`8505213`), Breda (`8400131`), Bruxelles-Luxembourg - Brussel-Luxemburg (`8811304`), Bruxelles-Schuman - Brussel-Schuman (`8811916`), Como San Giovanni (`8301307`), Den Haag HS (`8400280`), Deventer (`8400173`), Dresden Hbf (`8006050`), Děčín hl.n. (`5455659`), Eindhoven Centraal (`8400206`), Göschenen (`8505119`), Hamburg-Harburg (`8001134`), Köln Hbf (`8015458`), Köln Messe/Deutz (`8003368`), Köln-Ehrenfeld (`8000208`), Leuven (`8833001`), Liège-Guillemins (`8841004`), Lugano (`8505300`), Maastricht (`8400424`), Mechelen (`8822004`)
- passages dans les gares du fichier SNCF : 12-24 9, 12-25 10, 12-26 0, 12-27 9, 12-28 10, 12-29 9, 12-30 0, 12-31 0, 01-01 10
- par gare le 2026-12-28 : Bruxelles Midi 3, Berlin Hbf-Lehrter Bahnhof Nord 2, Berlin Ostbahnhof 1, Mons 1, Aulnoye-Aymeries 1, Saint-Quentin 1, Paris Gare du Nord 1
- passages déjà dans les horaires publiés (même numéro, même gare, à 5 min près) : 12-24 0, 12-25 0, 12-26 0, 12-27 0, 12-28 0, 12-29 0, 12-30 0, 12-31 0, 01-01 0
- trains dont le numéro existe aussi dans le fichier SNCF le même jour : 12-24 0, 12-25 0, 12-26 0, 12-27 0, 12-28 0, 12-29 0, 12-30 0, 12-31 0, 01-01 0
_(durée : 6 s)_

## Thalys (pour mémoire : fusionné avec Eurostar)

Aucun jeu de données sur transport.data.gouv.fr.
_(durée : 0 s)_

## Le direct (Train Nomade) montre-t-il déjà ces trains ?

- Paris-Nord (87271007) : 21 passages dans le direct ; trains des opérateurs attendus dans la fenêtre : eurostar 8 ; retrouvés dans le direct (même numéro) : aucun
- Lille Europe (87223263) : 6 passages dans le direct ; trains des opérateurs attendus dans la fenêtre : aucun ; retrouvés dans le direct (même numéro) : aucun
- Paris-Gare-de-Lyon (87686006) : 35 passages dans le direct ; trains des opérateurs attendus dans la fenêtre : aucun ; retrouvés dans le direct (même numéro) : aucun
- Lyon Part-Dieu (87723197) : 65 passages dans le direct ; trains des opérateurs attendus dans la fenêtre : aucun ; retrouvés dans le direct (même numéro) : aucun
- Marseille Saint-Charles (87751008) : 38 passages dans le direct ; trains des opérateurs attendus dans la fenêtre : aucun ; retrouvés dans le direct (même numéro) : aucun
- Perpignan (87784009) : 12 passages dans le direct ; trains des opérateurs attendus dans la fenêtre : renfe 4 ; retrouvés dans le direct (même numéro) : aucun
_(durée : 15 s)_
