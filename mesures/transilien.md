# Horaires Transilien (RER et Transilien) : mesure n° 2

Mesuré le 2026-12-23 23:08 (heure de Paris), sans rien publier. Jour étudié : 2026-12-23.

Fichier : 84 Mo décompressés.

## 1. Structure des fichiers

**transfers.txt** (0.8 Mo) — colonnes : from_stop_id, to_stop_id, transfer_type, min_transfer_time
- IDFM:463079 | IDFM:21966 | 2 | 128
- IDFM:471214 | IDFM:monomodalStopPlace:45771 | 2 | 141
- IDFM:472627 | IDFM:472451 | 2 | 126

**ticketing_deep_links.txt** (0.0 Mo) — colonnes : ticketing_deep_link_id, web_url, android_intent_uri, ios_universal_link_url
- ticketing_deep_link:1 | https://app.idf-mobilites.fr/gtfs | https://app.idf-mobilites.fr/gtfs | https://app.idf-mobilites.fr/gtfs

**agency.txt** (0.0 Mo) — colonnes : agency_id, agency_name, agency_url, agency_timezone, agency_lang, agency_phone, agency_email, agency_fare_url, ticketing_deep_link_id
- IDFM:71 | RER | https://www.iledefrance-mobilites.fr | Europe/Paris |  |  |  | https://app.idf-mobilites.fr/gtfs | ticketing_deep_link:1
- IDFM:1046 | Transilien | https://www.iledefrance-mobilites.fr | Europe/Paris |  |  |  |  | 
- IDFM:93 | TER | https://www.iledefrance-mobilites.fr | Europe/Paris |  |  |  |  | 

**calendar_dates.txt** (0.0 Mo) — colonnes : service_id, date, exception_type
- IDFM:TN:74890970 | 20270104 | 1
- IDFM:TN:74890976 | 20261231 | 1
- IDFM:TN:74890976 | 20261230 | 1

**calendar.txt** (0.0 Mo) — colonnes : service_id, monday, tuesday, wednesday, thursday, friday, saturday, sunday, start_date, end_date
- IDFM:TN:74890970 | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 20270104 | 20270114
- IDFM:TN:74890976 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 20261227 | 20270121
- IDFM:TN:74890982 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 20261225 | 20270116

**stops.txt** (0.7 Mo) — colonnes : stop_id, stop_code, stop_name, stop_desc, stop_lon, stop_lat, zone_id, stop_url, location_type, parent_station, stop_timezone, level_id, wheelchair_boarding, platform_code, stop_access
- IDFM:monomodalStopPlace:58267 |  | Les Boullereaux Champigny |  | 2.511990843607618 | 48.82486398816196 | 3 |  | 0 | IDFM:73098 |  |  | 1 |  | 
- IDFM:monomodalStopPlace:58288 |  | Les Yvris Noisy-le-Grand |  | 2.5799804563719477 | 48.82311348135466 | 4 |  | 0 | IDFM:73096 |  |  | 0 |  | 
- IDFM:monomodalStopPlace:58270 |  | Champigny |  | 2.510538043646919 | 48.80682309456137 | 3 |  | 0 | IDFM:73042 |  |  | 1 |  | 

**trips.txt** (4.1 Mo) — colonnes : route_id, service_id, trip_id, trip_headsign, trip_short_name, direction_id, block_id, shape_id, wheelchair_accessible, bikes_allowed
- IDFM:C01736 | IDFM:TN:00057536-c491-3699-9a42-b8e07b… | IDFM:TN:SNCF:5e5e3d7f-aeda-48d8-90bf-b… | ROPO | 165477 | 1 |  |  | 1 | 0
- IDFM:C01741 | IDFM:TN:00057536-c491-3699-9a42-b8e07b… | IDFM:TN:SNCF:fde578aa-518c-4a37-981a-9… | VERI | 165331 | 1 |  |  | 1 | 0
- IDFM:C01728 | IDFM:TN:00057536-c491-3699-9a42-b8e07b… | IDFM:TN:SNCF:4020ed1e-32e8-41ef-8a1b-a… | JOVA | 158436 | 0 |  |  | 1 | 0

