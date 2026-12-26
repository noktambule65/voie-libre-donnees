# Trains d'autres opérateurs : faisabilité de leur ajout aux horaires publiés

Mesuré le 2026-12-26 20:11 (heure de Paris), sans rien publier. Jours de la nuit : 2026-12-25 → 2027-01-02 ; jours ordinaires comptés en plus : 2027-01-09, 2027-01-12 ; exemples : 2026-12-28, 2026-12-29.

## En bref

- **ZOU ! Marseille–Toulon–Nice (Transdev Rail Sud Intermétropole)** : fichier 0.2 Mo ; trains en France le 12-28 : 32, jours ordinaires 33, 28 ; ajoutés sur 9 jours : 291 ; numéros déjà pris : 0 ; gares françaises : 9 ; arrêts français non rattachés : 0 ; rattachements à vérifier : 0 ; doublons probables : 0 ; règle du numéro : trip_short_name
- **Trains régionaux ZOU ! de la Région Sud (déjà dans le fichier SNCF ?)** : fichier 4.5 Mo ; trains en France le 12-28 : 745, jours ordinaires 661, 725 ; ajoutés sur 9 jours : 1155 ; numéros déjà pris : 4889 ; gares françaises : 221 ; arrêts français non rattachés : 3 ; rattachements à vérifier : 0 ; doublons probables : 0 ; règle du numéro : trip_short_name
- **Rodalies de Catalunya (Renfe Cercanías) : Latour-de-Carol, Cerbère** : fichier 15.6 Mo ; trains en France le 12-28 : 14, jours ordinaires 13, 14 ; ajoutés sur 9 jours : 120 ; numéros déjà pris : 0 ; gares françaises : 2 ; arrêts français non rattachés : 4 ; rattachements à vérifier : 1 ; doublons probables : 0 ; règle du numéro : trip_id (groupe 2)
- **Trains régionaux du Piémont (Trenitalia : Coni–Breil, Turin–Modane)** : fichier 0.4 Mo ; trains en France le 12-28 : 0, jours ordinaires 0, 0 ; ajoutés sur 9 jours : 0 ; numéros déjà pris : 0 ; gares françaises : 0 ; arrêts français non rattachés : 0 ; rattachements à vérifier : 0 ; doublons probables : 0 ; règle du numéro : trip_short_name
- **European Sleeper (fichier de la Mobility Database)** : fichier 3.8 Mo ; trains en France le 12-28 : 1, jours ordinaires 0, 1 ; ajoutés sur 9 jours : 5 ; numéros déjà pris : 0 ; gares françaises : 3 ; arrêts français non rattachés : 0 ; rattachements à vérifier : 0 ; doublons probables : 0 ; règle du numéro : route_short_name (chiffres)
- **European Sleeper dans le fichier allemand (gtfs.de, données DELFI)** : fichier 0.6 Mo ; trains en France le 12-28 : 0, jours ordinaires 0, 0 ; ajoutés sur 9 jours : 0 ; numéros déjà pris : 0 ; gares françaises : 0 ; arrêts français non rattachés : 0 ; rattachements à vérifier : 0 ; doublons probables : 0 ; règle du numéro : aucun
- **Trenitalia France (Frecciarossa)** : fichier 0.1 Mo ; trains en France le 12-28 : 22, jours ordinaires 16, 18 ; ajoutés sur 9 jours : 160 ; numéros déjà pris : 0 ; gares françaises : 10 ; arrêts français non rattachés : 2 ; rattachements à vérifier : 0 ; doublons probables : 0 ; règle du numéro : route_id


## Référence : fichier SNCF, avec Eurostar et Renfe ajoutés comme chaque nuit

- fichier SNCF : 4.8 Mo, lu en 4 s ; 3408 gares avec un code UIC (dont 3267 en France)
- trains SNCF par jour : 12-25 5411, 12-26 6136, 12-27 5560, 12-28 9902, 12-29 9881, 12-30 9885, 12-31 9827, 01-01 5497, 01-02 6329
- Eurostar : trains ajoutés 12-26 95, 12-27 118, 12-28 111, 12-29 106, 12-30 109, 12-31 100, 01-01 109, 01-02 99
- Renfe : trains ajoutés 12-25 3, 12-26 4, 12-27 4, 12-28 4, 12-29 4, 12-30 4, 12-31 4, 01-01 4, 01-02 4
_(durée : 4 s)_

## Catalogues

- transport.data.gouv.fr : 823 jeux de données
- Mobility Database : 8206 sources ; colonnes : `id, data_type, entity_type, location.country_code, location.subdivision_name, location.municipality, provider, is_official, name, note, feed_contact_email, static_reference, urls.direct_download, urls.authentication_type, urls.authentication_info, urls.api_key_parameter_name, urls.latest, urls.license, location.bounding_box.minimum_latitude, location.bounding_box.maximum_latitude, location.boundin…`
- jeux de données ferroviaires (mode « rail » ou titre) : 31
  - Agrégat des réseaux urbains et interurbains d'Auvergne-Rhône-Alpes · `agregat-oura` · Oùra · licence odc-odbl · GTFS · mis à jour 2026-12-23
  - Agrégat des réseaux urbains et interurbains de Bretagne · `base-de-donnees-multimodale-transports-publics-en-bretagne-korrigo-gtfs` · Région Bretagne · licence odc-odbl · GTFS, NeTEx · mis à jour 2026-12-25
  - Agrégat des réseaux urbains et interurbains de Normandie · `base-de-donnees-multimodale-des-reseaux-de-transport-public-normands` · Syndicat mixte Atoumod · licence lov2 · GTFS, NeTEx, gtfs-rt · mis à jour 2026-12-26
  - Agrégat des réseaux urbains et interurbains des Pays de la Loire · `arrets-horaires-et-circuits-des-lignes-de-transports-en-commun-en-pays-de-la-loire-gtfs-destineo-reseaux-aom-aleop-1` · Région des Pays de la Loire · licence odc-odbl · GTFS, NeTEx, SIRI, web · mis à jour 2026-12-25
  - Agrégat des réseaux urbains et interurbains du Grand Est · `agregat-des-reseaux-urbains-et-interurbains-en-region-grand-est` · Fluo Grand Est · licence lov2 · GTFS · mis à jour 2026-12-24
  - Gares de voyageurs du réseau ferré national · `gares-de-voyageurs-1` · SNCF · licence odc-odbl · csv, geojson, json, zip · mis à jour 2026-12-25
  - Gares du réseau ferré national · `liste-des-gares` · SNCF · licence odc-odbl · csv, geojson, json, zip · mis à jour 2022-03-24
  - Gares ferroviaires européennes · `trainline-libere-les-gares-europeennes` · Trainline · licence odc-odbl · csv, markdown · mis à jour 2026-11-25
  - Navette estivale SNGO! Giverny Vernon - Gare SNCF · `giverny-vernon-gare-sncf` · Syndicat mixte Atoumod · licence lov2 · GTFS, gtfs-rt · mis à jour 2026-11-08
  - Passages à niveau du Réseau Ferré National · `liste-des-passages-a-niveau` · SNCF · licence odc-odbl · csv, geojson, json, vnd.openxmlformats-officedocument.spreadsheetml.sheet, zip · mis à jour 2022-03-24
  - Réseau SNCF TGV, Intercités et TER · `horaires-sncf` · SNCF · licence odc-odbl · GTFS, NeTEx, SIRI Lite, gtfs-rt · mis à jour 2026-12-26
  - Réseau européen AVE Renfe · `horaires-ave-espagne-france` · RENFE VIAJEROS SOCIEDAD MERCANTIL ESTATA… · licence lov2 · GTFS, gtfs-rt · mis à jour 2026-12-26 · **déjà utilisé**
  - Réseau européen Eurostar · `eurostar-gtfs-plan-de-transport-et-temps-reel` · Eurostar · licence lov2 · GTFS, gtfs-rt · mis à jour 2026-12-25 · **déjà utilisé**
  - Réseau européen FlixBus et FlixTrain · `flixbus-horaires-theoriques-du-reseau-europeen-1` · Flixbus France · licence odc-odbl · GTFS, gtfs-rt, zip · mis à jour 2026-12-25
  - Réseau interurbain BreizhGo TER · `breizhgo-ter` · Région Bretagne · licence odc-odbl · GTFS, NeTEx · mis à jour 2026-11-19
  - Réseau interurbain Express ZOU ! · `lignes-des-reseaux-transport-zou-provence-alpes-cote-d-azur-express-3-3` · Région Provence-Alpes-Côte-d'Azur · licence lov2 · GTFS, NeTEx, gtfs-rt, other · mis à jour 2026-12-25
  - Réseau interurbain des Chemins de fer Corse · `gtfs-transport-horaires-chemins-de-fer-corse-1` · Collectivité de Corse · licence lov2 · GTFS · mis à jour 2026-03-03
  - Réseau maritime Brittany Ferries · `horaires-des-traversees-brittany-ferries` · Brittany Ferries · licence lov2 · GTFS · mis à jour 2026-12-23
  - Réseau maritime Corsica Ferries · `programme-des-rotations-corsica-ferries` · Corsica Ferries · licence lov2 · GTFS · mis à jour 2025-12-26
  - Réseau maritime Transmanche Ferries · `transmanche-ferries` · Syndicat mixte Atoumod · licence lov2 · GTFS · mis à jour 2026-12-08
  - Réseau national Trenitalia France · `horaires-des-trains-trenitalia-france` · TRENITALIA FRANCE · licence lov2 · GTFS, gtfs-rt · mis à jour 2026-12-26
  - Réseau urbain Lignes d'Azur · `donnees-statiques-et-dynamiques-du-reseau-de-transport-lignes-dazur` · Métropole Nice Côte d'Azur · licence lov2 · GTFS, NeTEx, SIRI, gtfs-rt · mis à jour 2026-12-26
  - Réseau urbain Soléa · `offre-de-transport-solea-et-tram-train-en-format-gtfs-1` · Mulhouse Alsace Agglomération · licence lov2 · GTFS · mis à jour 2026-11-18
  - Réseau urbain et scolaire Ycéo · `yceo-arrets-horaires-et-lignes-urbaines-et-scolaires-gtfs-1` · Saint-Nazaire agglo - La CARENE · licence lov2 · GTFS · mis à jour 2026-12-25
  - Réseaux urbains de la Métropole Aix-Marseille-Provence · `reseaux-de-transports-en-commun-de-la-metropole-daix-marseille-provence-et-des-bouches-du-rhone` · Métropole d'Aix-Marseille-Provence · licence lov2 · GTFS, SIRI, gtfs-rt · mis à jour 2026-12-25
  - Réseaux urbains et interurbains d'Île-de-France Mobilités (IDFM) · `reseau-urbain-et-interurbain-dile-de-france-mobilites` · Île-de-France Mobilités · licence mobility-licence · GTFS, NeTEx, SIRI Lite, pdf, web · mis à jour 2026-12-25
  - SNCF Transilien · `horaires-des-lignes-transilien-1` · SNCF · licence odc-odbl · GTFS, NeTEx · mis à jour 2026-12-25
  - Trains régionaux Hauts-de-France mobilités · `horaires-theoriques-de-loffre-du-reseau-ferre-regional-de-transport` · Région Hauts-de-France · licence notspecified · GTFS, NeTEx · mis à jour 2026-12-25
  - Trains régionaux ZOU ! · `trains-zou-en-provence-alpes-cote-dazur` · Région Provence-Alpes-Côte-d'Azur · licence lov2 · GTFS, NeTEx, gtfs-rt · mis à jour 2026-12-02
  - Trains régionaux ZOU ! - Transdev Rail Sud Intermétropole · `zou` · Transdev Rail Sud Intermétropole · licence lov2 · GTFS, NeTEx, gtfs-rt · mis à jour 2026-12-25
  - VLS C Vélo Clermont-Ferrand · `etat-des-stations-de-velos-en-libre-service-c-velo-gbfs-du-syndicat-mixte-des-transports-en-commun-de-lagglomeration-clermontoise-smtc-ac-1` · Clermont Auvergne Métropole · licence lov2 · csv, gbfs, json · mis à jour 2026-12-25
_(durée : 1 s)_

## ZOU ! Marseille–Toulon–Nice (Transdev Rail Sud Intermétropole)

- data.gouv.fr : **ZOU !** · Transdev Rail Sud Intermétropole · licence **lov2** · mis à jour 2026-12-26 · fréquence punctual
  - « netex.zip » · zip · https://static.data.gouv.fr/resources/zou/20260413-094414/netex.zip · 2026-04-13T09:44 · 1.20 Mo
  - « GTFS Schedule : les horaires théoriques, les arrêts, les cal… » · zip · https://www.data.gouv.fr/fr/datasets/r/30782be6-90aa-40bb-940a-cb881a95ad26 · 2026-12-21T16:07
  - « GTFS Realtime – TripUpdate : les données de suivi en temps r… » · pb · https://qommutef8e7.blob.core.windows.net/out-gtfs-rt-trip-update/gtfs-rt-trip-updates.pb?sp=r&st=20… · 2026-12-26T05:14
- transport.data.gouv.fr : **Trains régionaux ZOU ! - Transdev Rail Sud Intermétropole** · `zou` · producteur Transdev Rail Sud Intermétropole · licence **lov2** · mis à jour 2026-12-25T19:04:21.000000Z
  - « netex.zip » · netex · https://www.data.gouv.fr/api/1/datasets/r/986bfcdc-0524-44f4-bf93-056bc1f355d6 · mise à jour 2026-04-13T09:44
  - « GTFS Realtime – TripUpdate : les données de suivi en temps r… » · gtfs-rt · https://www.data.gouv.fr/api/1/datasets/r/74db080b-3d7c-4f30-8811-b344e79f4092 · mise à jour 2026-12-25T19:04
  - « GTFS Schedule : les horaires théoriques, les arrêts, les cal… » · gtfs · https://www.data.gouv.fr/api/1/datasets/r/764d6d5b-d04e-4aa7-94b7-f8b2274d2964 · validité 2026-12-21 → 2027-07-08 · mise à jour 2026-12-21T16:07
- Mobility Database `tdg-83448` · Transdev Rail Sud Intermétropole · Trains régionaux ZOU ! - Transdev Rail Sud Intermé… · état active · source https://www.data.gouv.fr/api/1/datasets/r/764d6d5b-d04e-4aa7-94b7-f8b2274d2964 · licence https://www.data.gouv.fr/pages/legal/licences/etalab-2.0
- **fichier lu** : https://www.data.gouv.fr/api/1/datasets/r/764d6d5b-d04e-4aa7-94b7-f8b2274d2964 · 0.19 Mo en 1.5 s

### Fichier

- contenu : agency.txt 0.00 Mo, attributions.txt 0.00 Mo, calendar_dates.txt 0.04 Mo, feed_info.txt 0.00 Mo, routes.txt 0.00 Mo, stop_times.txt 2.62 Mo, stops.txt 0.00 Mo, trips.txt 0.52 Mo
- colonnes de trips.txt : `trip_id, route_id, service_id, trip_headsign, trip_short_name, direction_id, block_id, shape_id, wheelchair_accessible`
- colonnes de routes.txt : `route_id, agency_id, route_short_name, route_long_name, route_desc, route_type, route_url, route_color, route_text_color`
- colonnes de stops.txt : `stop_id, stop_code, stop_name, stop_desc, stop_lat, stop_lon, zone_id, stop_url, location_type, parent_station, stop_timezone, wheelchair_boarding, level_id, platform_code`
- colonnes de stop_times.txt : `trip_id, arrival_time, departure_time, stop_id, stop_sequence, stop_headsign, pickup_type, drop_off_type, shape_dist_traveled, timepoint`
- agency.txt : `{"agency_id": "5241", "agency_name": "TransDev RAIL_5241", "agency_url": "https://www.transdev.com", "agency_timezone": "Europe/Paris", "agency_lang": "fr", "agency_phone": "", "agency_fare_url": "", "agency_email": ""}`
- feed_info.txt : `{"feed_publisher_name": "TransDev RAIL_5241", "feed_publisher_url": "https://www.transdev.com", "feed_lang": "fr", "feed_start_date": "20261219", "feed_end_date": "20270708", "feed_version": ""}`
- attributions.txt : `{"route_id": "SUD_IV15", "organization_name": "Transdev", "is_operator": "1"}`
- attributions.txt : `{"route_id": "SUD_SR15", "organization_name": "Transdev", "is_operator": "1"}`
- circulations du 2026-12-21 au 2027-07-08
- trajets : 5879 ; lignes d'horaires : 48597 ; trajets avec un arrêt en France : 5879
- lignes concernées : `SUD_IV15` SUD_IV15 « Nice - Marseille » type 100 ×5879

### Numéros des trains