**attributions.txt** (0.0 Mo) — colonnes : attribution_id, route_id, trip_id, is_operator, organization_name, attribution_url, attribution_email, attribution_phone
-  | IDFM:C01740 |  | 1 | SVCO |  |  | 
-  | IDFM:C01850 |  | 1 | SNCF |  |  | 
-  | IDFM:C01851 |  | 1 | SNCF |  |  | 

**routes.txt** (0.0 Mo) — colonnes : route_id, agency_id, route_short_name, route_long_name, route_desc, route_type, route_url, route_color, route_text_color, route_sort_order
- IDFM:C01745 | IDFM:93 | TER | TER Bourgogne - Franche-Comté |  | 2 |  | AAAAAA | 000000 | 
- IDFM:C01744 | IDFM:93 | TER | TER Centre - Val de Loire |  | 2 |  | AAAAAA | 000000 | 
- IDFM:C01746 | IDFM:93 | TER | TER Hauts-de-France |  | 2 |  | AAAAAA | 000000 | 

**stop_times.txt** (66.0 Mo) — colonnes : trip_id, arrival_time, departure_time, start_pickup_drop_off_window, end_pickup_drop_off_window, stop_id, stop_sequence, pickup_type, drop_off_type, local_zone_id, stop_headsign, timepoint, pickup_booking_rule_id, drop_off_booking_rule_id
- IDFM:TN:SNCF:5e5e3d7f-aeda-48d8-90bf-b… | 21:35:00 | 21:35:00 |  |  | IDFM:monomodalStopPlace:43238 | 1 | 0 | 1 |  |  | 1 |  | 
- IDFM:TN:SNCF:5e5e3d7f-aeda-48d8-90bf-b… | 21:39:20 | 21:40:00 |  |  | IDFM:monomodalStopPlace:43214 | 2 | 0 | 0 |  |  | 1 |  | 
- IDFM:TN:SNCF:5e5e3d7f-aeda-48d8-90bf-b… | 21:42:00 | 21:42:40 |  |  | IDFM:monomodalStopPlace:43111 | 3 | 0 | 0 |  |  | 1 |  | 

**pathways.txt** (1.2 Mo) — colonnes : pathway_id, from_stop_id, to_stop_id, pathway_mode, is_bidirectional, length, traversal_time, stair_count, max_slope, min_width, signposted_as, reversed_signposted_as
- IDFM:StopPlaceEntrance:50148638:monomo… | IDFM:StopPlaceEntrance:50148638 | IDFM:monomodalStopPlace:47009 | 1 | 1 | 128.43 | 136 |  |  |  |  | 
- IDFM:StopPlaceEntrance:50148639:monomo… | IDFM:StopPlaceEntrance:50148639 | IDFM:monomodalStopPlace:47009 | 1 | 1 | 93.43 | 99 |  |  |  |  | 
- IDFM:StopPlaceEntrance:50170264:monomo… | IDFM:StopPlaceEntrance:50170264 | IDFM:monomodalStopPlace:47095 | 1 | 1 | 102.61 | 108 |  |  |  |  | 

**object_codes_extension.txt** (10.6 Mo) — colonnes : object_type, object_id, object_system, object_code
- stop_area | IDFM:497799 | TN_PA | 134
- stop_area | IDFM:497799 | source | FR::multimodalStopPlace:497799:FR1
- stop_area | IDFM:62851 | TN_PA | 523

_(durée : 0 s)_

## 2. Codes complémentaires (object_codes_extension.txt)