- trajet : `{"trip_id": "17466@2026-12-21", "route_id": "SUD_IV15", "service_id": "U_ihEgJAetVw5KNt27Cd1OwOxMkzk=_Mon_2026-12-21", "trip_headsign": "", "trip_short_name": "17466", "direction_id": "1", "block_id": "", "shape_id": "", "wheelchair_accessible": "1"}`
- trajet : `{"trip_id": "17466@2026-12-22", "route_id": "SUD_IV15", "service_id": "U_ihEgJAetVw5KNt27Cd1OwOxMkzk=_Tue_2026-12-22", "trip_headsign": "", "trip_short_name": "17466", "direction_id": "1", "block_id": "", "shape_id": "", "wheelchair_accessible": "1"}`
- trajet : `{"trip_id": "17466@2026-12-23", "route_id": "SUD_IV15", "service_id": "U_ihEgJAetVw5KNt27Cd1OwOxMkzk=_Wed_2026-12-23", "trip_headsign": "", "trip_short_name": "17466", "direction_id": "1", "block_id": "", "shape_id": "", "wheelchair_accessible": "1"}`
- trajet : `{"trip_id": "17466@2026-12-24", "route_id": "SUD_IV15", "service_id": "U_ihEgJAetVw5KNt27Cd1OwOxMkzk=_Thu_2026-12-24", "trip_headsign": "", "trip_short_name": "17466", "direction_id": "1", "block_id": "", "shape_id": "", "wheelchair_accessible": "1"}`
- trajet : `{"trip_id": "17466@2026-12-28", "route_id": "SUD_IV15", "service_id": "U_ihEgJAetVw5KNt27Cd1OwOxMkzk=_Mon_2026-12-28", "trip_headsign": "", "trip_short_name": "17466", "direction_id": "1", "block_id": "", "shape_id": "", "wheelchair_accessible": "1"}`
- trajet : `{"trip_id": "17466@2026-12-29", "route_id": "SUD_IV15", "service_id": "U_ihEgJAetVw5KNt27Cd1OwOxMkzk=_Tue_2026-12-29", "trip_headsign": "", "trip_short_name": "17466", "direction_id": "1", "block_id": "", "shape_id": "", "wheelchair_accessible": "1"}`
- `trip_short_name` : 5879 trajets sur 5879 ; ex. 17466, 17466, 17466, 17466, 17466 ; sur les jours de la nuit : 291 numéros-jours, 0 portés par plusieurs trajets le même jour, **0 déjà pris** (SNCF, Eurostar, Renfe)
- `trip_id (groupe 1)` : 5879 trajets sur 5879 ; ex. 17466, 17466, 17466, 17466, 17466 ; sur les jours de la nuit : 291 numéros-jours, 0 portés par plusieurs trajets le même jour, **0 déjà pris** (SNCF, Eurostar, Renfe)
- `trip_id (groupe 2)` : 5879 trajets sur 5879 ; ex. 2026, 2026, 2026, 2026, 2026 ; sur les jours de la nuit : 9 numéros-jours, 9 portés par plusieurs trajets le même jour, **0 déjà pris** (SNCF, Eurostar, Renfe)
- règle retenue « auto » : trip_short_name × 5879

### Simulation de la nuit (programme/etrangers.py)

- lecture et simulation : 0 s (téléchargement : 2 s)
- gares françaises desservies : 9 ; arrêts hors du fichier SNCF : 0 () ; trajets sans arrêt en France écartés : 0 ; simples passages retirés : 0 ; heures mises à l'heure locale : 0
- trains qui s'arrêtent en France, par jour : 12-25 33, 12-26 33, 12-27 31, 12-28 32, 12-29 32, 12-30 32, 12-31 32, 01-01 33, 01-02 33, 01-09 33, 01-12 28
- trains ajoutés : 12-25 33, 12-26 33, 12-27 31, 12-28 32, 12-29 32, 12-30 32, 12-31 32, 01-01 33, 01-02 33 ; tronçons retirés : 0
- **numéros déjà pris le même jour (train écarté) : 0**
- gares du fichier SNCF desservies le 2026-12-28 (passages ; arrêts intermédiaires à 0 min) : Nice-Ville 32, Nice Saint-Augustin 32, Antibes 32, Cannes 32, Saint-Raphaël Valescure 32, Les Arcs - Draguignan 32, Toulon 32, Marseille Saint-Charles 32, Carnoules 13
- heures qui reculent le long d'un parcours (jours témoins) : 0
- arrêts rattachés à une gare du fichier SNCF (9) : Antibes → Antibes (87757674) à 39 m par position; Cannes → Cannes (87757625) à 8 m par position; Carnoules → Carnoules (87755371) à 13 m par position; Les Arcs-Draguignan → Les Arcs - Draguignan (87755447) à 23 m par position; Marseille-St-Charles → Marseille Saint-Charles (87751008) à 0 m par position; Nice-St-Augustin → Nice Saint-Augustin (87756254) à 0 m par position; Nice-Ville → Nice-Ville (87756056) à 0 m par position; St-Raphaël-Valescure → Saint-Raphaël Valescure (87757526) à 29 m par position; Toulon → Toulon (87755009) à 9 m par position
- **arrêts proches d'une gare française mais non rattachés (0)** : aucun
- **doublons probables avec les horaires publiés (jours témoins) : 0**

### Passages dans les gares témoins (après simulation)

- Marseille Saint-Charles (87751008) le 2026-12-28 : 32 passages : 05:57 05:57 17467 Marseille Saint-Charles → Nice-Ville · 06:57 06:57 17469 Marseille Saint-Charles → Nice-Ville · 07:57 07:57 17471 Marseille Saint-Charles → Nice-Ville · 08:04 08:04 17466 Nice-Ville → Marseille Saint-Charles · 08:57 08:57 17473 Marseille Saint-Charles → Nice-Ville · 09:03 09:03 17468 Nice-Ville → Marseille Saint-Charles · 09:57 09:57 17475 Marseille Saint-Charles → Nice-Ville · 10:03 10:03 17470 Nice-Ville → Marseille Saint-Charles · 10:57 10:57 17477 Marseille Saint-Charles → Nice-Ville · 11:06 11:06 17472 Nice-Ville → Marseille Saint-Charles · 11:57 11:57 17479 Marseille Saint-Charles → Nice-Ville · 12:03 12:03 17474 Nice-Ville → Marseille Saint-Charles · 12:55 12:55 17481 Marseille Saint-Charles → Nice-Ville · 13:03 13:03 17476 Nice-Ville → Marseille Saint-Charles · 13:57 13:57 17483 Marseille Saint-Charles → Nice-Ville · 14:06 14:06 17478 Nice-Ville → Marseille Saint-Charles · 14:57 14:57 17485 Marseille Saint-Charles → Nice-Ville · 15:03 15:03 17480 Nice-Ville → Marseille Saint-Charles · 15:57 15:57 17487 Marseille Saint-Charles → Nice-Ville · 16:03 16:03 17482 Nice-Ville → Marseille Saint-Charles · 16:57 16:57 17489 Marseille Saint-Charles → Nice-Ville · 17:03 17:03 17484 Nice-Ville → Marseille Saint-Charles · 17:55 17:55 17491 Marseille Saint-Charles → Nice-Ville · 18:03 18:03 17486 Nice-Ville → Marseille Saint-Charles · 18:57 18:57 17493 Marseille Saint-Charles → Nice-Ville · 19:03 19:03 17488 Nice-Ville → Marseille Saint-Charles · 19:57 19:57 17495 Marseille Saint-Charles → Nice-Ville · 20:03 20:03 17490 Nice-Ville → Marseille Saint-Charles · 20:57 20:57 17497 Marseille Saint-Charles → Nice-Ville · 21:03 21:03 17492 Nice-Ville → Marseille Saint-Charles · 22:03 22:03 17494 Nice-Ville → Marseille Saint-Charles · 23:03 23:03 17496 Nice-Ville → Marseille Saint-Charles
- Marseille Saint-Charles (87751008) le 2026-12-29 : 32 passages : 05:57 05:57 17467 Marseille Saint-Charles → Nice-Ville · 06:57 06:57 17469 Marseille Saint-Charles → Nice-Ville · 07:57 07:57 17471 Marseille Saint-Charles → Nice-Ville · 08:03 08:03 17466 Nice-Ville → Marseille Saint-Charles · 08:57 08:57 17473 Marseille Saint-Charles → Nice-Ville · 09:03 09:03 17468 Nice-Ville → Marseille Saint-Charles · 09:57 09:57 17475 Marseille Saint-Charles → Nice-Ville · 10:03 10:03 17470 Nice-Ville → Marseille Saint-Charles · 10:57 10:57 17477 Marseille Saint-Charles → Nice-Ville · 11:06 11:06 17472 Nice-Ville → Marseille Saint-Charles · 11:57 11:57 17479 Marseille Saint-Charles → Nice-Ville · 12:03 12:03 17474 Nice-Ville → Marseille Saint-Charles · 12:55 12:55 17481 Marseille Saint-Charles → Nice-Ville · 13:03 13:03 17476 Nice-Ville → Marseille Saint-Charles · 13:57 13:57 17483 Marseille Saint-Charles → Nice-Ville · 14:06 14:06 17478 Nice-Ville → Marseille Saint-Charles · 14:57 14:57 17485 Marseille Saint-Charles → Nice-Ville · 15:03 15:03 17480 Nice-Ville → Marseille Saint-Charles · 15:57 15:57 17487 Marseille Saint-Charles → Nice-Ville · 16:03 16:03 17482 Nice-Ville → Marseille Saint-Charles · 16:57 16:57 17489 Marseille Saint-Charles → Nice-Ville · 17:03 17:03 17484 Nice-Ville → Marseille Saint-Charles · 17:55 17:55 17491 Marseille Saint-Charles → Nice-Ville · 18:03 18:03 17486 Nice-Ville → Marseille Saint-Charles · 18:57 18:57 17493 Marseille Saint-Charles → Nice-Ville · 19:03 19:03 17488 Nice-Ville → Marseille Saint-Charles · 19:57 19:57 17495 Marseille Saint-Charles → Nice-Ville · 20:03 20:03 17490 Nice-Ville → Marseille Saint-Charles · 20:57 20:57 17497 Marseille Saint-Charles → Nice-Ville · 21:03 21:03 17492 Nice-Ville → Marseille Saint-Charles · 22:03 22:03 17494 Nice-Ville → Marseille Saint-Charles · 23:03 23:03 17496 Nice-Ville → Marseille Saint-Charles
- Toulon (87755009) le 2026-12-28 : 32 passages : 06:40 06:43 17467 Marseille Saint-Charles → Nice-Ville · 07:15 07:18 17466 Nice-Ville → Marseille Saint-Charles · 07:42 07:45 17469 Marseille Saint-Charles → Nice-Ville · 08:15 08:18 17468 Nice-Ville → Marseille Saint-Charles · 08:40 08:43 17471 Marseille Saint-Charles → Nice-Ville · 09:16 09:19 17470 Nice-Ville → Marseille Saint-Charles · 09:40 09:43 17473 Marseille Saint-Charles → Nice-Ville · 10:16 10:19 17472 Nice-Ville → Marseille Saint-Charles · 10:40 10:43 17475 Marseille Saint-Charles → Nice-Ville · 11:16 11:19 17474 Nice-Ville → Marseille Saint-Charles · 11:40 11:43 17477 Marseille Saint-Charles → Nice-Ville · 12:16 12:19 17476 Nice-Ville → Marseille Saint-Charles · 12:40 12:43 17479 Marseille Saint-Charles → Nice-Ville · 13:16 13:19 17478 Nice-Ville → Marseille Saint-Charles · 13:40 13:43 17481 Marseille Saint-Charles → Nice-Ville · 14:16 14:19 17480 Nice-Ville → Marseille Saint-Charles · 14:40 14:43 17483 Marseille Saint-Charles → Nice-Ville · 15:16 15:19 17482 Nice-Ville → Marseille Saint-Charles · 15:40 15:43 17485 Marseille Saint-Charles → Nice-Ville · 16:16 16:19 17484 Nice-Ville → Marseille Saint-Charles · 16:40 16:43 17487 Marseille Saint-Charles → Nice-Ville · 17:16 17:19 17486 Nice-Ville → Marseille Saint-Charles · 17:40 17:43 17489 Marseille Saint-Charles → Nice-Ville · 18:12 18:15 17488 Nice-Ville → Marseille Saint-Charles · 18:40 18:43 17491 Marseille Saint-Charles → Nice-Ville · 19:14 19:17 17490 Nice-Ville → Marseille Saint-Charles · 19:44 19:47 17493 Marseille Saint-Charles → Nice-Ville · 20:16 20:19 17492 Nice-Ville → Marseille Saint-Charles · 20:40 20:43 17495 Marseille Saint-Charles → Nice-Ville · 21:17 21:20 17494 Nice-Ville → Marseille Saint-Charles · 21:40 21:43 17497 Marseille Saint-Charles → Nice-Ville · 22:16 22:19 17496 Nice-Ville → Marseille Saint-Charles
- Toulon (87755009) le 2026-12-29 : 32 passages : 06:40 06:43 17467 Marseille Saint-Charles → Nice-Ville · 07:15 07:18 17466 Nice-Ville → Marseille Saint-Charles · 07:42 07:45 17469 Marseille Saint-Charles → Nice-Ville · 08:15 08:18 17468 Nice-Ville → Marseille Saint-Charles · 08:40 08:43 17471 Marseille Saint-Charles → Nice-Ville · 09:16 09:19 17470 Nice-Ville → Marseille Saint-Charles · 09:40 09:43 17473 Marseille Saint-Charles → Nice-Ville · 10:16 10:19 17472 Nice-Ville → Marseille Saint-Charles · 10:40 10:43 17475 Marseille Saint-Charles → Nice-Ville · 11:16 11:19 17474 Nice-Ville → Marseille Saint-Charles · 11:40 11:43 17477 Marseille Saint-Charles → Nice-Ville · 12:16 12:19 17476 Nice-Ville → Marseille Saint-Charles · 12:40 12:43 17479 Marseille Saint-Charles → Nice-Ville · 13:16 13:19 17478 Nice-Ville → Marseille Saint-Charles · 13:40 13:43 17481 Marseille Saint-Charles → Nice-Ville · 14:16 14:19 17480 Nice-Ville → Marseille Saint-Charles · 14:40 14:43 17483 Marseille Saint-Charles → Nice-Ville · 15:16 15:19 17482 Nice-Ville → Marseille Saint-Charles · 15:40 15:43 17485 Marseille Saint-Charles → Nice-Ville · 16:16 16:19 17484 Nice-Ville → Marseille Saint-Charles · 16:40 16:43 17487 Marseille Saint-Charles → Nice-Ville · 17:16 17:19 17486 Nice-Ville → Marseille Saint-Charles · 17:40 17:43 17489 Marseille Saint-Charles → Nice-Ville · 18:12 18:15 17488 Nice-Ville → Marseille Saint-Charles · 18:40 18:43 17491 Marseille Saint-Charles → Nice-Ville · 19:14 19:17 17490 Nice-Ville → Marseille Saint-Charles · 19:44 19:47 17493 Marseille Saint-Charles → Nice-Ville · 20:16 20:19 17492 Nice-Ville → Marseille Saint-Charles · 20:40 20:43 17495 Marseille Saint-Charles → Nice-Ville · 21:17 21:20 17494 Nice-Ville → Marseille Saint-Charles · 21:40 21:43 17497 Marseille Saint-Charles → Nice-Ville · 22:16 22:19 17496 Nice-Ville → Marseille Saint-Charles
- Cannes (87757625) le 2026-12-28 : 32 passages : 06:00 06:02 17466 Nice-Ville → Marseille Saint-Charles · 06:54 06:57 17468 Nice-Ville → Marseille Saint-Charles · 07:54 07:57 17470 Nice-Ville → Marseille Saint-Charles · 08:03 08:06 17467 Marseille Saint-Charles → Nice-Ville · 08:54 08:57 17472 Nice-Ville → Marseille Saint-Charles · 09:03 09:06 17469 Marseille Saint-Charles → Nice-Ville · 09:57 10:00 17474 Nice-Ville → Marseille Saint-Charles · 10:03 10:06 17471 Marseille Saint-Charles → Nice-Ville · 10:59 11:02 17476 Nice-Ville → Marseille Saint-Charles · 11:03 11:06 17473 Marseille Saint-Charles → Nice-Ville · 11:54 11:57 17478 Nice-Ville → Marseille Saint-Charles · 12:03 12:06 17475 Marseille Saint-Charles → Nice-Ville · 12:54 12:57 17480 Nice-Ville → Marseille Saint-Charles · 13:03 13:06 17477 Marseille Saint-Charles → Nice-Ville · 13:54 13:57 17482 Nice-Ville → Marseille Saint-Charles · 14:02 14:05 17479 Marseille Saint-Charles → Nice-Ville · 14:54 14:57 17484 Nice-Ville → Marseille Saint-Charles · 15:03 15:06 17481 Marseille Saint-Charles → Nice-Ville · 15:57 16:00 17486 Nice-Ville → Marseille Saint-Charles · 16:03 16:06 17483 Marseille Saint-Charles → Nice-Ville · 16:54 16:57 17488 Nice-Ville → Marseille Saint-Charles · 17:03 17:06 17485 Marseille Saint-Charles → Nice-Ville · 17:54 17:57 17490 Nice-Ville → Marseille Saint-Charles · 18:02 18:05 17487 Marseille Saint-Charles → Nice-Ville · 18:54 18:57 17492 Nice-Ville → Marseille Saint-Charles · 19:03 19:06 17489 Marseille Saint-Charles → Nice-Ville · 19:58 20:01 17494 Nice-Ville → Marseille Saint-Charles · 20:03 20:06 17491 Marseille Saint-Charles → Nice-Ville · 20:54 20:57 17496 Nice-Ville → Marseille Saint-Charles · 21:14 21:17 17493 Marseille Saint-Charles → Nice-Ville · 22:01 22:04 17495 Marseille Saint-Charles → Nice-Ville · 23:03 23:06 17497 Marseille Saint-Charles → Nice-Ville
- Cannes (87757625) le 2026-12-29 : 32 passages : 06:00 06:02 17466 Nice-Ville → Marseille Saint-Charles · 06:54 06:57 17468 Nice-Ville → Marseille Saint-Charles · 07:54 07:57 17470 Nice-Ville → Marseille Saint-Charles · 08:03 08:06 17467 Marseille Saint-Charles → Nice-Ville · 08:54 08:57 17472 Nice-Ville → Marseille Saint-Charles · 09:03 09:06 17469 Marseille Saint-Charles → Nice-Ville · 09:57 10:00 17474 Nice-Ville → Marseille Saint-Charles · 10:03 10:06 17471 Marseille Saint-Charles → Nice-Ville · 10:59 11:02 17476 Nice-Ville → Marseille Saint-Charles · 11:03 11:06 17473 Marseille Saint-Charles → Nice-Ville · 11:54 11:57 17478 Nice-Ville → Marseille Saint-Charles · 12:03 12:06 17475 Marseille Saint-Charles → Nice-Ville · 12:54 12:57 17480 Nice-Ville → Marseille Saint-Charles · 13:03 13:06 17477 Marseille Saint-Charles → Nice-Ville · 13:54 13:57 17482 Nice-Ville → Marseille Saint-Charles · 14:02 14:05 17479 Marseille Saint-Charles → Nice-Ville · 14:54 14:57 17484 Nice-Ville → Marseille Saint-Charles · 15:03 15:06 17481 Marseille Saint-Charles → Nice-Ville · 15:57 16:00 17486 Nice-Ville → Marseille Saint-Charles · 16:03 16:06 17483 Marseille Saint-Charles → Nice-Ville · 16:54 16:57 17488 Nice-Ville → Marseille Saint-Charles · 17:03 17:06 17485 Marseille Saint-Charles → Nice-Ville · 17:54 17:57 17490 Nice-Ville → Marseille Saint-Charles · 18:02 18:05 17487 Marseille Saint-Charles → Nice-Ville · 18:54 18:57 17492 Nice-Ville → Marseille Saint-Charles · 19:03 19:06 17489 Marseille Saint-Charles → Nice-Ville · 19:58 20:01 17494 Nice-Ville → Marseille Saint-Charles · 20:03 20:06 17491 Marseille Saint-Charles → Nice-Ville · 20:54 20:57 17496 Nice-Ville → Marseille Saint-Charles · 21:14 21:17 17493 Marseille Saint-Charles → Nice-Ville · 22:01 22:04 17495 Marseille Saint-Charles → Nice-Ville · 23:03 23:06 17497 Marseille Saint-Charles → Nice-Ville
- Nice-Ville (87756056) le 2026-12-28 : 32 passages : 05:35 05:35 17466 Nice-Ville → Marseille Saint-Charles · 06:25 06:25 17468 Nice-Ville → Marseille Saint-Charles · 07:25 07:25 17470 Nice-Ville → Marseille Saint-Charles · 08:25 08:25 17472 Nice-Ville → Marseille Saint-Charles · 08:37 08:37 17467 Marseille Saint-Charles → Nice-Ville · 09:18 09:18 17474 Nice-Ville → Marseille Saint-Charles · 09:37 09:37 17469 Marseille Saint-Charles → Nice-Ville · 10:25 10:25 17476 Nice-Ville → Marseille Saint-Charles · 10:37 10:37 17471 Marseille Saint-Charles → Nice-Ville · 11:25 11:25 17478 Nice-Ville → Marseille Saint-Charles · 11:37 11:37 17473 Marseille Saint-Charles → Nice-Ville · 12:25 12:25 17480 Nice-Ville → Marseille Saint-Charles · 12:37 12:37 17475 Marseille Saint-Charles → Nice-Ville · 13:25 13:25 17482 Nice-Ville → Marseille Saint-Charles · 13:37 13:37 17477 Marseille Saint-Charles → Nice-Ville · 14:25 14:25 17484 Nice-Ville → Marseille Saint-Charles · 14:40 14:40 17479 Marseille Saint-Charles → Nice-Ville · 15:25 15:25 17486 Nice-Ville → Marseille Saint-Charles · 15:37 15:37 17481 Marseille Saint-Charles → Nice-Ville · 16:25 16:25 17488 Nice-Ville → Marseille Saint-Charles · 16:37 16:37 17483 Marseille Saint-Charles → Nice-Ville · 17:25 17:25 17490 Nice-Ville → Marseille Saint-Charles · 17:40 17:40 17485 Marseille Saint-Charles → Nice-Ville · 18:25 18:25 17492 Nice-Ville → Marseille Saint-Charles · 18:39 18:39 17487 Marseille Saint-Charles → Nice-Ville · 19:25 19:25 17494 Nice-Ville → Marseille Saint-Charles · 19:37 19:37 17489 Marseille Saint-Charles → Nice-Ville · 20:25 20:25 17496 Nice-Ville → Marseille Saint-Charles · 20:37 20:37 17491 Marseille Saint-Charles → Nice-Ville · 21:46 21:46 17493 Marseille Saint-Charles → Nice-Ville · 22:34 22:34 17495 Marseille Saint-Charles → Nice-Ville · 23:37 23:37 17497 Marseille Saint-Charles → Nice-Ville
- Nice-Ville (87756056) le 2026-12-29 : 32 passages : 05:35 05:35 17466 Nice-Ville → Marseille Saint-Charles · 06:25 06:25 17468 Nice-Ville → Marseille Saint-Charles · 07:25 07:25 17470 Nice-Ville → Marseille Saint-Charles · 08:25 08:25 17472 Nice-Ville → Marseille Saint-Charles · 08:37 08:37 17467 Marseille Saint-Charles → Nice-Ville · 09:18 09:18 17474 Nice-Ville → Marseille Saint-Charles · 09:37 09:37 17469 Marseille Saint-Charles → Nice-Ville · 10:25 10:25 17476 Nice-Ville → Marseille Saint-Charles · 10:37 10:37 17471 Marseille Saint-Charles → Nice-Ville · 11:25 11:25 17478 Nice-Ville → Marseille Saint-Charles · 11:37 11:37 17473 Marseille Saint-Charles → Nice-Ville · 12:25 12:25 17480 Nice-Ville → Marseille Saint-Charles · 12:37 12:37 17475 Marseille Saint-Charles → Nice-Ville · 13:25 13:25 17482 Nice-Ville → Marseille Saint-Charles · 13:37 13:37 17477 Marseille Saint-Charles → Nice-Ville · 14:25 14:25 17484 Nice-Ville → Marseille Saint-Charles · 14:40 14:40 17479 Marseille Saint-Charles → Nice-Ville · 15:25 15:25 17486 Nice-Ville → Marseille Saint-Charles · 15:37 15:37 17481 Marseille Saint-Charles → Nice-Ville · 16:25 16:25 17488 Nice-Ville → Marseille Saint-Charles · 16:37 16:37 17483 Marseille Saint-Charles → Nice-Ville · 17:25 17:25 17490 Nice-Ville → Marseille Saint-Charles · 17:40 17:40 17485 Marseille Saint-Charles → Nice-Ville · 18:25 18:25 17492 Nice-Ville → Marseille Saint-Charles · 18:39 18:39 17487 Marseille Saint-Charles → Nice-Ville · 19:25 19:25 17494 Nice-Ville → Marseille Saint-Charles · 19:37 19:37 17489 Marseille Saint-Charles → Nice-Ville · 20:25 20:25 17496 Nice-Ville → Marseille Saint-Charles · 20:37 20:37 17491 Marseille Saint-Charles → Nice-Ville · 21:46 21:46 17493 Marseille Saint-Charles → Nice-Ville · 22:34 22:34 17495 Marseille Saint-Charles → Nice-Ville · 23:37 23:37 17497 Marseille Saint-Charles → Nice-Ville