| Objet | Système | Nombre | Exemples |
|---|---|---|---|
| trip | external | 39830 | `IDFM:TN:SNCF:5e5e3d7f-aeda-48d8-90bf-b706d827…` → `5e5e3d7f-aeda-48d8-90bf-b706d827464e` ; `IDFM:TN:SNCF:fde578aa-518c-4a37-981a-98364c58…` → `fde578aa-518c-4a37-981a-98364c58b8bc` ; `IDFM:TN:SNCF:4020ed1e-32e8-41ef-8a1b-ab429e34…` → `4020ed1e-32e8-41ef-8a1b-ab429e34c4c2` |
| trip | source | 39830 | `IDFM:TN:SNCF:5e5e3d7f-aeda-48d8-90bf-b706d827…` → `SNCF:ServiceJourney:5e5e3d7f-aeda-48d8-9…` ; `IDFM:TN:SNCF:fde578aa-518c-4a37-981a-98364c58…` → `SNCF:ServiceJourney:fde578aa-518c-4a37-9…` ; `IDFM:TN:SNCF:4020ed1e-32e8-41ef-8a1b-ab429e34…` → `SNCF:ServiceJourney:4020ed1e-32e8-41ef-8…` |
| stop_point | netex_zder_quay | 22708 | `IDFM:monomodalStopPlace:58267` → `41021` ; `IDFM:monomodalStopPlace:58267` → `471827` ; `IDFM:monomodalStopPlace:58267` → `472632` |
| stop_point | netex_monomodal_stopplace | 3569 | `IDFM:monomodalStopPlace:58267` → `monomodalStopPlace:58267` ; `IDFM:monomodalStopPlace:58288` → `monomodalStopPlace:58288` ; `IDFM:monomodalStopPlace:58270` → `monomodalStopPlace:58270` |
| stop_point | source | 3568 | `IDFM:monomodalStopPlace:58267` → `FR::monomodalStopPlace:58267:FR1` ; `IDFM:monomodalStopPlace:58288` → `FR::monomodalStopPlace:58288:FR1` ; `IDFM:monomodalStopPlace:58270` → `FR::monomodalStopPlace:58270:FR1` |
| stop_area | source | 813 | `IDFM:497799` → `FR::multimodalStopPlace:497799:FR1` ; `IDFM:62851` → `FR::multimodalStopPlace:62851:FR1` ; `IDFM:61826` → `FR::multimodalStopPlace:61826:FR1` |
| stop_area | TN_PA | 788 | `IDFM:497799` → `134` ; `IDFM:62851` → `523` ; `IDFM:61826` → `343` |
| route | source | 34 | `IDFM:C01745` → `FR1:Line:C01745:` ; `IDFM:C01744` → `FR1:Line:C01744:` ; `IDFM:C01746` → `FR1:Line:C01746:` |
| route | Netex_PrivateCode | 33 | `IDFM:C01745` → `800871002` ; `IDFM:C01744` → `800872003` ; `IDFM:C01746` → `800873005` |
| route | IDFM_MAIL_ID | 23 | `IDFM:C01731` → `2` ; `IDFM:C01742` → `7` ; `IDFM:C01741` → `6` |
| route | IDFM_NTFS_ID | 23 | `IDFM:C01731` → `line:IDFM:C01731` ; `IDFM:C01742` → `line:IDFM:C01742` ; `IDFM:C01741` → `line:IDFM:C01741` |
| stop_point | netex_flexible_area | 9 | `IDFM:491792` → `FR::FlexibleArea:189160:FR1` ; `IDFM:491792` → `FR::FlexibleArea:189161:FR1` ; `IDFM:15834` → `FR::FlexibleArea:188727:FR1` |
| stop_point | netex_flexible_stop_place | 9 | `IDFM:491792` → `FR::FlexibleStopPlace:189160:FR1` ; `IDFM:491792` → `FR::FlexibleStopPlace:189161:FR1` ; `IDFM:15834` → `FR::FlexibleStopPlace:188727:FR1` |
| agency | source | 4 | `IDFM:71` → `FR1:Network:71:LOC` ; `IDFM:1046` → `FR1:Network:1046:LOC` ; `IDFM:93` → `FR1:Network:93:LOC` |
_(durée : 0 s)_

## 3. Arrêts (stops.txt)

Arrêts par type (location_type) : `0` × 3568, `1` × 813, `2` × 2549
- type `0` : stop_id=`IDFM:monomodalStopPlace:58267` · stop_name=`Les Boullereaux Champigny` · stop_lon=`2.511990843607618` · stop_lat=`48.82486398816196` · zone_id=`3` · location_type=`0` · parent_station=`IDFM:73098` · wheelchair_boarding=`1`
    - code « netex_monomodal_stopplace » : `monomodalStopPlace:58267`
    - code « netex_zder_quay » : `41021`, `471827`, `472632`
    - code « source » : `FR::monomodalStopPlace:58267:FR1`