### Temps réel publié par l'opérateur

- https://www.data.gouv.fr/api/1/datasets/r/74db080b-3d7c-4f30-8811-b344e79f4092 : 40115 octets en 0.7 s ; 128 entités (trajet 128) ; trajets reconnus dans le fichier d'horaires : 128/128 ; dont trajets qui s'arrêtent en France : 128 ; retards non nuls : 32
  - `{"arrets": 8, "id": "17481@2026-12-27", "sorte": "trajet", "trip_id": "17481@2026-12-27", "start_time": "11:12:00", "start_date": "20261227", "route_id": "SUD_IV15", "retards": []}`
  - `{"arrets": 8, "id": "17466@2026-12-29", "sorte": "trajet", "trip_id": "17466@2026-12-29", "start_time": "04:12:00", "start_date": "20261229", "route_id": "SUD_IV15", "retards": []}`
  - `{"arrets": 9, "id": "17472@2026-12-29", "sorte": "trajet", "trip_id": "17472@2026-12-29", "start_time": "07:12:00", "start_date": "20261229", "route_id": "SUD_IV15", "retards": []}`
  - `{"arrets": 8, "id": "17477@2026-12-28", "sorte": "trajet", "trip_id": "17477@2026-12-28", "start_time": "09:12:00", "start_date": "20261228", "route_id": "SUD_IV15", "retards": []}`
_(durée : 3 s)_

## Trains régionaux ZOU ! de la Région Sud (déjà dans le fichier SNCF ?)

- transport.data.gouv.fr : **Trains régionaux ZOU !** · `trains-zou-en-provence-alpes-cote-dazur` · producteur Région Provence-Alpes-Côte-d'Azur · licence **lov2** · mis à jour 2026-12-02T00:00:00.000000Z
  - « Trains ZOU ( Format NETEX) » · netex · https://www.data.gouv.fr/api/1/datasets/r/f21f755c-bf00-408a-9391-88f241b01afc · validité 2026-12-23 → 2027-06-22 · mise à jour 2026-08-07T00:00
  - « Trains ZOU ( Format GTFS-RT)_Service Alert » · gtfs-rt · https://www.data.gouv.fr/api/1/datasets/r/bb9bdc1b-8919-4032-928a-5ad8e6e9085a · mise à jour 2026-08-07T00:00
  - « Trains ZOU ( Format GTFS-RT)_trips » · gtfs-rt · https://www.data.gouv.fr/api/1/datasets/r/a19e1138-12a2-4760-b458-34953849d15a · mise à jour 2026-08-07T00:00
  - « Trains ZOU ( Format GTFS) » · gtfs · https://www.data.gouv.fr/api/1/datasets/r/305e9881-044a-4bfd-92c0-3ad18225e193 · validité 2026-12-22 → 2027-06-21 · mise à jour 2026-12-02T00:00
  - « Trains ZOU ( Format GTFS) » · gtfs · https://www.data.gouv.fr/api/1/datasets/r/0a554ecc-a9b7-490c-a4ad-bbd8a0dc0ded · validité 2026-12-23 → 2027-06-22 · mise à jour 2026-04-17T00:00
- Mobility Database `tdg-83647` · Région Provence-Alpes-Côte-d'Azur · Trains régionaux ZOU ! · état deprecated · source https://www.data.gouv.fr/api/1/datasets/r/07cedea1-d25e-45fc-882a-0299e211d549 · licence https://www.data.gouv.fr/pages/legal/licences/etalab-2.0
- Mobility Database `tdg-83990` · Région Provence-Alpes-Côte-d'Azur · Trains régionaux ZOU ! · état active · source https://www.data.gouv.fr/api/1/datasets/r/0a554ecc-a9b7-490c-a4ad-bbd8a0dc0ded · licence https://www.data.gouv.fr/pages/legal/licences/etalab-2.0
- **fichier lu** : https://www.data.gouv.fr/api/1/datasets/r/0a554ecc-a9b7-490c-a4ad-bbd8a0dc0ded · 4.47 Mo en 1.6 s

### Fichier

- contenu : agency.txt 0.00 Mo, attributions.txt 0.20 Mo, calendar.txt 0.05 Mo, calendar_dates.txt 0.26 Mo, object_codes_extension.txt 0.79 Mo, routes.txt 0.00 Mo, shapes.txt 14.31 Mo, stop_times.txt 8.38 Mo, stops.txt 0.07 Mo, transfers.txt 0.00 Mo, trips.txt 1.12 Mo
- colonnes de trips.txt : `route_id, service_id, trip_id, trip_headsign, trip_short_name, direction_id, block_id, shape_id, wheelchair_accessible, bikes_allowed`
- colonnes de routes.txt : `route_id, agency_id, route_short_name, route_long_name, route_desc, route_type, route_url, route_color, route_text_color, route_sort_order`
- colonnes de stops.txt : `stop_id, stop_code, stop_name, stop_desc, stop_lon, stop_lat, zone_id, stop_url, location_type, parent_station, stop_timezone, level_id, wheelchair_boarding, platform_code, stop_access`
- colonnes de stop_times.txt : `trip_id, arrival_time, departure_time, start_pickup_drop_off_window, end_pickup_drop_off_window, stop_id, stop_sequence, pickup_type, drop_off_type, local_zone_id, stop_headsign, timepoint, pickup_booking_rule_id, drop_off_booking_rule_id`
- agency.txt : `{"agency_id": "MCN:5241", "agency_name": "ZOU ! Intermétropole", "agency_url": "https://www.transdev.com", "agency_timezone": "Europe/Paris", "agency_lang": "fr", "agency_phone": "", "agency_email": "", "agency_fare_url": ""}`
- agency.txt : `{"agency_id": "ZTER", "agency_name": "ZOU ! TER", "agency_url": "http://www.navitia.io/", "agency_timezone": "Europe/Paris", "agency_lang": "fr", "agency_phone": "", "agency_email": "", "agency_fare_url": ""}`
- attributions.txt : `{"attribution_id": "", "route_id": "SNC:FR:Line::96809d68-f37d-4e68-ac3c-3c0540f4e2f2:", "trip_id": "", "is_operator": "1", "organization_name": "SNCF Voyageurs SA", "attribution_url": "", "attribution_email": "", "attribution_phone": ""}`
- attributions.txt : `{"attribution_id": "", "route_id": "SNC:FR:Line::5B616F3E-D726-494F-80C2-7EB8355C3177:", "trip_id": "", "is_operator": "1", "organization_name": "SNCF VOYAGEURS", "attribution_url": "", "attribution_email": "", "attribution_phone": ""}`
- attributions.txt : `{"attribution_id": "", "route_id": "SNC:FR:Line::A3ED2329-4705-47A8-88B3-047AB7EDDDF4:", "trip_id": "", "is_operator": "1", "organization_name": "SNCF VOYAGEURS", "attribution_url": "", "attribution_email": "", "attribution_phone": ""}`
- attributions.txt : `{"attribution_id": "", "route_id": "SNC:FR:Line::F28D551A-A369-44D2-A99B-0E546CDBEC87::Coach", "trip_id": "", "is_operator": "1", "organization_name": "SNCF VOYAGEURS", "attribution_url": "", "attribution_email": "", "attribution_phone": ""}`
- attributions.txt : `{"attribution_id": "", "route_id": "SNC:FR:Line::0c436faa-ccd8-4cb5-9b79-1c8a701364c4:", "trip_id": "", "is_operator": "1", "organization_name": "SNCF Voyageurs SA", "attribution_url": "", "attribution_email": "", "attribution_phone": ""}`
- attributions.txt : `{"attribution_id": "", "route_id": "SNC:FR:Line::9631D86D-C79E-4FF2-BE3B-F02F248CE476:", "trip_id": "", "is_operator": "1", "organization_name": "SNCF VOYAGEURS", "attribution_url": "", "attribution_email": "", "attribution_phone": ""}`
- circulations du 2026-12-23 au 2027-06-22
- trajets : 8250 ; lignes d'horaires : 85150 ; trajets avec un arrêt en France : 8250
- lignes concernées : `MCN:SUD_IV15` SUD_IV15 « Nice - Marseille » type 2 ×5255; `SNC:FR:Line::0c436faa-ccd8-4cb…` C3 « Grasse - Cannes - Nice - Vintimille » type 2 ×771; `SNC:FR:Line::96809d68-f37d-4e6…` C13 « Les Arcs - Cannes - Nice - Menton » type 2 ×359; `SNC:FR:Line::0128E1D5-9183-4D5…` C6 « Marseille - Toulon - Hyeres » type 2 ×263; `SNC:FR:Line::1f77c095-1e8b-4ab…` P1 « Nice - Breil Sur Roya - Tende » type 2 ×126; `SNC:FR:Line::9b5a9eaf-2fc0-4a3…` P5 « Stations Alpines » type 3 ×124; `SNC:FR:Line::F28D551A-A369-44D…` K21 « Valence - Annecy » type 2 ×123; `SNC:FR:Line::C83D5707-3453-4FB…` C7 « Marseille - Miramas - Avignon Tgv Via Cavaillon » type 2 ×123; `SNC:FR:Line::C9E48D89-56D6-4E0…` C2 « Marseille - Aix En Provence - Manosque - Sisteron » type 2 ×99; `SNC:FR:Line::E787EB35-6D67-48A…` P4 « Romans - Valence - Gap - Briancon » type 2 ×97; `SNC:FR:Line::13646F20-4947-4CF…` C4 « Marseille - Miramas Via Cote Bleue » type 2 ×97; `SNC:FR:Line::D35E42AA-328F-4D2…` C9 « Toulon - Carnoules - Les Arcs » type 2 ×95