- type `0` : stop_id=`IDFM:monomodalStopPlace:58288` · stop_name=`Les Yvris Noisy-le-Grand` · stop_lon=`2.5799804563719477` · stop_lat=`48.82311348135466` · zone_id=`4` · location_type=`0` · parent_station=`IDFM:73096` · wheelchair_boarding=`0`
    - code « netex_monomodal_stopplace » : `monomodalStopPlace:58288`
    - code « netex_zder_quay » : `41023`, `471169`, `472408`
    - code « source » : `FR::monomodalStopPlace:58288:FR1`
- type `1` : stop_id=`IDFM:497799` · stop_name=`Église / Trilport` · stop_lon=`2.9463412623122744` · stop_lat=`48.95773185477005` · location_type=`1` · wheelchair_boarding=`0`
    - code « TN_PA » : `134`
    - code « source » : `FR::multimodalStopPlace:497799:FR1`
- type `1` : stop_id=`IDFM:62851` · stop_name=`Bures-sur-Yvette` · stop_lon=`2.1638348158289875` · stop_lat=`48.69515916620117` · location_type=`1` · wheelchair_boarding=`0`
    - code « TN_PA » : `523`
    - code « source » : `FR::multimodalStopPlace:62851:FR1`
- type `2` : stop_id=`IDFM:StopPlaceEntrance:50148638` · stop_code=`1` · stop_name=`r. de la Gare` · stop_lon=`2.246414286977634` · stop_lat=`48.71765680984785` · location_type=`2` · parent_station=`IDFM:63175` · wheelchair_boarding=`0`
- type `2` : stop_id=`IDFM:StopPlaceEntrance:50148639` · stop_code=`2` · stop_name=`bd Bara` · stop_lon=`2.245885886927366` · stop_lat=`48.71753654037561` · location_type=`2` · parent_station=`IDFM:63175` · wheelchair_boarding=`0`
Formes du champ stop_code : `vide` × 4223, `9` × 2135, `A` × 234, `99` × 172, `9A` × 145, `AAA A9` × 10
_(durée : 0 s)_

## 4. Horaires, numéros et missions