### Numéros des trains

- trajet : `{"route_id": "MCN:SUD_IV15", "service_id": "MCN:U_CMA0gGAzCjMCM9MNsNCFFcKJVY8=_Sat_2027-01-30", "trip_id": "MCN:881991@2027-01-30", "trip_headsign": "Toulon", "trip_short_name": "881991", "direction_id": "0", "block_id": "", "shape_id": "MCN:shp_2_6", "wheelchair_accessible": "1", "bikes_allowed": "…`
- trajet : `{"route_id": "MCN:SUD_IV15", "service_id": "MCN:U_CMA0gGAzCjMCM9MNsNCFFcKJVY8=_Sat_2027-01-30", "trip_id": "MCN:881880@2027-01-30", "trip_headsign": "Marseille-St-Charles", "trip_short_name": "881880", "direction_id": "1", "block_id": "", "shape_id": "MCN:shp_2_4", "wheelchair_accessible": "1", "bik…`
- trajet : `{"route_id": "MCN:SUD_IV15", "service_id": "MCN:U_CMA0gGAzCjMCM9MNsNCFFcKJVY8=_Sat_2027-01-30", "trip_id": "MCN:881971@2027-01-30", "trip_headsign": "Toulon", "trip_short_name": "881971", "direction_id": "0", "block_id": "", "shape_id": "MCN:shp_2_6", "wheelchair_accessible": "1", "bikes_allowed": "…`
- trajet : `{"route_id": "MCN:SUD_IV15", "service_id": "MCN:U_CMA0gGAzCjMCM9MNsNCFFcKJVY8=_Sat_2027-01-30", "trip_id": "MCN:881993@2027-01-30", "trip_headsign": "Toulon", "trip_short_name": "881993", "direction_id": "0", "block_id": "", "shape_id": "MCN:shp_2_6", "wheelchair_accessible": "1", "bikes_allowed": "…`
- trajet : `{"route_id": "MCN:SUD_IV15", "service_id": "MCN:U_CMA0gGAzCjMCM9MNsNCFFcKJVY8=_Sat_2027-01-30", "trip_id": "MCN:17468@2027-01-30", "trip_headsign": "Marseille-St-Charles", "trip_short_name": "17468", "direction_id": "1", "block_id": "", "shape_id": "MCN:shp_2_5", "wheelchair_accessible": "1", "bikes…`
- trajet : `{"route_id": "MCN:SUD_IV15", "service_id": "MCN:U_CMA0gGAzCjMCM9MNsNCFFcKJVY8=_Sat_2027-01-30", "trip_id": "MCN:881983@2027-01-30", "trip_headsign": "Toulon", "trip_short_name": "881983", "direction_id": "0", "block_id": "", "shape_id": "MCN:shp_2_6", "wheelchair_accessible": "1", "bikes_allowed": "…`
- `trip_short_name` : 8250 trajets sur 8250 ; ex. 881991, 881880, 881971, 881993, 17468 ; sur les jours de la nuit : 6044 numéros-jours, 0 portés par plusieurs trajets le même jour, **4889 déjà pris** (SNCF, Eurostar, Renfe)
- `trip_id (groupe 1)` : 5257 trajets sur 8250 ; ex. 881991, 881880, 881971, 881993, 17468 ; sur les jours de la nuit : 291 numéros-jours, 0 portés par plusieurs trajets le même jour, **0 déjà pris** (SNCF, Eurostar, Renfe)
- `trip_id (groupe 2)` : 5257 trajets sur 8250 ; ex. 2027, 2027, 2027, 2027, 2027 ; sur les jours de la nuit : 9 numéros-jours, 9 portés par plusieurs trajets le même jour, **0 déjà pris** (SNCF, Eurostar, Renfe)
- `trip_id (chiffres)` : 2993 trajets sur 8250 ; ex. 888530, 17704, 888590, 876562, 888584 ; sur les jours de la nuit : 5753 numéros-jours, 0 portés par plusieurs trajets le même jour, **4889 déjà pris** (SNCF, Eurostar, Renfe)
- `route_id (groupe 1)` : 2709 trajets sur 8250 ; ex. 551, 333995, 551, 997, 551 ; sur les jours de la nuit : 193 numéros-jours, 189 portés par plusieurs trajets le même jour, **2 déjà pris** (SNCF, Eurostar, Renfe)
- `route_id (groupe 2)` : 2709 trajets sur 8250 ; ex. 369, 7460, 369, 213, 369 ; sur les jours de la nuit : 193 numéros-jours, 189 portés par plusieurs trajets le même jour, **5 déjà pris** (SNCF, Eurostar, Renfe)
- `route_id (groupe 3)` : 1123 trajets sur 8250 ; ex. 546, 546, 546, 546, 4189 ; sur les jours de la nuit : 112 numéros-jours, 108 portés par plusieurs trajets le même jour, **1 déjà pris** (SNCF, Eurostar, Renfe)
- `route_id (chiffres)` : 286 trajets sur 8250 ; ex. 4664, 638, 4664, 638, 638 ; sur les jours de la nuit : 27 numéros-jours, 27 portés par plusieurs trajets le même jour, **0 déjà pris** (SNCF, Eurostar, Renfe)
- `trip_headsign (chiffres)` : 16 trajets sur 8250 ; ex. 1850, 1850, 1850, 1650, 1850 ; sur les jours de la nuit : 27 numéros-jours, 24 portés par plusieurs trajets le même jour, **0 déjà pris** (SNCF, Eurostar, Renfe)
- règle retenue « auto » : trip_short_name × 8250

### Simulation de la nuit (programme/etrangers.py)