Période du fichier : 20261220 → 20270121 ; trajets roulant entre le 2026-12-22 et le 2026-12-30 : 25523 ; lignes d'horaires de ces trajets : 403313.
Arrêts cités dans les horaires (forme de l'identifiant, type) : `IDFM:9` type `0` × 1349, `IDFM:monomodalStopPlace:9` type `0` × 471
- `IDFM:monomodalStopPlace:43238` : Gare Montparnasse ; gare parente `IDFM:71139` (Gare Montparnasse)
- `IDFM:monomodalStopPlace:43214` : Vanves - Malakoff ; gare parente `IDFM:70584` (Vanves - Malakoff)
- `IDFM:monomodalStopPlace:43111` : Clamart ; gare parente `IDFM:70505` (Clamart)

| Ligne | Formes des numéros (trip_short_name) | Formes des destinations (trip_headsign) |
|---|---|---|
| A · RER · type 2 | `AAAA99` × 2657 | `AAAA` × 2657 |
| B · RER · type 2 | `AAAA99` × 2318 | `AAAA` × 2318 |
| C · RER · type 2 | `999999` × 1392, `999999-999999` × 1265 | `AAAA` × 2656, `Aaaaa-Aaaaaaa aa Aaaaaaaa - Aaaaaaaa-aa-Aaaaaaaaaa` × 1 |
| C · RER · type 3 | `999999999` × 88, `99999999` × 16 | `Aaaa aa Aaaaaaa` × 34, `Aaaaa-Aaaaaa a'Éaaaaaa` × 34, `Aaaa a'Aaaaaaaaaa` × 15 |
| D · RER · type 2 | `999999-999999` × 1327, `999999` × 736 | `AAAA` × 2063 |
| D · RER · type 3 | `99999999` × 356 | `Aaaa aa Aaaaaaa-Aaaaaaaa Aaaa` × 133, `Aaaa aa Aaaaaaaaa - Aaaaaa` × 67, `Aaaa aa Aaaa - Aaa Aaaa` × 62 |
| E · RER · type 2 | `999999` × 2030 | `AAAA` × 2026, `Aaaaaaa` × 2, `Aaaaaaaa-Aa-Aaaaa` × 2 |
| H · Transilien · type 2 | `999999` × 2144 | `AAAA` × 2144 |
| H · Transilien · type 3 | `999999999` × 6 | `Aaaa aa Aaaaaaaaa - Aaaaaaaaa` × 3, `Aaaa aa Aaaaaaaaa` × 3 |
| J · Transilien · type 2 | `999999` × 2440 | `AAAA` × 2440 |
| J · Transilien · type 3 | `99999999` × 54 | `Aaaa Aaaaaèaa aa Aaaaaa-aa-Aaaaa - Aaaa 99` × 27, `Aaaa aaa Aaaaaaa (A9)` × 23, `Aaaa Aaaaa-Aaaaaa` × 4 |
| K · Transilien · type 2 | `999999` × 176 | `AAAA` × 176 |
| L · Île-de-France Mobilités · type 2 | `999999` × 2922 | `AAAA` × 2922 |
| N · Transilien · type 2 | `999999` × 1178 | `AAAA` × 1178 |
| P · Transilien · type 2 | `999999` × 1148 | `AAAA` × 1148 |
| R · Transilien · type 2 | `999999` × 627 | `AAAA` × 627 |
| R · Transilien · type 3 | `99999999` × 82 | `Aaaa aa Aaaaaaaaa Aaaa 99` × 24, `Aaaaa` × 22, `Aaaaaaaaa` × 12 |
| TER · TER · type 2 | `999999` × 1133, `99999` × 256, `9999` × 234 | `Aaaaaaaa` × 210, `Aaaa Aaaaa-Aaaaaa` × 195, `Aaaa Aaaaaaaaaaaa` × 169 |
| U · Transilien · type 2 | `999999` × 509 | `AAAA` × 509 |
| V · Transilien · type 2 | `999999` × 429 | `AAAA` × 429 |
_(durée : 2 s)_

## 5. Lien vers les codes UIC des gares

Arrêts cités dans les horaires : 1820 ; reliés à un code UIC : 0 ; sans code : 1820.
Chemin suivi : 
Longueur des codes trouvés : 
Exemples d'arrêts sans code : `IDFM:472572` (Melun), `IDFM:35831` (Gare Pompadour), `IDFM:472581` (Égly), `IDFM:471011` (Meudon Val Fleury), `IDFM:472220` (Ermont - Eaubonne), `IDFM:monomodalStopPlace:462394` (Gare du Nord)
Gares distinctes : 0 ; déjà dans gares.json du site (fichier actuel) : 0.

Gares témoins (code utilisé par l'appli pour le direct) :

- Châtelet-les-Halles 87758607 : absente
- Paris-Nord 87271007 : absente
- Cergy-le-Haut 87382655 : absente
- Marne-la-Vallée-Chessy 87111849 : absente
- Massy-Palaiseau 87758797 : absente
- Nanterre-Préfecture 87758029 : absente
- Juvisy 87545244 : absente
- Versailles-Chantiers 87393009 : absente
- Roissy-Aéroport-CDG 2-RER 87001479 : absente
- Paris-St-Lazare 87384008 : absente
- Paris-Gare-de-Lyon 87686006 : absente
- Paris-Est 87113001 : absente
_(durée : 0 s)_

## 6. Trains du jour par ligne, RER A et B

Trains du jour : 0.

**RER A** : 0 gares. Trains du jour par gare : 
Gares témoins : Saint-Germain-en-Laye ✗, Cergy ✗, Poissy ✗, Boissy ✗, Chessy ✗, Vincennes ✗, Nation ✗, Auber ✗, Défense ✗, Nanterre ✗

**RER B** : 0 gares. Trains du jour par gare : 
Gares témoins : Robinson ✗, Rémy ✗, Massy ✗, Denfert ✗, Luxembourg ✗, Châtelet ✗, Nord ✗, Aéroport ✗, Mitry ✗, Cité Universitaire ✗
_(durée : 0 s)_

## 7. Taille des fichiers (format actuel : une gare, 9 jours)

0 gares avec des trains ; passages du jour dans toutes les gares : 0.

| Gare | Code | Trains du jour | Fichier 9 jours, brut | compressé |
|---|---|---|---|---|

Tous les fichiers de gares : 0 fichiers, 0.0 Mo bruts, 0.0 Mo compressés.
Fichiers des trains (9 jours) : 0 fichiers, 0.0 Mo bruts, 0.0 Mo compressés.
_(durée : 0 s)_

## 8. Trains et gares en commun avec le fichier actuel (TER, Intercités, TGV)

Trains du jour dans le fichier actuel : 9880 numéros ; dans le fichier Transilien : 0 numéros.
Numéros présents dans les deux : 0 — même train (mêmes gares) : 0 ; train différent sous le même numéro : 0.
Gares présentes dans les deux fichiers : 0. Les plus chargées (passages du jour, fichier actuel / Transilien) :
_(durée : 3 s)_

## 9. Numéros comparés au direct (Train Nomade)


**Châtelet-les-Halles (87758607)** : clés de la réponse ['collecte_le', 'donnee_du', 'fenetre', 'jour', 'maintenant_s', 'nb_passages', 'noms', 'passages', 'perime_apres', 'source', 'source_url', 'uics', 'verifie_le'] ; 80 passages ; formes des numéros : `AAAA99` × 78, `999999-999999` × 2
- exemple : `{"n": "ZUMO91", "a": 81360, "d": 81360, "ra": 120, "rd": 180, "v": "2A", "p": 1, "pr": "suburbanRailway", "o": "87754994", "de": "87758094", "s": "87758607"}`
- exemple : `{"n": "ERTE15", "a": 81420, "d": 81480, "ra": 180, "rd": 180, "v": "2B", "p": 1, "pr": "suburbanRailway", "o": "87758797", "de": "87001479", "s": "87758607"}`
- exemple : `{"n": "PIED16", "a": 81480, "d": 81480, "ra": 180, "rd": 240, "v": "1B", "p": 1, "pr": "suburbanRailway", "o": "87001479", "de": "87758755", "s": "87758607"}`
- aucun train prévu à ce code dans le fichier Transilien

**Paris-Nord (87271007)** : clés de la réponse ['collecte_le', 'donnee_du', 'fenetre', 'jour', 'maintenant_s', 'nb_passages', 'noms', 'passages', 'perime_apres', 'source', 'source_url', 'uics', 'verifie_le'] ; 1 passages ; formes des numéros : `999999` × 1
- exemple : `{"n": "848537", "d": 82320, "v": "17", "p": 1, "pr": "regionalRail", "o": "87271007", "de": "87313874", "s": "87271007"}`
- aucun train prévu à ce code dans le fichier Transilien

**Cergy-le-Haut (87382655)** : clés de la réponse ['collecte_le', 'donnee_du', 'fenetre', 'jour', 'maintenant_s', 'nb_passages', 'noms', 'passages', 'perime_apres', 'source', 'source_url', 'uics', 'verifie_le'] ; 8 passages ; formes des numéros : `AAAA99` × 8
- exemple : `{"n": "NANI94", "d": 83040, "v": "4", "p": 1, "pr": "suburbanRailway", "o": "87382655", "de": "87758201", "s": "87382655"}`
- exemple : `{"n": "UZEL89", "a": 83700, "v": "2", "pr": "suburbanRailway", "o": "87758201", "de": "87382655", "s": "87382655"}`
- exemple : `{"n": "OPEN98", "d": 84840, "v": "2", "pr": "suburbanRailway", "o": "87382655", "de": "87758375", "s": "87382655"}`
- aucun train prévu à ce code dans le fichier Transilien

**Massy-Palaiseau (87758797)** : clés de la réponse ['collecte_le', 'donnee_du', 'fenetre', 'jour', 'maintenant_s', 'nb_passages', 'noms', 'passages', 'perime_apres', 'source', 'source_url', 'uics', 'verifie_le'] ; 38 passages ; formes des numéros : `AAAA99` × 37, `AAAA99/9` × 1
- exemple : `{"n": "ETOU25", "d": 81660, "v": "B", "p": 1, "pr": "suburbanRailway", "o": "87758797", "de": "87001479", "s": "87758797"}`
- exemple : `{"n": "ENNE29", "a": 82560, "d": 82620, "v": "2", "p": 1, "x": 1, "an": 1, "pr": "suburbanRailway", "o": "87758896", "de": "87001479", "s": "87758797"}`
- exemple : `{"n": "PIED10", "a": 82020, "d": 82080, "ra": 720, "rd": 60, "v": "1", "p": 1, "x": 1, "pr": "suburbanRailway", "o": "87001479", "de": "87758896", "s": "87758797"}`
- aucun train prévu à ce code dans le fichier Transilien
_(durée : 2 s)_