- lecture et simulation : 1 s (téléchargement : 2 s)
- gares françaises desservies : 221 ; arrêts hors du fichier SNCF : 35 (Abriès-Ristolas Cayre de l'Ours, Aiglun, Ancelle - Pré Joubert Télésiège, Ceillac - Place de la Mairie, Clot Péouilloux 1600, Gare Routière, Guillestre - Gare Routière, L'Hôpital Parking, L'Église, La Joue du Loup - Station, La Mueratière, La Ville, Le Diamant, Les Claux le Fournet, Les Mées, Les Or…) ; trajets sans arrêt en France écartés : 0 ; simples passages retirés : 0 ; heures mises à l'heure locale : 0
- trains qui s'arrêtent en France, par jour : 12-25 595, 12-26 637, 12-27 594, 12-28 745, 12-29 745, 12-30 748, 12-31 744, 01-01 600, 01-02 636, 01-09 661, 01-12 725
- trains ajoutés : 12-25 121, 12-26 156, 12-27 123, 12-28 118, 12-29 118, 12-30 121, 12-31 118, 01-01 124, 01-02 156 ; tronçons retirés : 0
- **numéros déjà pris le même jour (train écarté) : 4889** ; exemples : 12-25 n° 886577 : ici Valence Ville → Marseille Saint-Charles, déjà TER Valence Ville → Marseille Saint-Charles; 12-25 n° 881316 : ici Breil-sur-Roya → Nice-Ville, déjà TER Breil-sur-Roya → Nice-Ville; 12-25 n° 17576 : ici Valence Ville → Annecy, déjà TER Valence Ville → Annecy; 12-26 n° 17414 : ici Marseille Saint-Charles → Briançon, déjà TER Marseille Saint-Charles → Briançon; 12-26 n° 17431 : ici Veynes Dévoluy → Marseille Saint-Charles, déjà TER Veynes Dévoluy → Marseille Saint-Charles; 12-26 n° 885668 : ici Gap → Grenoble, déjà TER Gap → Grenoble; 12-27 n° 86083 : ici Grasse → Nice-Ville, déjà TER Grasse → Nice-Ville; 12-27 n° 885678 : ici Gap → Grenoble, déjà TER Gap → Grenoble; 12-27 n° 17443 : ici Briançon → Marseille Saint-Charles, déjà TER Briançon → Marseille Saint-Charles; 12-28 n° 880170 : ici Marseille Saint-Charles → Aix-en-Provence, déjà TER Marseille Saint-Charles → Aix-en-Provence
- gares du fichier SNCF desservies le 2026-12-28 (passages ; arrêts intermédiaires à 0 min) : Mont-Dauphin - Guillestre 37, Nice-Ville 32, Nice Saint-Augustin 32, Antibes 32, Cannes 32, Saint-Raphaël Valescure 32, Les Arcs - Draguignan 32, Toulon 32, Marseille Saint-Charles 32, Carnoules 13, Gap 11, La Brillanne - Oraison 10 (10/10 à 0 min), Manosque - Gréoux-les-Bains 10 (10/10 à 0 min), Aix-en-Provence TGV 10, Veynes Dévoluy 8, Embrun 8, OULX CESANA CLAVIERE SESTRIERE 6, Briançon 6 (6/6 à 0 min), L'Argentière les Écrins 6
- heures qui reculent le long d'un parcours (jours témoins) : 0
- arrêts rattachés à une gare du fichier SNCF (19) : Briançon - Gare SNCF → Briançon (87763607) à 59 m par position; Embrun - Gare SNCF → Embrun (87763466) à 28 m par position; Gare Routière → Saint-Raphaël Valescure (87757526) à 59 m par position; Gare SNCF Cannes → Cannes (87757625) à 27 m par position; Gare SNCF Mont-Dauphin Guillestre → Mont-Dauphin - Guillestre (87763508) à 26 m par position; Gare SNCF → Carnoules (87755371) à 64 m par position; Gare SNCF → La Brillanne - Oraison (87751271) à 16 m par position; Gare d'Aix TGV → Aix-en-Provence TGV (87319012) à 105 m par position; Gare d'Antibes → Antibes (87757674) à 128 m par position; Gare de Gap → Gap (87763003) à 49 m par position; Gare de Les Arcs - Draguignan → Les Arcs - Draguignan (87755447) à 63 m par position; Gare de Manosque → Manosque - Gréoux-les-Bains (87751321) à 25 m par position; Gare de Nice-Ville → Nice-Ville (87756056) à 0 m par position; Giratoire de la Gare → L'Argentière les Écrins (87763557) à 111 m par position; Italie - Oulx Gare TGV → OULX CESANA CLAVIERE SESTRIERE (83002048) à 37 m par position; Marseille-Saint-Charles → Marseille Saint-Charles (87751008) à 0 m par position; Nice-Saint-Augustin → Nice Saint-Augustin (87756254) à 0 m par position; Toulon → Toulon (87755009) à 9 m par position; Veynes - Gare SNCF → Veynes Dévoluy (87763300) à 29 m par position
- **arrêts proches d'une gare française mais non rattachés (3)** : Guillestre - Gare Routière (`ZOP:10296-0506500C`, à 3442 m de Mont-Dauphin - Guillestre); Saint-Chaffrey - Mairie (`ZOE:10593-0513300C`, à 4511 m de Briançon); RN 85 (`ZOP:00626-0410800C`, à 3128 m de Château-Arnoux-Saint-Auban)
- **doublons probables avec les horaires publiés (jours témoins) : 0**

### Passages dans les gares témoins (après simulation)

- Nice-Ville (87756056) le 2026-12-28 : 213 passages :   -   05:32 881303 Nice-Ville → Breil-sur-Roya **(numéro déjà pris : écarté)** ·   -   05:35 17466 Nice-Ville → Marseille Saint-Charles ·   -   05:52 86003 Nice-Ville → VENTIMIGLIA **(numéro déjà pris : écarté)** ·   -   06:02 881102 Nice-Ville → Cannes **(numéro déjà pris : écarté)** ·   -   06:12 86002 Nice-Ville → Grasse **(numéro déjà pris : écarté)** · 06:19 06:22 881103 Cannes → Menton **(numéro déjà pris : écarté)** ·   -   06:25 17468 Nice-Ville → Marseille Saint-Charles ·   -   06:30 881202 Nice-Ville → Les Arcs - Draguignan **(numéro déjà pris : écarté)** ·   -   06:32 881305 Nice-Ville → Breil-sur-Roya **(numéro déjà pris : écarté)** · 06:39 06:42 86004 Menton → Grasse **(numéro déjà pris : écarté)** · 06:50 06:53 86005 Cannes La Bocca → VENTIMIGLIA **(numéro déjà pris : écarté)** ·   -   06:57 881353 Nice-Ville → Drap - Cantaron **(numéro déjà pris : écarté)** · 06:59 07:02 881106 Menton → Cannes **(numéro déjà pris : écarté)** · 07:03   -   881304 Breil-sur-Roya → Nice-Ville **(numéro déjà pris : écarté)** · 07:01 07:04 881107 Cannes → Menton **(numéro déjà pris : écarté)** · 07:09 07:12 86006 VENTIMIGLIA → Grasse **(numéro déjà pris : écarté)** · 07:19 07:22 86007 Cannes → VENTIMIGLIA **(numéro déjà pris : écarté)** ·   -   07:25 17470 Nice-Ville → Marseille Saint-Charles · 07:27 07:30 881206 Menton → Les Arcs - Draguignan **(numéro déjà pris : écarté)** ·   -   07:32 881307 Nice-Ville → Breil-sur-Roya **(numéro déjà pris : écarté)** · 07:31 07:34 881201 Les Arcs - Draguignan → Menton **(numéro déjà pris : écarté)** · 07:38   -   881352 Drap - Cantaron → Nice-Ville **(numéro déjà pris : écarté)** · 07:39 07:42 86008 VENTIMIGLIA → Grasse **(numéro déjà pris : écarté)** · 07:49 07:52 86009 Grasse → VENTIMIGLIA **(numéro déjà pris : écarté)** ·   -   07:57 881355 Nice-Ville → Drap - Cantaron **(numéro déjà pris : écarté)** · 07:59 08:02 881110 Menton → Cannes **(numéro déjà pris : écarté)** · 08:03   -   881308 Breil-sur-Roya → Nice-Ville **(numéro déjà pris : écarté)** · 08:01 08:04 881115 Cannes → Menton **(numéro déjà pris : écarté)** · 08:09 08:12 86012 VENTIMIGLIA → Grasse **(numéro déjà pris : écarté)** · 08:19 08:22 86013 Grasse → VENTIMIGLIA **(numéro déjà pris : écarté)** ·   -   08:25 17472 Nice-Ville → Marseille Saint-Charles · 08:27 08:30 881210 Menton → Les Arcs - Draguignan **(numéro déjà pris : écarté)** ·   -   08:32 881309 Nice-Ville → Breil-sur-Roya **(numéro déjà pris : écarté)** · 08:31 08:34 881203 Les Arcs - Draguignan → Menton **(numéro déjà pris : écarté)** · 08:37   -   17467 Marseille Saint-Charles → Nice-Ville · 08:38   -   881354 Drap - Cantaron → Nice-Ville **(numéro déjà pris : écarté)** · 08:40 08:43 86014 VENTIMIGLIA → Grasse **(numéro déjà pris : écarté)** · 08:49 08:52 86015 Grasse → VENTIMIGLIA **(numéro déjà pris : écarté)** ·   -   08:57 881357 Nice-Ville → Drap - Cantaron **(numéro déjà pris : écarté)** · 08:57 09:00 881114 Menton → Cannes **(numéro déjà pris : écarté)**
- Nice-Ville (87756056) le 2026-12-29 : 213 passages :   -   05:32 881303 Nice-Ville → Breil-sur-Roya **(numéro déjà pris : écarté)** ·   -   05:35 17466 Nice-Ville → Marseille Saint-Charles ·   -   05:52 86003 Nice-Ville → VENTIMIGLIA **(numéro déjà pris : écarté)** ·   -   06:02 881102 Nice-Ville → Cannes **(numéro déjà pris : écarté)** ·   -   06:12 86002 Nice-Ville → Grasse **(numéro déjà pris : écarté)** · 06:19 06:22 881103 Cannes → Menton **(numéro déjà pris : écarté)** ·   -   06:25 17468 Nice-Ville → Marseille Saint-Charles ·   -   06:30 881202 Nice-Ville → Les Arcs - Draguignan **(numéro déjà pris : écarté)** ·   -   06:32 881305 Nice-Ville → Breil-sur-Roya **(numéro déjà pris : écarté)** · 06:39 06:42 86004 Menton → Grasse **(numéro déjà pris : écarté)** · 06:50 06:53 86005 Cannes La Bocca → VENTIMIGLIA **(numéro déjà pris : écarté)** ·   -   06:57 881353 Nice-Ville → Drap - Cantaron **(numéro déjà pris : écarté)** · 06:59 07:02 881106 Menton → Cannes **(numéro déjà pris : écarté)** · 07:03   -   881304 Breil-sur-Roya → Nice-Ville **(numéro déjà pris : écarté)** · 07:01 07:04 881107 Cannes → Menton **(numéro déjà pris : écarté)** · 07:09 07:12 86006 VENTIMIGLIA → Grasse **(numéro déjà pris : écarté)** · 07:19 07:22 86007 Cannes → VENTIMIGLIA **(numéro déjà pris : écarté)** ·   -   07:25 17470 Nice-Ville → Marseille Saint-Charles · 07:27 07:30 881206 Menton → Les Arcs - Draguignan **(numéro déjà pris : écarté)** ·   -   07:32 881307 Nice-Ville → Breil-sur-Roya **(numéro déjà pris : écarté)** · 07:31 07:34 881201 Les Arcs - Draguignan → Menton **(numéro déjà pris : écarté)** · 07:38   -   881352 Drap - Cantaron → Nice-Ville **(numéro déjà pris : écarté)** · 07:39 07:42 86008 VENTIMIGLIA → Grasse **(numéro déjà pris : écarté)** · 07:49 07:52 86009 Grasse → VENTIMIGLIA **(numéro déjà pris : écarté)** ·   -   07:57 881355 Nice-Ville → Drap - Cantaron **(numéro déjà pris : écarté)** · 07:59 08:02 881110 Menton → Cannes **(numéro déjà pris : écarté)** · 08:03   -   881308 Breil-sur-Roya → Nice-Ville **(numéro déjà pris : écarté)** · 08:01 08:04 881115 Cannes → Menton **(numéro déjà pris : écarté)** · 08:09 08:12 86012 VENTIMIGLIA → Grasse **(numéro déjà pris : écarté)** · 08:19 08:22 86013 Grasse → VENTIMIGLIA **(numéro déjà pris : écarté)** ·   -   08:25 17472 Nice-Ville → Marseille Saint-Charles · 08:27 08:30 881210 Menton → Les Arcs - Draguignan **(numéro déjà pris : écarté)** ·   -   08:32 881309 Nice-Ville → Breil-sur-Roya **(numéro déjà pris : écarté)** · 08:31 08:34 881203 Les Arcs - Draguignan → Menton **(numéro déjà pris : écarté)** · 08:37   -   17467 Marseille Saint-Charles → Nice-Ville · 08:38   -   881354 Drap - Cantaron → Nice-Ville **(numéro déjà pris : écarté)** · 08:40 08:43 86014 VENTIMIGLIA → Grasse **(numéro déjà pris : écarté)** · 08:49 08:52 86015 Grasse → VENTIMIGLIA **(numéro déjà pris : écarté)** ·   -   08:57 881357 Nice-Ville → Drap - Cantaron **(numéro déjà pris : écarté)** · 08:57 09:00 881114 Menton → Cannes **(numéro déjà pris : écarté)**
- Breil-sur-Roya (87756833) le 2026-12-28 : 25 passages :   -   05:47 881304 Breil-sur-Roya → Nice-Ville **(numéro déjà pris : écarté)** · 06:42   -   881303 Nice-Ville → Breil-sur-Roya **(numéro déjà pris : écarté)** ·   -   06:45 881308 Breil-sur-Roya → Nice-Ville **(numéro déjà pris : écarté)** · 07:42   -   881305 Nice-Ville → Breil-sur-Roya **(numéro déjà pris : écarté)** ·   -   07:47 881310 Breil-sur-Roya → Nice-Ville **(numéro déjà pris : écarté)** · 08:48   -   881307 Nice-Ville → Breil-sur-Roya **(numéro déjà pris : écarté)** ·   -   08:49 881312 Breil-sur-Roya → Nice-Ville **(numéro déjà pris : écarté)** · 09:44   -   881309 Nice-Ville → Breil-sur-Roya **(numéro déjà pris : écarté)** ·   -   09:47 881314 Breil-sur-Roya → Nice-Ville **(numéro déjà pris : écarté)** · 10:42 10:44 22991 Nice-Ville → Tende **(numéro déjà pris : écarté)** ·   -   11:46 881318 Breil-sur-Roya → Nice-Ville **(numéro déjà pris : écarté)** · 12:40   -   881315 Nice-Ville → Breil-sur-Roya **(numéro déjà pris : écarté)** · 13:47 13:50 22985 Tende → Nice-Ville **(numéro déjà pris : écarté)** · 14:44 14:47 22995 Nice-Ville → Tende **(numéro déjà pris : écarté)** · 15:43   -   881321 Nice-Ville → Breil-sur-Roya **(numéro déjà pris : écarté)** ·   -   15:48 881326 Breil-sur-Roya → Nice-Ville **(numéro déjà pris : écarté)** ·   -   16:45 881328 Breil-sur-Roya → Nice-Ville **(numéro déjà pris : écarté)** · 17:27   -   22988 Tende → Breil-sur-Roya **(numéro déjà pris : écarté)** · 17:42   -   881325 Nice-Ville → Breil-sur-Roya **(numéro déjà pris : écarté)** ·   -   17:47 881330 Breil-sur-Roya → Nice-Ville **(numéro déjà pris : écarté)** · 18:43   -   881327 Nice-Ville → Breil-sur-Roya **(numéro déjà pris : écarté)** · 19:46   -   881329 Nice-Ville → Breil-sur-Roya **(numéro déjà pris : écarté)** ·   -   19:48 881334 Breil-sur-Roya → Nice-Ville **(numéro déjà pris : écarté)** · 20:43   -   881331 Nice-Ville → Breil-sur-Roya **(numéro déjà pris : écarté)** ·   -   20:55 881336 Breil-sur-Roya → Nice-Ville **(numéro déjà pris : écarté)**
- Breil-sur-Roya (87756833) le 2026-12-29 : 25 passages :   -   05:47 881304 Breil-sur-Roya → Nice-Ville **(numéro déjà pris : écarté)** · 06:42   -   881303 Nice-Ville → Breil-sur-Roya **(numéro déjà pris : écarté)** ·   -   06:45 881308 Breil-sur-Roya → Nice-Ville **(numéro déjà pris : écarté)** · 07:42   -   881305 Nice-Ville → Breil-sur-Roya **(numéro déjà pris : écarté)** ·   -   07:47 881310 Breil-sur-Roya → Nice-Ville **(numéro déjà pris : écarté)** · 08:48   -   881307 Nice-Ville → Breil-sur-Roya **(numéro déjà pris : écarté)** ·   -   08:49 881312 Breil-sur-Roya → Nice-Ville **(numéro déjà pris : écarté)** · 09:44   -   881309 Nice-Ville → Breil-sur-Roya **(numéro déjà pris : écarté)** ·   -   09:47 881314 Breil-sur-Roya → Nice-Ville **(numéro déjà pris : écarté)** · 10:42 10:44 22991 Nice-Ville → Tende **(numéro déjà pris : écarté)** ·   -   11:46 881318 Breil-sur-Roya → Nice-Ville **(numéro déjà pris : écarté)** · 12:40   -   881315 Nice-Ville → Breil-sur-Roya **(numéro déjà pris : écarté)** · 13:47 13:50 22985 Tende → Nice-Ville **(numéro déjà pris : écarté)** · 14:44 14:47 22995 Nice-Ville → Tende **(numéro déjà pris : écarté)** · 15:43   -   881321 Nice-Ville → Breil-sur-Roya **(numéro déjà pris : écarté)** ·   -   15:48 881326 Breil-sur-Roya → Nice-Ville **(numéro déjà pris : écarté)** ·   -   16:45 881328 Breil-sur-Roya → Nice-Ville **(numéro déjà pris : écarté)** · 17:27   -   22988 Tende → Breil-sur-Roya **(numéro déjà pris : écarté)** · 17:42   -   881325 Nice-Ville → Breil-sur-Roya **(numéro déjà pris : écarté)** ·   -   17:47 881330 Breil-sur-Roya → Nice-Ville **(numéro déjà pris : écarté)** · 18:43   -   881327 Nice-Ville → Breil-sur-Roya **(numéro déjà pris : écarté)** · 19:46   -   881329 Nice-Ville → Breil-sur-Roya **(numéro déjà pris : écarté)** ·   -   19:48 881334 Breil-sur-Roya → Nice-Ville **(numéro déjà pris : écarté)** · 20:43   -   881331 Nice-Ville → Breil-sur-Roya **(numéro déjà pris : écarté)** ·   -   20:55 881336 Breil-sur-Roya → Nice-Ville **(numéro déjà pris : écarté)**

### Temps réel publié par l'opérateur

- https://www.data.gouv.fr/api/1/datasets/r/bb9bdc1b-8919-4032-928a-5ad8e6e9085a : 7921 octets en 0.9 s ; 23 entités (alerte 23) ; trajets reconnus dans le fichier d'horaires : 0/0 ; dont trajets qui s'arrêtent en France : 0 ; retards non nuls : 0
- https://www.data.gouv.fr/api/1/datasets/r/a19e1138-12a2-4760-b458-34953849d15a : 601391 octets en 1.2 s ; 629 entités (trajet 629) ; trajets reconnus dans le fichier d'horaires : 303/629 ; dont trajets qui s'arrêtent en France : 303 ; retards non nuls : 8450
  - `{"arrets": 25, "id": "67c5da6f-75b9-40eb-9993-4d01655ab15e", "sorte": "trajet", "trip_id": "SNC:FR:ServiceJourney::SN86066FERRE_12773126", "start_date": "20261225", "retards": [300, 600, 600, 600, 600, 600]}`
  - `{"arrets": 29, "id": "bef6b352-bd5a-43ff-ab64-fd0bc3818339", "sorte": "trajet", "trip_id": "SNC:FR:ServiceJourney::SN881254FERRE_13603633", "start_date": "20261225", "retards": [600, 600, 300, 300, 600, 600]}`
  - `{"arrets": 25, "id": "b71634bf-23f4-4ce2-9cf5-8fba0812964c", "sorte": "trajet", "trip_id": "SNC:FR:ServiceJourney::SN86075FERRE_12773022", "start_date": "20261225", "retards": [600, 600, 600, 600, 900, 900]}`
  - `{"arrets": 20, "id": "58b0627f-4078-47ff-b86e-d15d7afda38b", "sorte": "trajet", "trip_id": "SNC:FR:ServiceJourney::SN881177FERRE_13212372", "start_date": "20261225", "retards": [900, 900, 900, 900, 900, 900]}`
_(durée : 6 s)_

## Rodalies de Catalunya (Renfe Cercanías) : Latour-de-Carol, Cerbère

- catalogue de l'opérateur : **Horarios cercanías** · licence **Creative Commons Attribution 4.0** (CC-BY-4.0, https://creativecommons.org/licenses/by/4.0/) · mis à jour 2026-12-23
  - « Horarios cercanías » · GTFS · https://ssl.renfe.com/ftransit/Fichero_CER_FOMENTO/fomento_transit.zip · 2026-12-23T03:08
- Mobility Database `mdb-2653` · Renfe commuter trains (Cercanias) · Commuter train schedules for Cercanías and Rodalie… · état active · source https://ssl.renfe.com/ftransit/Fichero_CER_FOMENTO/fomento_transit.zip · licence https://data.renfe.com/dataset/horarios-cercanias/resource/6f1523c6-a9e3-48e3-9ace-bb107a7…
- **fichier lu** : https://ssl.renfe.com/ftransit/Fichero_CER_FOMENTO/fomento_transit.zip · 15.60 Mo en 13.2 s

### Fichier

- contenu : agency.txt 0.00 Mo, calendar.txt 0.07 Mo, routes.txt 0.04 Mo, shapes.txt 4.22 Mo, stop_times.txt 272.21 Mo, stops.txt 0.17 Mo, transfers.txt 0.00 Mo, trips.txt 19.67 Mo
- colonnes de trips.txt : `route_id, service_id, trip_id, trip_headsign, wheelchair_accessible, block_id, shape_id                                                                     `
- colonnes de routes.txt : `route_id, route_short_name, route_long_name, route_type, route_color, route_text_color                                                                     `
- colonnes de stops.txt : `stop_id, stop_name, stop_lat, stop_lon, wheelchair_boarding                                                                                               `
- colonnes de stop_times.txt : `trip_id, arrival_time, departure_time, stop_id, stop_sequence                                                                                             `
- agency.txt : `{"agency_id": "1071VC", "agency_name": "Renfe Cercanias", "agency_url": "https://www.renfe.com/es/es/cercanias", "agency_timezone": "Europe/Madrid", "agency_lang": "es", "agency_phone": "(34) 912.320.320"}`
- circulations du 2026-12-23 au 2027-01-21
- trajets : 130290 ; lignes d'horaires : 1802691 ; trajets avec un arrêt en France : 396 ; trajets retenus pour l'étude : 396
- lignes concernées : `51T0094R11` R11 « Barcelona-Sants                         -Figueres » type 2 ×153; `51T0033R3` R3 « Figaró                                  -La Tor de… » type 2 ×92; `51T0034R3` R3 « La Tor de Querol-Enveig                 -Figaró » type 2 ×61; `51T0210R3` R3 « Planoles                                -La Tor de… » type 3 ×30; `51T0213R3` R3 « La Tor de Querol-Enveig                 -Vic » type 3 ×30; `51T0214R3` R3 « La Tor de Querol-Enveig                 -Ripoll » type 3 ×30

### Numéros des trains

- trajet : `{"route_id": "51T0033R3", "service_id": "5156X", "trip_id": "5156X35541R3", "trip_headsign": "", "wheelchair_accessible": "1", "block_id": "5156X35541", "shape_id": "51_R3"}`
- trajet : `{"route_id": "51T0033R3", "service_id": "5156X", "trip_id": "5156X35547R3", "trip_headsign": "", "wheelchair_accessible": "1", "block_id": "5156X35547", "shape_id": "51_R3"}`
- trajet : `{"route_id": "51T0033R3", "service_id": "5156X", "trip_id": "5156X35551R3", "trip_headsign": "", "wheelchair_accessible": "1", "block_id": "5156X35551", "shape_id": "51_R3"}`
- trajet : `{"route_id": "51T0033R3", "service_id": "5157J", "trip_id": "5157J35541R3", "trip_headsign": "", "wheelchair_accessible": "1", "block_id": "5157J35541", "shape_id": "51_R3"}`
- trajet : `{"route_id": "51T0033R3", "service_id": "5157J", "trip_id": "5157J35547R3", "trip_headsign": "", "wheelchair_accessible": "1", "block_id": "5157J35547", "shape_id": "51_R3"}`
- trajet : `{"route_id": "51T0033R3", "service_id": "5157J", "trip_id": "5157J35551R3", "trip_headsign": "", "wheelchair_accessible": "1", "block_id": "5157J35551", "shape_id": "51_R3"}`
- `route_id (chiffres)` : 396 trajets sur 396 ; ex. 33, 33, 33, 33, 33 ; sur les jours de la nuit : 54 numéros-jours, 27 portés par plusieurs trajets le même jour, **0 déjà pris** (SNCF, Eurostar, Renfe)
- `trip_id (groupe 1)` : 396 trajets sur 396 ; ex. 5156, 5156, 5156, 5157, 5157 ; sur les jours de la nuit : 9 numéros-jours, 9 portés par plusieurs trajets le même jour, **1 déjà pris** (SNCF, Eurostar, Renfe)
- `trip_id (groupe 2)` : 396 trajets sur 396 ; ex. 35541, 35547, 35551, 35541, 35547 ; sur les jours de la nuit : 120 numéros-jours, 0 portés par plusieurs trajets le même jour, **0 déjà pris** (SNCF, Eurostar, Renfe)
- `block_id (groupe 1)` : 396 trajets sur 396 ; ex. 5156, 5156, 5156, 5157, 5157 ; sur les jours de la nuit : 9 numéros-jours, 9 portés par plusieurs trajets le même jour, **1 déjà pris** (SNCF, Eurostar, Renfe)
- `block_id (groupe 2)` : 396 trajets sur 396 ; ex. 35541, 35547, 35551, 35541, 35547 ; sur les jours de la nuit : 120 numéros-jours, 0 portés par plusieurs trajets le même jour, **0 déjà pris** (SNCF, Eurostar, Renfe)
- règle retenue « auto » : aucun × 396
- **règle de repli pour la simulation : « trip_id (groupe 2) »** (meilleure hypothèse : moins de numéros portés par plusieurs trajets, puis moins de numéros déjà pris) ; autres : block_id (groupe 2), trip_id (groupe 1), block_id (groupe 1)

### Simulation de la nuit (programme/etrangers.py)

- lecture et simulation : 4 s (téléchargement : 13 s)
- gares françaises desservies : 2 ; arrêts hors du fichier SNCF : 43 (Balenyà-Els Hostalets, Balenyà-Tona-Seva, Barcelona El Clot, Barcelona Sant Andreu, Barcelona-Passeig de Gràcia, Bordils-Juià, Borgonyà, Caldes de Malavella, Camallera, Campdevànol, Celrà, Centelles, Colera, Figaró, Flaçà, Fornells de la Selva, Granollers Centre, Gualba, Hostalric, La Farga de Bebié…) ; trajets sans arrêt en France écartés : 0 ; simples passages retirés : 0 ; heures mises à l'heure locale : 0
- trains qui s'arrêtent en France, par jour : 12-25 12, 12-26 15, 12-27 12, 12-28 14, 12-29 14, 12-30 14, 12-31 14, 01-01 12, 01-02 13, 01-09 13, 01-12 14
- trains ajoutés : 12-25 12, 12-26 15, 12-27 12, 12-28 14, 12-29 14, 12-30 14, 12-31 14, 01-01 12, 01-02 13 ; tronçons retirés : 0
- **numéros déjà pris le même jour (train écarté) : 0**
- gares du fichier SNCF desservies le 2026-12-28 (passages ; arrêts intermédiaires à 0 min) : Portbou 12, Latour-de-Carol - Enveitg 8, Barcelone-Sants 6, GIRONA 6, FIGUERES-VILAFANT 6, Cerbère 6
- heures qui reculent le long d'un parcours (jours témoins) : 0
- arrêts rattachés à une gare du fichier SNCF (4) : Cerbère → Cerbère (87785006) à 24 m par position; Figueres → FIGUERES-VILAFANT (71043075) à 2122 m par nom **à vérifier**; La Tor de Querol-Enveig → Latour-de-Carol - Enveitg (87611483) à 6 m par position; Portbou → Portbou (71793150) à 12 m par position
- **arrêts proches d'une gare française mais non rattachés (4)** : Ventas de Irún (`11518`, à 3797 m de Hendaye); Irun (`11600`, à 2186 m de Hendaye); Puigcerdà (`77309`, à 1994 m de Bourg-Madame); Colera (`79314`, à 3950 m de Cerbère)
- **doublons probables avec les horaires publiés (jours témoins) : 0**

### Passages dans les gares témoins (après simulation)

- Latour-de-Carol - Enveitg (87611483) le 2026-12-28 : 8 passages : 12:15 12:15 86350 Latour-de-Carol - Enveitg → Ripoll · 13:00 13:00 35541 La Garriga → Latour-de-Carol - Enveitg · 14:14 14:14 35534 Latour-de-Carol - Enveitg → La Garriga · 16:00 16:00 35547 La Garriga → Latour-de-Carol - Enveitg · 17:13 17:13 35536 Latour-de-Carol - Enveitg → La Garriga · 18:40 18:40 86352 Latour-de-Carol - Enveitg → Vic · 19:00 19:00 35551 La Garriga → Latour-de-Carol - Enveitg · 23:50 23:50 86357 Planoles → Latour-de-Carol - Enveitg
- Latour-de-Carol - Enveitg (87611483) le 2026-12-29 : 8 passages : 12:15 12:15 86350 Latour-de-Carol - Enveitg → Ripoll · 13:00 13:00 35541 La Garriga → Latour-de-Carol - Enveitg · 14:14 14:14 35534 Latour-de-Carol - Enveitg → La Garriga · 16:00 16:00 35547 La Garriga → Latour-de-Carol - Enveitg · 17:13 17:13 35536 Latour-de-Carol - Enveitg → La Garriga · 18:40 18:40 86352 Latour-de-Carol - Enveitg → Vic · 19:00 19:00 35551 La Garriga → Latour-de-Carol - Enveitg · 23:50 23:50 86357 Planoles → Latour-de-Carol - Enveitg
- Cerbère (87785006) le 2026-12-28 : 6 passages : 08:56 09:04 15900 Barcelone-Sants → Portbou · 10:04 10:12 15904 Barcelone-Sants → Portbou · 11:56 12:04 15908 Barcelone-Sants → Portbou · 13:56 14:04 15912 Barcelone-Sants → Portbou · 15:56 16:04 15916 Barcelone-Sants → Portbou · 17:56 18:04 15918 Barcelone-Sants → Portbou
- Cerbère (87785006) le 2026-12-29 : 6 passages : 08:56 09:04 15900 Barcelone-Sants → Portbou · 10:04 10:12 15904 Barcelone-Sants → Portbou · 11:56 12:04 15908 Barcelone-Sants → Portbou · 13:56 14:04 15912 Barcelone-Sants → Portbou · 15:56 16:04 15916 Barcelone-Sants → Portbou · 17:56 18:04 15918 Barcelone-Sants → Portbou

### Temps réel publié par l'opérateur

- https://gtfsrt.renfe.com/trip_updates.pb : 23181 octets en 0.4 s ; 357 entités (trajet 357) ; trajets reconnus dans le fichier d'horaires : 356/357 ; dont trajets qui s'arrêtent en France : 0 ; retards non nuls : 0
  - `{"arrets": 1, "id": "TUUPDATE_3059S23835C5", "sorte": "trajet", "trip_id": "3059S23835C5", "vehicule": "", "retards": []}`
  - `{"arrets": 1, "id": "TUUPDATE_3059S80903C3", "sorte": "trajet", "trip_id": "3059S80903C3", "vehicule": "", "retards": []}`
  - `{"arrets": 1, "id": "TUUPDATE_3059S23573C1", "sorte": "trajet", "trip_id": "3059S23573C1", "vehicule": "", "retards": []}`
  - `{"arrets": 1, "id": "TUUPDATE_3059S23659C4", "sorte": "trajet", "trip_id": "3059S23659C4", "vehicule": "", "retards": []}`
- https://gtfsrt.renfe.com/vehicle_positions.pb : 29763 octets en 0.3 s ; 351 entités (position 351) ; trajets reconnus dans le fichier d'horaires : 351/351 ; dont trajets qui s'arrêtent en France : 0 ; retards non nuls : 0
  - `{"arrets": 0, "id": "VP_C5-23835", "sorte": "position", "trip_id": "3059S23835C5", "vehicule": "23835 C5-23835", "retards": []}`
  - `{"arrets": 0, "id": "VP_C1-23573", "sorte": "position", "trip_id": "3059S23573C1", "vehicule": "23573 C1-23573-PLATF.(3)", "retards": []}`
  - `{"arrets": 0, "id": "VP_C3-17907", "sorte": "position", "trip_id": "3059S80903C3", "vehicule": "17907 C3-17907", "retards": []}`
  - `{"arrets": 0, "id": "VP_C4-23659", "sorte": "position", "trip_id": "3059S23659C4", "vehicule": "23659 C4-23659", "retards": []}`
_(durée : 22 s)_

## Trains régionaux du Piémont (Trenitalia : Coni–Breil, Turin–Modane)

- Mobility Database `mdb-1170` · Trenitalia Piemonte ·  · état inactive · source https://openmobilitydata-data.s3.us-west-1.amazonaws.com/public/feeds/trenitalia-dtr-piemo… · licence 
- essai https://api.smartdatanet.it/api/ServizioProgrammatoDelTrasportoPubblicoRegionePiemonteTreniRegionali… : URLError : <urlopen error timed out>
- essai http://www.dati.piemonte.it/allegati/tpl/GTFS_RAIL_IT_PIE.zip : HTTPError : HTTP Error 404: Not Found
- **fichier lu** : https://openmobilitydata-data.s3.us-west-1.amazonaws.com/public/feeds/trenitalia-dtr-piemonte/931/20201209/gtf… · 0.39 Mo en 0.5 s

### Fichier

- contenu : agency.txt 0.00 Mo, calendar.txt 0.00 Mo, calendar_dates.txt 4.86 Mo, fare_attributes.txt 0.00 Mo, fare_rules.txt 0.00 Mo, feed_info.txt 0.00 Mo, frequencies.txt 0.00 Mo, licence.txt 0.00 Mo, routes.txt 0.01 Mo, shapes.txt 0.00 Mo, stop_times.txt 0.70 Mo, stops.txt 0.02 Mo, transfers.txt 0.00 Mo, trips.txt 0.14 Mo
- colonnes de trips.txt : `route_id, service_id, trip_id, trip_headsign, trip_short_name, direction_id, shape_id, train_category`
- colonnes de routes.txt : `route_id, agency_id, route_short_name, route_long_name, route_desc, route_type, route_url, route_color`
- colonnes de stops.txt : `stop_id, stop_code, stop_name, stop_desc, stop_lat, stop_lon, zone_id, stop_url, location_type, parent_station`
- colonnes de stop_times.txt : `trip_id, arrival_time, departure_time, stop_id, stop_sequence, shape_dist_traveled`
- agency.txt : `{"agency_id": "ITRP-AG000174", "agency_name": "TRENITALIA", "agency_url": "http://www.trenitalia.it", "agency_timezone": "Europe/Rome", "agency_lang": "it", "agency_phone": ""}`
- feed_info.txt : `{"feed_publisher_name": "CSI Piemonte", "feed_publisher_url": "http://www.csipiemonte.it", "feed_lang": "it", "feed_start_date": "20201209", "feed_end_date": "20201212", "feed_version": "20201209"}`
- circulations du 2019-12-15 au 2020-12-12
- trajets : 1020 ; lignes d'horaires : 10551 ; trajets avec un arrêt en France : 6 ; trajets retenus pour l'étude : 6
- lignes concernées : `ITRP-RO200_4797_20191215_20201…` 004797 « CUNEO - VENTIMIGLIA » type 2 ×2; `ITRP-RO200_4752_20191215_20201…` 004752 « MODANE - TORINO P.NUOVA » type 2 ×2; `ITRP-RO200_4796_20191215_20201…` 004796 « VENTIMIGLIA - CUNEO » type 2 ×1; `ITRP-RO200_4826_20191215_20201…` 004826 « VENTIMIGLIA - TORINO P.NUOVA » type 2 ×1

### Numéros des trains

- trajet : `{"route_id": "ITRP-RO200_4797_20191215_20201212", "service_id": "ITRP-TS200_4797_40828_20191215_20201212", "trip_id": "ITRP-TR200_4797_40828", "trip_headsign": "VENTIMIGLIA F.S.", "trip_short_name": "22987", "direction_id": "", "shape_id": "", "train_category": "REGIONALE"}`
- trajet : `{"route_id": "ITRP-RO200_4797_20191215_20201212", "service_id": "ITRP-TS200_4797_40830_20191215_20201212", "trip_id": "ITRP-TR200_4797_40830", "trip_headsign": "VENTIMIGLIA F.S.", "trip_short_name": "22989", "direction_id": "", "shape_id": "", "train_category": "REGIONALE"}`
- trajet : `{"route_id": "ITRP-RO200_4752_20191215_20201212", "service_id": "ITRP-TS200_4752_47904_20200614_20201212", "trip_id": "ITRP-TR200_4752_47904", "trip_headsign": "TORINO PORTA NUOVA F.S.", "trip_short_name": "10361", "direction_id": "", "shape_id": "", "train_category": "SFM LINEA 3"}`
- trajet : `{"route_id": "ITRP-RO200_4752_20191215_20201212", "service_id": "ITRP-TS200_4752_47906_20200614_20201212", "trip_id": "ITRP-TR200_4752_47906", "trip_headsign": "TORINO PORTA NUOVA F.S.", "trip_short_name": "10363", "direction_id": "", "shape_id": "", "train_category": "SFM LINEA 3"}`
- trajet : `{"route_id": "ITRP-RO200_4796_20191215_20201212", "service_id": "ITRP-TS200_4796_40829_20191215_20201212", "trip_id": "ITRP-TR200_4796_40829", "trip_headsign": "CUNEO F.S.", "trip_short_name": "22988", "direction_id": "", "shape_id": "", "train_category": "REGIONALE"}`
- trajet : `{"route_id": "ITRP-RO200_4826_20191215_20201212", "service_id": "ITRP-TS200_4826_40827_20191215_20201212", "trip_id": "ITRP-TR200_4826_40827", "trip_headsign": "TORINO PORTA NUOVA F.S.", "trip_short_name": "22986", "direction_id": "", "shape_id": "", "train_category": "REGIONALE"}`
- `trip_short_name` : 6 trajets sur 6 ; ex. 22987, 22989, 10361, 10363, 22988 ; sur les jours de la nuit : 0 numéros-jours, 0 portés par plusieurs trajets le même jour, **0 déjà pris** (SNCF, Eurostar, Renfe)
- `route_short_name` : 6 trajets sur 6 ; ex. 4797, 4797, 4752, 4752, 4796 ; sur les jours de la nuit : 0 numéros-jours, 0 portés par plusieurs trajets le même jour, **0 déjà pris** (SNCF, Eurostar, Renfe)
- `route_id (groupe 1)` : 6 trajets sur 6 ; ex. 200, 200, 200, 200, 200 ; sur les jours de la nuit : 0 numéros-jours, 0 portés par plusieurs trajets le même jour, **0 déjà pris** (SNCF, Eurostar, Renfe)
- `route_id (groupe 2)` : 6 trajets sur 6 ; ex. 4797, 4797, 4752, 4752, 4796 ; sur les jours de la nuit : 0 numéros-jours, 0 portés par plusieurs trajets le même jour, **0 déjà pris** (SNCF, Eurostar, Renfe)
- `trip_id (groupe 1)` : 6 trajets sur 6 ; ex. 200, 200, 200, 200, 200 ; sur les jours de la nuit : 0 numéros-jours, 0 portés par plusieurs trajets le même jour, **0 déjà pris** (SNCF, Eurostar, Renfe)
- `trip_id (groupe 2)` : 6 trajets sur 6 ; ex. 4797, 4797, 4752, 4752, 4796 ; sur les jours de la nuit : 0 numéros-jours, 0 portés par plusieurs trajets le même jour, **0 déjà pris** (SNCF, Eurostar, Renfe)
- `trip_id (groupe 3)` : 6 trajets sur 6 ; ex. 40828, 40830, 47904, 47906, 40829 ; sur les jours de la nuit : 0 numéros-jours, 0 portés par plusieurs trajets le même jour, **0 déjà pris** (SNCF, Eurostar, Renfe)
- règle retenue « auto » : trip_short_name × 6

### Simulation de la nuit (programme/etrangers.py)

- lecture et simulation : 1 s (téléchargement : 1 s)
- gares françaises desservies : 0 ; arrêts hors du fichier SNCF : 0 () ; trajets sans arrêt en France écartés : 0 ; simples passages retirés : 0 ; heures mises à l'heure locale : 0
- trains qui s'arrêtent en France, par jour : 12-25 0, 12-26 0, 12-27 0, 12-28 0, 12-29 0, 12-30 0, 12-31 0, 01-01 0, 01-02 0, 01-09 0, 01-12 0
- trains ajoutés : 12-25 0, 12-26 0, 12-27 0, 12-28 0, 12-29 0, 12-30 0, 12-31 0, 01-01 0, 01-02 0 ; tronçons retirés : 0
- **numéros déjà pris le même jour (train écarté) : 0**
- gares du fichier SNCF desservies le 2026-12-28 (passages ; arrêts intermédiaires à 0 min) : 
- heures qui reculent le long d'un parcours (jours témoins) : 0
- arrêts rattachés à une gare du fichier SNCF (0) : 
- **arrêts proches d'une gare française mais non rattachés (0)** : aucun
- **doublons probables avec les horaires publiés (jours témoins) : 0**

### Passages dans les gares témoins (après simulation)

- Breil-sur-Roya (87756833) le 2026-12-28 : 0 passages
- Breil-sur-Roya (87756833) le 2026-12-29 : 0 passages
- Tende (87756882) le 2026-12-28 : 0 passages
- Tende (87756882) le 2026-12-29 : 0 passages
- Modane (87742007) le 2026-12-28 : 0 passages
- Modane (87742007) le 2026-12-29 : 0 passages
_(durée : 69 s)_

## European Sleeper (fichier de la Mobility Database)

- Mobility Database `mdb-3107` · European Sleeper ·  · état active · source https://jbb.ghsq.de/gtfs/eu-es.gtfs.zip · licence 
- **fichier lu** : https://jbb.ghsq.de/gtfs/eu-es.gtfs.zip · 3.77 Mo en 3.7 s

### Fichier

- contenu : agency.txt 0.00 Mo, attributions.txt 0.00 Mo, calendar_dates.txt 0.01 Mo, routes.txt 0.00 Mo, shapes.txt 12.32 Mo, stop_times.txt 0.57 Mo, stops.txt 0.00 Mo, trips.txt 0.05 Mo
- colonnes de trips.txt : `route_id, service_id, shape_id, trip_id`
- colonnes de routes.txt : `route_long_name, route_short_name, agency_id, route_type, route_id, route_color, route_text_color`
- colonnes de stops.txt : `stop_name, stop_id, stop_lat, stop_lon`
- colonnes de stop_times.txt : `trip_id, arrival_time, departure_time, stop_id, stop_sequence, shape_dist_traveled`
- agency.txt : `{"agency_id": "es", "agency_name": "European Sleeper", "agency_url": "https://www.europeansleeper.eu", "agency_timezone": "Europe/Amsterdam", "agency_fare_url": "https://booking.europeansleeper.eu/"}`
- attributions.txt : `{"organization_name": "OpenStreetMap contributors", "is_producer": "1", "attribution_url": "https://www.openstreetmap.org/copyright"}`
- circulations du 2026-12-24 au 2027-12-10
- trajets : 894 ; lignes d'horaires : 10237 ; trajets avec un arrêt en France : 298
- lignes concernées : `ES-400` ES 400 «  » type 105 ×149; `ES-401` ES 401 «  » type 105 ×149; `ES-452` ES 452 «  » type 105 ×149; `ES-453` ES 453 «  » type 105 ×149; `ES-475` ES 475 «  » type 105 ×149; `ES-476` ES 476 «  » type 105 ×149

### Numéros des trains

- trajet : `{"route_id": "ES-400", "service_id": "ES-400-2026-12-25", "shape_id": "shp_105_18", "trip_id": "ES-400-2026-12-25"}`
- trajet : `{"route_id": "ES-400", "service_id": "ES-400-2027-01-04", "shape_id": "shp_105_18", "trip_id": "ES-400-2027-01-04"}`
- trajet : `{"route_id": "ES-400", "service_id": "ES-400-2027-01-27", "shape_id": "shp_105_18", "trip_id": "ES-400-2027-01-27"}`
- trajet : `{"route_id": "ES-400", "service_id": "ES-400-2027-01-29", "shape_id": "shp_105_22", "trip_id": "ES-400-2027-01-29"}`
- trajet : `{"route_id": "ES-400", "service_id": "ES-400-2027-02-01", "shape_id": "shp_105_18", "trip_id": "ES-400-2027-02-01"}`
- trajet : `{"route_id": "ES-400", "service_id": "ES-400-2027-02-03", "shape_id": "shp_105_18", "trip_id": "ES-400-2027-02-03"}`
- `route_short_name (chiffres)` : 894 trajets sur 894 ; ex. 400, 400, 400, 400, 400 ; sur les jours de la nuit : 15 numéros-jours, 0 portés par plusieurs trajets le même jour, **0 déjà pris** (SNCF, Eurostar, Renfe)
- `route_id (chiffres)` : 894 trajets sur 894 ; ex. 400, 400, 400, 400, 400 ; sur les jours de la nuit : 15 numéros-jours, 0 portés par plusieurs trajets le même jour, **0 déjà pris** (SNCF, Eurostar, Renfe)
- `trip_id (groupe 1)` : 894 trajets sur 894 ; ex. 400, 400, 400, 400, 400 ; sur les jours de la nuit : 15 numéros-jours, 0 portés par plusieurs trajets le même jour, **0 déjà pris** (SNCF, Eurostar, Renfe)
- `trip_id (groupe 2)` : 894 trajets sur 894 ; ex. 2026, 2027, 2027, 2027, 2027 ; sur les jours de la nuit : 5 numéros-jours, 5 portés par plusieurs trajets le même jour, **0 déjà pris** (SNCF, Eurostar, Renfe)
- règle retenue « route_short_name » : route_short_name (chiffres) × 894

### Simulation de la nuit (programme/etrangers.py)

- lecture et simulation : 0 s (téléchargement : 4 s)
- gares françaises desservies : 3 ; arrêts hors du fichier SNCF : 26 (Aarau, Amersfoort Centraal, Amsterdam Centraal, Antwerpen-Centraal, Arth-Goldau, Bad Schandau, Bellinzona, Breda, Como San Giovanni, Den Haag HS, Deventer, Dresden Hbf, Děčín hl.n., Eindhoven Centraal, Göschenen, Hamburg-Harburg, Köln Hbf, Köln-Ehrenfeld, Liège-Guillemins, Lugano, Milano Certosa, Pr…) ; trajets sans arrêt en France écartés : 12 ; simples passages retirés : 0 ; heures mises à l'heure locale : 0
- trains qui s'arrêtent en France, par jour : 12-25 1, 12-26 0, 12-27 1, 12-28 1, 12-29 1, 12-30 0, 12-31 0, 01-01 1, 01-02 0, 01-09 0, 01-12 1
- trains ajoutés : 12-25 1, 12-26 0, 12-27 1, 12-28 1, 12-29 1, 12-30 0, 12-31 0, 01-01 1, 01-02 0 ; tronçons retirés : 0
- **numéros déjà pris le même jour (train écarté) : 0**
- gares du fichier SNCF desservies le 2026-12-28 (passages ; arrêts intermédiaires à 0 min) : Berlin Hbf-Lehrter Bahnhof Nord 1, Bruxelles Midi 1, Mons 1, Aulnoye-Aymeries 1, Saint-Quentin 1, Paris Gare du Nord 1
- heures qui reculent le long d'un parcours (jours témoins) : 0
- arrêts rattachés à une gare du fichier SNCF (5) : Aulnoye-Aymeries → Aulnoye-Aymeries (87295600) à 42 m par position; Bruxelles-Midi - Brussel-Zuid → Bruxelles Midi (88140010) à 25 m par position; Mons → Mons (88810000) à 5 m par position; Paris Gare du Nord → Paris Gare du Nord (87271007) à 235 m par position; Saint-Quentin → Saint-Quentin (87296004) à 8 m par position
- **arrêts proches d'une gare française mais non rattachés (0)** : aucun
- **doublons probables avec les horaires publiés (jours témoins) : 0**

### Passages dans les gares témoins (après simulation)

- Paris Gare du Nord (87271007) le 2026-12-28 : 1 passages : 34:09 34:09 476 Berlin Hbf-Lehrter Bahnhof Nord → Paris Gare du Nord
- Paris Gare du Nord (87271007) le 2026-12-29 : 1 passages : 17:42 17:42 475 Paris Gare du Nord → Berlin Hbf-Lehrter Bahnhof Nord
- Saint-Quentin (87296004) le 2026-12-28 : 1 passages : 32:34 32:37 476 Berlin Hbf-Lehrter Bahnhof Nord → Paris Gare du Nord
- Saint-Quentin (87296004) le 2026-12-29 : 1 passages : 19:11 19:14 475 Paris Gare du Nord → Berlin Hbf-Lehrter Bahnhof Nord
- Aulnoye-Aymeries (87295600) le 2026-12-28 : 1 passages : 31:43 31:57 476 Berlin Hbf-Lehrter Bahnhof Nord → Paris Gare du Nord
- Aulnoye-Aymeries (87295600) le 2026-12-29 : 1 passages : 19:49 20:04 475 Paris Gare du Nord → Berlin Hbf-Lehrter Bahnhof Nord
_(durée : 4 s)_

## European Sleeper dans le fichier allemand (gtfs.de, données DELFI)

- **fichier lu** : https://download.gtfs.de/germany/fv_free/latest.zip · 0.57 Mo en 1.2 s

### Fichier

- contenu : agency.txt 0.00 Mo, attributions.txt 0.00 Mo, calendar.txt 0.05 Mo, calendar_dates.txt 0.04 Mo, feed_info.txt 0.00 Mo, routes.txt 0.00 Mo, stop_times.txt 2.65 Mo, stops.txt 0.10 Mo, trips.txt 0.09 Mo
- colonnes de trips.txt : `route_id, service_id, trip_id`
- colonnes de routes.txt : `route_long_name, route_short_name, agency_id, route_type, route_id`
- colonnes de stops.txt : `stop_name, parent_station, stop_id, stop_lat, stop_lon, location_type`
- colonnes de stop_times.txt : `trip_id, arrival_time, departure_time, stop_id, stop_sequence, pickup_type, drop_off_type`
- agency.txt : `{"agency_id": "1", "agency_name": "Dänische Staatsbahnen", "agency_url": "https://www.bahn.de", "agency_timezone": "Europe/Berlin", "agency_lang": "de"}`
- agency.txt : `{"agency_id": "2", "agency_name": "BahnTouristikExpress", "agency_url": "https://www.bahn.de", "agency_timezone": "Europe/Berlin", "agency_lang": "de"}`
- agency.txt : `{"agency_id": "3", "agency_name": "European Sleeper", "agency_url": "https://www.bahn.de", "agency_timezone": "Europe/Berlin", "agency_lang": "de"}`
- agency.txt : `{"agency_id": "4", "agency_name": "DB Fernverkehr AG", "agency_url": "https://www.bahn.de", "agency_timezone": "Europe/Berlin", "agency_lang": "de"}`
- feed_info.txt : `{"feed_publisher_name": "gtfs.de - GTFS für Deutschland, Daten bereitgestellt von DELFI e.V.", "feed_publisher_url": "http://gtfs.de", "feed_lang": "de", "feed_version": "latest-free-20261226", "feed_contact_email": "info@gtfs.de", "feed_contact_url": "https://gtfs.de"}`
- attributions.txt : `{"attribution_id": "1", "organization_name": "DELFI e.V", "is_producer": "1", "attribution_url": "https://www.delfi.de", "attribution_email": ""}`
- attributions.txt : `{"attribution_id": "2", "organization_name": "GTFS.de", "is_producer": "1", "attribution_url": "https://wwww.gtfs.de", "attribution_email": "info@gtfs.de"}`
- attributions.txt : `{"attribution_id": "3", "organization_name": "OpenStreetMap contributors (line shapes)", "is_producer": "", "attribution_url": "https://openstreetmap.org", "attribution_email": ""}`
- circulations du 2026-12-26 au 2027-01-25
- trajets : 7945 ; lignes d'horaires : 81298 ; trajets avec un arrêt en France : 89 ; trajets retenus pour l'étude : 37
- lignes concernées : `1e` ES «  » type 2 ×37

### Numéros des trains

- trajet : `{"route_id": "1e", "service_id": "10j", "trip_id": "14exv"}`
- trajet : `{"route_id": "1e", "service_id": "10j", "trip_id": "dsor"}`
- trajet : `{"route_id": "1e", "service_id": "110", "trip_id": "5nyj"}`
- trajet : `{"route_id": "1e", "service_id": "110", "trip_id": "bbmn"}`
- trajet : `{"route_id": "1e", "service_id": "1l", "trip_id": "16p8t"}`
- trajet : `{"route_id": "1e", "service_id": "2h", "trip_id": "16slr"}`
- `trip_id (chiffres)` : 2 trajets sur 37 ; ex. 96, 167 ; sur les jours de la nuit : 1 numéros-jours, 0 portés par plusieurs trajets le même jour, **0 déjà pris** (SNCF, Eurostar, Renfe)
- `trip_id` : 1 trajets sur 37 ; ex. 17320 ; sur les jours de la nuit : 0 numéros-jours, 0 portés par plusieurs trajets le même jour, **0 déjà pris** (SNCF, Eurostar, Renfe)
- règle retenue « auto » : aucun × 37

### Simulation de la nuit (programme/etrangers.py)

- lecture et simulation : 0 s (téléchargement : 1 s)
- gares françaises desservies : 0 ; arrêts hors du fichier SNCF : 0 () ; trajets sans arrêt en France écartés : 0 ; simples passages retirés : 0 ; heures mises à l'heure locale : 0
- trains qui s'arrêtent en France, par jour : 12-25 0, 12-26 0, 12-27 0, 12-28 0, 12-29 0, 12-30 0, 12-31 0, 01-01 0, 01-02 0, 01-09 0, 01-12 0
- trains ajoutés : 12-25 0, 12-26 0, 12-27 0, 12-28 0, 12-29 0, 12-30 0, 12-31 0, 01-01 0, 01-02 0 ; tronçons retirés : 0
- **numéros déjà pris le même jour (train écarté) : 0**
- gares du fichier SNCF desservies le 2026-12-28 (passages ; arrêts intermédiaires à 0 min) : 
- heures qui reculent le long d'un parcours (jours témoins) : 0
- arrêts rattachés à une gare du fichier SNCF (0) : 
- **arrêts proches d'une gare française mais non rattachés (0)** : aucun
- **doublons probables avec les horaires publiés (jours témoins) : 0**

### Passages dans les gares témoins (après simulation)

- Paris Gare du Nord (87271007) le 2026-12-28 : 0 passages
- Paris Gare du Nord (87271007) le 2026-12-29 : 0 passages
- Saint-Quentin (87296004) le 2026-12-28 : 0 passages
- Saint-Quentin (87296004) le 2026-12-29 : 0 passages
- Aulnoye-Aymeries (87295600) le 2026-12-28 : 0 passages
- Aulnoye-Aymeries (87295600) le 2026-12-29 : 0 passages
_(durée : 2 s)_

## Trenitalia France (Frecciarossa)

- transport.data.gouv.fr : **Réseau national Trenitalia France** · `horaires-des-trains-trenitalia-france` · producteur TRENITALIA FRANCE · licence **lov2** · mis à jour 2026-12-26T03:54:25.924426Z
  - « GTFS RT Trenitalia France » · gtfs-rt · https://proxy.transport.data.gouv.fr/resource/trenitalia-gtfs-rt · mise à jour 2026-12-26T03:54
  - « GTFS Trenitalia France » · gtfs · https://www.data.gouv.fr/api/1/datasets/r/bdecea2c-ebc9-4f22-812d-927e4a2e4bad · validité 2026-12-26 → 2027-06-26 · mise à jour 2026-12-25T19:43
- **fichier lu** : https://www.data.gouv.fr/api/1/datasets/r/bdecea2c-ebc9-4f22-812d-927e4a2e4bad · 0.08 Mo en 1.0 s

### Fichier

- contenu : agency.txt 0.00 Mo, calendar_dates.txt 0.06 Mo, feed_info.txt 0.00 Mo, routes.txt 0.00 Mo, stop_times.txt 0.44 Mo, stops.txt 0.00 Mo, trips.txt 0.06 Mo
- colonnes de trips.txt : `route_id, service_id, trip_id`
- colonnes de routes.txt : `route_id, agency_id, route_short_name, route_long_name, route_type`
- colonnes de stops.txt : `stop_id, stop_name, stop_lat, stop_lon`
- colonnes de stop_times.txt : `trip_id, arrival_time, departure_time, stop_id, stop_sequence`
- agency.txt : `{"agency_id": "TI", "agency_name": "Trenitalia", "agency_url": "https://www.trenitalia.com/", "agency_timezone": "UTC"}`
- feed_info.txt : `{"feed_publisher_name": "Trenitalia France", "feed_publisher_url": "https://www.trenitalia.com/trenitalia-france.html", "feed_lang": "fr"}`
- circulations du 2026-12-26 au 2027-06-26
- trajets : 3269 ; lignes d'horaires : 13626 ; trajets avec un arrêt en France : 3269
- lignes concernées : `6651` Paris-Gare-de-Lyon/Lyon-P… « Paris-Gare-de-Lyon/Lyon-Perrache-Voyageurs » type 2 ×183; `6119` Paris-Gare-de-Lyon/Marsei… « Paris-Gare-de-Lyon/Marseille-St-Charles » type 2 ×183; `6147` Paris-Gare-de-Lyon/Marsei… « Paris-Gare-de-Lyon/Marseille-St-Charles » type 2 ×183; `6140` Marseille-St-Charles/Pari… « Marseille-St-Charles/Paris-Gare-de-Lyon » type 2 ×183; `6657` Paris-Gare-de-Lyon/Lyon-P… « Paris-Gare-de-Lyon/Lyon-Perrache-Voyageurs » type 2 ×183; `6656` Lyon-Perrache-Voyageurs/P… « Lyon-Perrache-Voyageurs/Paris-Gare-de-Lyon » type 2 ×183; `6105` Paris-Gare-de-Lyon/Marsei… « Paris-Gare-de-Lyon/Marseille-St-Charles » type 2 ×183; `6108` Marseille-St-Charles/Pari… « Marseille-St-Charles/Paris-Gare-de-Lyon » type 2 ×183; `6104` Marseille-St-Charles/Pari… « Marseille-St-Charles/Paris-Gare-de-Lyon » type 2 ×183; `9292` Milano Centrale/Paris-Gar… « Milano Centrale/Paris-Gare-de-Lyon » type 2 ×179; `9296` Milano Centrale/Paris-Gar… « Milano Centrale/Paris-Gare-de-Lyon » type 2 ×179; `9287` Paris-Gare-de-Lyon/Milano… « Paris-Gare-de-Lyon/Milano Centrale » type 2 ×179

### Numéros des trains

- trajet : `{"route_id": "6651", "service_id": "57941", "trip_id": "74961"}`
- trajet : `{"route_id": "6119", "service_id": "57942", "trip_id": "74962"}`
- trajet : `{"route_id": "6658", "service_id": "57944", "trip_id": "74964"}`
- trajet : `{"route_id": "6147", "service_id": "57946", "trip_id": "74966"}`
- trajet : `{"route_id": "6647", "service_id": "57947", "trip_id": "74967"}`
- trajet : `{"route_id": "6654", "service_id": "57948", "trip_id": "74968"}`
- `route_id` : 3269 trajets sur 3269 ; ex. 6651, 6119, 6658, 6147, 6647 ; sur les jours de la nuit : 160 numéros-jours, 0 portés par plusieurs trajets le même jour, **0 déjà pris** (SNCF, Eurostar, Renfe)
- `trip_id` : 3269 trajets sur 3269 ; ex. 74961, 74962, 74964, 74966, 74967 ; sur les jours de la nuit : 160 numéros-jours, 0 portés par plusieurs trajets le même jour, **2 déjà pris** (SNCF, Eurostar, Renfe)
- règle retenue « route_id » : route_id × 3269

### Simulation de la nuit (programme/etrangers.py)

- lecture et simulation : 0 s (téléchargement : 1 s)
- gares françaises desservies : 10 ; arrêts hors du fichier SNCF : 1 (St-Cassin-la-Cascade) ; trajets sans arrêt en France écartés : 0 ; simples passages retirés : 0 ; heures mises à l'heure locale : 784
- trains qui s'arrêtent en France, par jour : 12-25 0, 12-26 22, 12-27 18, 12-28 22, 12-29 22, 12-30 20, 12-31 20, 01-01 20, 01-02 16, 01-09 16, 01-12 18
- trains ajoutés : 12-25 0, 12-26 22, 12-27 18, 12-28 22, 12-29 22, 12-30 20, 12-31 20, 01-01 20, 01-02 16 ; tronçons retirés : 0
- **numéros déjà pris le même jour (train écarté) : 0**
- gares du fichier SNCF desservies le 2026-12-28 (passages ; arrêts intermédiaires à 0 min) : Paris Gare de Lyon Hall 1 - 2 22, Lyon Part Dieu 18, Lyon Perrache 10, Marseille Saint-Charles 6, Aix-en-Provence TGV 6, Avignon TGV 6, Chambéry - Challes-les-Eaux 4, Saint-Jean-de-Maurienne Arvan 4, Modane 4, Lyon Saint-Exupéry TGV 4
- heures qui reculent le long d'un parcours (jours témoins) : 0
- arrêts rattachés à une gare du fichier SNCF (10) : Aix-en-Provence-TGV → Aix-en-Provence TGV (87319012) à 0 m par position; Avignon-TGV → Avignon TGV (87318964) à 6 m par position; Chambéry-Challes-les-Eaux → Chambéry - Challes-les-Eaux (87741009) à 13 m par position; Lyon-Part-Dieu → Lyon Part Dieu (87723197) à 71 m par position; Lyon-Perrache-Voyageurs → Lyon Perrache (87722025) à 26 m par position; Lyon-St-Exupéry-TGV → Lyon Saint-Exupéry TGV (87762906) à 68 m par position; Marseille-St-Charles → Marseille Saint-Charles (87751008) à 77 m par position; Modane → Modane (87742007) à 107 m par position; Paris-Gare-de-Lyon → Paris Gare de Lyon Hall 1 - 2 (87686006) à 27 m par position; St-Jean-de-Maurienne-Arvan → Saint-Jean-de-Maurienne Arvan (87742320) à 26 m par position
- **arrêts proches d'une gare française mais non rattachés (2)** : St-Cassin-la-Cascade (`10008`, à 3971 m de Aiguebelette-le-Lac); Pressins (`10056`, à 3712 m de Les Abrets - Rue-Italie)
- **doublons probables avec les horaires publiés (jours témoins) : 0**

### Passages dans les gares témoins (après simulation)

- Paris Gare de Lyon Hall 1 - 2 (87686006) le 2026-12-28 : 22 passages : 06:00 06:00 6635 Paris Gare de Lyon Hall 1 - 2 → Lyon Perrache · 06:08 06:08 6147 Paris Gare de Lyon Hall 1 - 2 → Marseille Saint-Charles · 07:30 07:30 9281 Paris Gare de Lyon Hall 1 - 2 → Modane · 08:34 08:34 6650 Lyon Perrache → Paris Gare de Lyon Hall 1 - 2 · 09:30 09:30 6647 Paris Gare de Lyon Hall 1 - 2 → Lyon Perrache · 10:13 10:13 6140 Marseille Saint-Charles → Paris Gare de Lyon Hall 1 - 2 · 11:08 11:08 6105 Paris Gare de Lyon Hall 1 - 2 → Marseille Saint-Charles · 11:51 11:51 6652 Lyon Perrache → Paris Gare de Lyon Hall 1 - 2 · 12:26 12:26 6649 Paris Gare de Lyon Hall 1 - 2 → Lyon Perrache · 13:22 13:22 9292 Modane → Paris Gare de Lyon Hall 1 - 2 · 13:54 13:54 6104 Marseille Saint-Charles → Paris Gare de Lyon Hall 1 - 2 · 14:14 14:14 6651 Paris Gare de Lyon Hall 1 - 2 → Lyon Perrache · 14:56 14:56 6654 Lyon Perrache → Paris Gare de Lyon Hall 1 - 2 · 15:26 15:26 9287 Paris Gare de Lyon Hall 1 - 2 → Modane · 17:18 17:18 6662 Lyon Perrache → Paris Gare de Lyon Hall 1 - 2 · 17:30 17:30 6657 Paris Gare de Lyon Hall 1 - 2 → Lyon Part Dieu · 18:30 18:30 6119 Paris Gare de Lyon Hall 1 - 2 → Marseille Saint-Charles · 18:47 18:47 6108 Marseille Saint-Charles → Paris Gare de Lyon Hall 1 - 2 · 19:18 19:18 6656 Lyon Perrache → Paris Gare de Lyon Hall 1 - 2 · 20:00 20:00 6655 Paris Gare de Lyon Hall 1 - 2 → Lyon Perrache · 22:00 22:00 6658 Lyon Part Dieu → Paris Gare de Lyon Hall 1 - 2 · 22:36 22:36 9296 Modane → Paris Gare de Lyon Hall 1 - 2
- Paris Gare de Lyon Hall 1 - 2 (87686006) le 2026-12-29 : 22 passages : 06:00 06:00 6635 Paris Gare de Lyon Hall 1 - 2 → Lyon Perrache · 06:08 06:08 6147 Paris Gare de Lyon Hall 1 - 2 → Marseille Saint-Charles · 07:30 07:30 9281 Paris Gare de Lyon Hall 1 - 2 → Modane · 08:34 08:34 6650 Lyon Perrache → Paris Gare de Lyon Hall 1 - 2 · 09:30 09:30 6647 Paris Gare de Lyon Hall 1 - 2 → Lyon Perrache · 10:13 10:13 6140 Marseille Saint-Charles → Paris Gare de Lyon Hall 1 - 2 · 11:08 11:08 6105 Paris Gare de Lyon Hall 1 - 2 → Marseille Saint-Charles · 11:51 11:51 6652 Lyon Perrache → Paris Gare de Lyon Hall 1 - 2 · 12:26 12:26 6649 Paris Gare de Lyon Hall 1 - 2 → Lyon Perrache · 13:22 13:22 9292 Modane → Paris Gare de Lyon Hall 1 - 2 · 13:58 13:58 6104 Marseille Saint-Charles → Paris Gare de Lyon Hall 1 - 2 · 14:14 14:14 6651 Paris Gare de Lyon Hall 1 - 2 → Lyon Perrache · 15:00 15:00 6654 Lyon Perrache → Paris Gare de Lyon Hall 1 - 2 · 15:26 15:26 9287 Paris Gare de Lyon Hall 1 - 2 → Modane · 17:18 17:18 6662 Lyon Perrache → Paris Gare de Lyon Hall 1 - 2 · 17:30 17:30 6657 Paris Gare de Lyon Hall 1 - 2 → Lyon Part Dieu · 18:30 18:30 6119 Paris Gare de Lyon Hall 1 - 2 → Marseille Saint-Charles · 18:47 18:47 6108 Marseille Saint-Charles → Paris Gare de Lyon Hall 1 - 2 · 19:18 19:18 6656 Lyon Perrache → Paris Gare de Lyon Hall 1 - 2 · 20:00 20:00 6655 Paris Gare de Lyon Hall 1 - 2 → Lyon Perrache · 22:00 22:00 6658 Lyon Part Dieu → Paris Gare de Lyon Hall 1 - 2 · 22:36 22:36 9296 Modane → Paris Gare de Lyon Hall 1 - 2
- Lyon Part Dieu (87723197) le 2026-12-28 : 18 passages : 06:32 06:38 6650 Lyon Perrache → Paris Gare de Lyon Hall 1 - 2 · 07:53 08:07 6635 Paris Gare de Lyon Hall 1 - 2 → Lyon Perrache · 08:02 08:16 6140 Marseille Saint-Charles → Paris Gare de Lyon Hall 1 - 2 · 09:26 09:31 9281 Paris Gare de Lyon Hall 1 - 2 → Modane · 09:48 09:54 6652 Lyon Perrache → Paris Gare de Lyon Hall 1 - 2 · 11:12 11:27 9292 Modane → Paris Gare de Lyon Hall 1 - 2 · 11:26 11:37 6647 Paris Gare de Lyon Hall 1 - 2 → Lyon Perrache · 12:50 13:00 6654 Lyon Perrache → Paris Gare de Lyon Hall 1 - 2 · 14:22 14:28 6649 Paris Gare de Lyon Hall 1 - 2 → Lyon Perrache · 15:16 15:24 6662 Lyon Perrache → Paris Gare de Lyon Hall 1 - 2 · 16:10 16:16 6651 Paris Gare de Lyon Hall 1 - 2 → Lyon Perrache · 17:16 17:22 6656 Lyon Perrache → Paris Gare de Lyon Hall 1 - 2 · 17:19 17:23 9287 Paris Gare de Lyon Hall 1 - 2 → Modane · 19:26 19:26 6657 Paris Gare de Lyon Hall 1 - 2 → Lyon Part Dieu · 20:02 20:02 6658 Lyon Part Dieu → Paris Gare de Lyon Hall 1 - 2 · 20:32 20:38 9296 Modane → Paris Gare de Lyon Hall 1 - 2 · 20:26 20:54 6119 Paris Gare de Lyon Hall 1 - 2 → Marseille Saint-Charles · 21:53 21:57 6655 Paris Gare de Lyon Hall 1 - 2 → Lyon Perrache
- Lyon Part Dieu (87723197) le 2026-12-29 : 18 passages : 06:32 06:38 6650 Lyon Perrache → Paris Gare de Lyon Hall 1 - 2 · 07:53 08:07 6635 Paris Gare de Lyon Hall 1 - 2 → Lyon Perrache · 08:02 08:16 6140 Marseille Saint-Charles → Paris Gare de Lyon Hall 1 - 2 · 09:26 09:31 9281 Paris Gare de Lyon Hall 1 - 2 → Modane · 09:48 09:54 6652 Lyon Perrache → Paris Gare de Lyon Hall 1 - 2 · 11:12 11:27 9292 Modane → Paris Gare de Lyon Hall 1 - 2 · 11:26 11:37 6647 Paris Gare de Lyon Hall 1 - 2 → Lyon Perrache · 12:50 13:00 6654 Lyon Perrache → Paris Gare de Lyon Hall 1 - 2 · 14:22 14:28 6649 Paris Gare de Lyon Hall 1 - 2 → Lyon Perrache · 15:16 15:24 6662 Lyon Perrache → Paris Gare de Lyon Hall 1 - 2 · 16:10 16:16 6651 Paris Gare de Lyon Hall 1 - 2 → Lyon Perrache · 17:16 17:22 6656 Lyon Perrache → Paris Gare de Lyon Hall 1 - 2 · 17:19 17:23 9287 Paris Gare de Lyon Hall 1 - 2 → Modane · 19:26 19:26 6657 Paris Gare de Lyon Hall 1 - 2 → Lyon Part Dieu · 20:02 20:02 6658 Lyon Part Dieu → Paris Gare de Lyon Hall 1 - 2 · 20:32 20:38 9296 Modane → Paris Gare de Lyon Hall 1 - 2 · 20:26 20:54 6119 Paris Gare de Lyon Hall 1 - 2 → Marseille Saint-Charles · 21:53 21:57 6655 Paris Gare de Lyon Hall 1 - 2 → Lyon Perrache
- Marseille Saint-Charles (87751008) le 2026-12-28 : 6 passages : 06:18 06:18 6140 Marseille Saint-Charles → Paris Gare de Lyon Hall 1 - 2 · 09:32 09:32 6147 Paris Gare de Lyon Hall 1 - 2 → Marseille Saint-Charles · 10:25 10:25 6104 Marseille Saint-Charles → Paris Gare de Lyon Hall 1 - 2 · 14:46 14:46 6105 Paris Gare de Lyon Hall 1 - 2 → Marseille Saint-Charles · 15:22 15:22 6108 Marseille Saint-Charles → Paris Gare de Lyon Hall 1 - 2 · 22:42 22:42 6119 Paris Gare de Lyon Hall 1 - 2 → Marseille Saint-Charles
- Marseille Saint-Charles (87751008) le 2026-12-29 : 6 passages : 06:18 06:18 6140 Marseille Saint-Charles → Paris Gare de Lyon Hall 1 - 2 · 09:32 09:32 6147 Paris Gare de Lyon Hall 1 - 2 → Marseille Saint-Charles · 10:25 10:25 6104 Marseille Saint-Charles → Paris Gare de Lyon Hall 1 - 2 · 14:46 14:46 6105 Paris Gare de Lyon Hall 1 - 2 → Marseille Saint-Charles · 15:22 15:22 6108 Marseille Saint-Charles → Paris Gare de Lyon Hall 1 - 2 · 22:42 22:42 6119 Paris Gare de Lyon Hall 1 - 2 → Marseille Saint-Charles
- Modane (87742007) le 2026-12-28 : 4 passages : 08:35 08:50 9292 Modane → Paris Gare de Lyon Hall 1 - 2 · 12:02 12:10 9281 Paris Gare de Lyon Hall 1 - 2 → Modane · 17:52 18:12 9296 Modane → Paris Gare de Lyon Hall 1 - 2 · 20:01 20:08 9287 Paris Gare de Lyon Hall 1 - 2 → Modane
- Modane (87742007) le 2026-12-29 : 4 passages : 08:35 08:50 9292 Modane → Paris Gare de Lyon Hall 1 - 2 · 12:02 12:10 9281 Paris Gare de Lyon Hall 1 - 2 → Modane · 17:52 18:12 9296 Modane → Paris Gare de Lyon Hall 1 - 2 · 20:01 20:08 9287 Paris Gare de Lyon Hall 1 - 2 → Modane

### Temps réel publié par l'opérateur

- https://proxy.transport.data.gouv.fr/resource/trenitalia-gtfs-rt : 6860 octets en 0.3 s ; 36 entités (trajet 36) ; trajets reconnus dans le fichier d'horaires : 36/36 ; dont trajets qui s'arrêtent en France : 36 ; retards non nuls : 135
  - `{"arrets": 5, "id": "0", "sorte": "trajet", "trip_id": "74962", "start_time": "17:30:00", "start_date": "20261227", "route_id": "6119", "vehicule": "57942", "retards": []}`
  - `{"arrets": 3, "id": "1", "sorte": "trajet", "trip_id": "74968", "start_time": "11:42:00", "start_date": "20261226", "route_id": "6654", "vehicule": "57948", "retards": [124, 124, 72, 109, -182, -182]}`
  - `{"arrets": 5, "id": "2", "sorte": "trajet", "trip_id": "74970", "start_time": "05:18:00", "start_date": "20261226", "route_id": "6140", "vehicule": "57950", "retards": [-19, -19, 112, 83, 188, 86]}`
  - `{"arrets": 6, "id": "3", "sorte": "trajet", "trip_id": "74978", "start_time": "06:30:00", "start_date": "20261226", "route_id": "9281", "vehicule": "57958", "retards": [-10, -10, -91, -13, 615, 394]}`
_(durée : 2 s)_

## Le direct (Train Nomade) montre-t-il déjà ces trains ?

- Marseille Saint-Charles (87751008) : 36 passages dans le direct ; zou : 7 attendus (20:03 17490, 21:03 17492, 22:03 17494, 19:57 17495, 23:03 17496, 20:57 17497), retrouvés 6 ; zou-region : 7 attendus (19:57 17495, 23:03 17496, 21:03 17492, 20:57 17497, 20:03 17490, 21:57 17499), retrouvés 6 ; trenitalia : 1 attendus (22:42 6119), retrouvés 0
- Toulon (87755009) : 14 passages dans le direct ; zou : 7 attendus (20:19 17492, 19:47 17493, 21:20 17494, 20:43 17495, 22:19 17496, 21:43 17497), retrouvés 6 ; zou-region : 7 attendus (20:43 17495, 22:19 17496, 20:19 17492, 21:43 17497, 22:43 17499, 19:47 17493), retrouvés 6
- Cannes (87757625) : 28 passages dans le direct ; zou : 7 attendus (20:06 17491, 21:17 17493, 20:01 17494, 22:04 17495, 20:57 17496, 23:06 17497), retrouvés 6 ; zou-region : 7 attendus (22:04 17495, 20:57 17496, 20:06 17491, 23:06 17497, 21:57 17498, 21:17 17493), retrouvés 6
- Nice-Ville (87756056) : 29 passages dans le direct ; zou : 5 attendus (20:37 17491, 21:46 17493, 22:34 17495, 20:25 17496, 21:22 17498), retrouvés 4 ; zou-region : 5 attendus (22:34 17495, 20:25 17496, 20:37 17491, 21:22 17498, 21:46 17493), retrouvés 4
- Breil-sur-Roya (87756833) : aucun train de ces opérateurs dans la fenêtre du direct (de 30 min avant à 3 h après)
- Latour-de-Carol - Enveitg (87611483) : aucun train de ces opérateurs dans la fenêtre du direct (de 30 min avant à 3 h après)
- Cerbère (87785006) : aucun train de ces opérateurs dans la fenêtre du direct (de 30 min avant à 3 h après)
- Tende (87756882) : aucun train de ces opérateurs dans la fenêtre du direct (de 30 min avant à 3 h après)
- Modane (87742007) : 1 passages dans le direct ; trenitalia : 1 attendus (20:08 9287), retrouvés 0
- Paris Gare du Nord (87271007) : aucun train de ces opérateurs dans la fenêtre du direct (de 30 min avant à 3 h après)
- Saint-Quentin (87296004) : aucun train de ces opérateurs dans la fenêtre du direct (de 30 min avant à 3 h après)
- Aulnoye-Aymeries (87295600) : aucun train de ces opérateurs dans la fenêtre du direct (de 30 min avant à 3 h après)
- Paris Gare de Lyon Hall 1 - 2 (87686006) : 33 passages dans le direct ; trenitalia : 3 attendus (22:36 9296, 19:59 6655, 22:00 6658), retrouvés 0
- Lyon Part Dieu (87723197) : 48 passages dans le direct ; trenitalia : 4 attendus (20:38 9296, 21:57 6655, 20:54 6119, 20:06 6658), retrouvés 0
_(durée : 17 s)_
