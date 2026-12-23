# Horaires Transilien (RER et Transilien) : mesure n° 3

Mesuré le 2026-12-23 23:13 (heure de Paris), sans rien publier. Jour étudié : 2026-12-23.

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

## 5. Table de transcodification de la SNCF

620 Ko, 4002 lignes, séparateur « ; ». Colonnes : Transporteur Nom | PA ID | UIC8 | UIC7 | PR ID | ZDE ID | ZDE Libelle | ZDE Type | ZDE Mode | __ZDEp_ID | ZDEp Nom | ZDEp Mode | __ZDEr_ID | ZDEr Nom | ZDEr Mode | __ZDLr_ID | ZDLr Nom | __LDA_ID | ZDE_ASSOCIEE
- SNCF | 306 | 87116285 | 8711628 | PR/0087-116285-00 | 6538 | MOUROUX | BUS | BUS | 50120952 | Mouroux | BUS | 486935 | Mouroux | bus | 486936 | Mouroux | 486944 | N.D
- SNCF | 51 | 87164780 | 8716478 | PR/0087-164780-00 | 6404 | STADE DE FRANCE SAINT DENIS | BUS | BUS | 50116930 | Stade de France Saint-Denis | BUS | 486176 | Stade de France Saint-Denis | bus | 473576 | Stade de France Saint-Denis | 72206 | N.D
- SNCF | 286 | 87382481 | 8738248 | PR/0087-382481-BV | 2107 | 1 | VOIE | TRAIN | 50116321 | Saint-Nom-la-Bret�che - For�t de M… | RAIL | 472894 | Saint-Nom-la-Bret�che For�t de Mar… | rail | 47954 | Saint-Nom-la-Bret�che For�t de Mar… | 64382 | 2104
- SNCF | 65 | 87337980 | 8733798 | PR/0087-337980-00 | 466 | 1 | VOIE | TRAIN | 50116280 | Saint-Ouen-l'Aum�ne Liesse | RAIL | 473006 | Saint-Ouen-l'Aum�ne Liesse | rail | 43150 | Saint-Ouen-l'Aum�ne Liesse | 66659 | 467
- SNCF | 42 | 87545145 | 8754514 | PR/0087-545145-00 | 274 | 1B | VOIE | TRAIN | 50117506 | �tr�chy | RAIL | 471701 | �tr�chy | rail | 43081 | �tr�chy | 59678 | 273
- SNCF | 391 | 87546291 | 8754629 | PR/0087-546291-00 | 2767 | 1 | VOIE | TRAIN | 50117561 | Rungis la Fraternelle | RAIL | 471741 | Rungis la Fraternelle | rail | 44787 | Rungis la Fraternelle | 69633 | 2764
Identifiants reliés à un code UIC : 8518 (colonnes utilisées : __ZDEp_ID × 3229, __ZDEr_ID × 3229, __ZDLr_ID × 3221, __LDA_ID × 3221, PR ID × 2737, ZDE ID × 2043).
    - Nation : SNCF | 484 | 87758102 | 8775810 | PR/0087-758102-00 | 6808 | 1 | VOIE | TRAIN | 50121193 | Nation | RAIL | 473920 | Nation | rail | 473875 | Nation | 71673 | 6809
    - Nation : RATP | 322 | 87271536 | 8727153 | PR/0087-271536-00 | 2338 | 1 | N.D. | METRO | 50026630 | Nation | METRO | 463067 | Nation | metro | 462358 | Nation | 71673 | 2340
    - Robinson : RATP | 16 | 87113001 | 8711300 | PR/0087-113001-00 | 98 | 28 | VOIE | TRAIN | 50159076 | Robinson | RAIL | 474026 | Robinson | rail | 43186 | Robinson | 427230 | 85
    - Robinson : RATP | 16 | 87113001 | 8711300 | PR/0087-113001-00 | 124 | 20 | VOIE | TRAIN | 50159077 | Robinson | RAIL | 474025 | Robinson | rail | 43186 | Robinson | 427230 | 94
    - Germain-en-Laye : SNCF | 476 | 87758094 | 8775809 | PR/0087-758094-00 | 6867 | 2 | VOIE | TRAIN | 50121226 | Saint-Germain-en-Laye | RAIL | 474017 | Saint-Germain-en-Laye | rail | 43198 | Saint-Germain-en-Laye | 64589 | 6868
    - Germain-en-Laye : RATP | 476 | 87758094 | 8775809 | PR/0087-758094-00 | 4 | 2 | VOIE | TRAIN | 50159085 | Saint-Germain-en-Laye | RAIL | 474017 | Saint-Germain-en-Laye | rail | 43198 | Saint-Germain-en-Laye | 64589 | N.D
    - Gare du Nord : SNCF | 63 | 87271007 | 8727100 | PR/0087-271007-BV | 430 | 6 | VOIE | TRAIN | 50117848 | Paris Gare du Nord | RAIL | 471482 | Paris Gare du Nord | rail | 462394 | Gare du Nord | 71410 | 409
    - Gare du Nord : SNCF | 63 | 87271031 | 8727103 | PR/0087-271031-00 | 421 | 30 | VOIE | TRAIN | 50117607 | Paris Gare du Nord | RAIL | 471796 | Paris Gare du Nord | rail | 462394 | Gare du Nord | 71410 | 415
    - Auber : SNCF | 483 | 87758599 | 8775859 | PR/0087-758599-00 | 6630 | 1 | VOIE | TRAIN | 50121095 | Auber | RAIL | 473925 | Auber | rail | 45873 | Auber | 478926 | 6631
    - Auber : SNCF | 483 | 87758599 | 8775859 | PR/0087-758599-00 | 6632 | 2 | VOIE | TRAIN | 50121096 | Auber | RAIL | 473924 | Auber | rail | 45873 | Auber | 478926 | 6633
_(durée : 2 s)_

## 6. Lien vers les codes UIC des gares

Arrêts cités dans les horaires : 1820 ; reliés à un code UIC : 1820 ; sans code : 0.
Chemin suivi : arrêt par table de transcodification × 1820
Longueur des codes trouvés : 7 chiffres × 129, 8 chiffres × 1691 ; codes à 7 chiffres : non complétés 112, complétés 17
Gares distinctes : 601 ; déjà dans gares.json du site (fichier actuel) : 67.

Gares témoins (code utilisé par l'appli pour le direct) :

- Châtelet-les-Halles 87758607 : présente, « Châtelet - Les Halles » ; codes voisins par le nom : 87758607 (Châtelet - Les Halles)
- Paris-Nord 87271007 : présente, « Gare du Nord » ; codes voisins par le nom : 87271007 (Gare du Nord), 87271023 (Gare du Nord), 87271031 (Gare du Nord)
- Cergy-le-Haut 87382655 : présente, « Cergy le Haut » ; codes voisins par le nom : 87382655 (Cergy le Haut)
- Marne-la-Vallée-Chessy 87111849 : absente ; codes voisins par le nom : 87754994 (Marne-la-Vallée - Chessy)
- Massy-Palaiseau 87758797 : présente, « Massy - Palaiseau » ; codes voisins par le nom : 87393579 (Massy - Palaiseau), 87545228 (Palaiseau - Villebon), 87758797 (Massy - Palaiseau), 87758805 (Palaiseau)
- Nanterre-Préfecture 87758029 : présente, « Nanterre - Préfecture » ; codes voisins par le nom : 7:8738190 (Cergy Préfecture), 87381905 (Cergy Préfecture), 87758029 (Nanterre - Préfecture)
- Juvisy 87545244 : présente, « Juvisy » ; codes voisins par le nom : 87545244 (Juvisy)
- Versailles-Chantiers 87393009 : présente, « Versailles Chantiers » ; codes voisins par le nom : 87276113 (Chantilly - Gouvieux), 87381475 (Chanteloup-les-Vignes), 87393009 (Versailles Chantiers)
- Roissy-Aéroport-CDG 2-RER 87001479 : présente, « Aéroport CDG (Terminal 2) - TGV »
- Paris-St-Lazare 87384008 : présente, « Gare Saint-Lazare » ; codes voisins par le nom : 7:8728189 (Haussmann Saint-Lazare), 87281899 (Haussmann Saint-Lazare), 87384008 (Gare Saint-Lazare)
- Paris-Gare-de-Lyon 87686006 : présente, « Gare de Lyon » ; codes voisins par le nom : 87588202 (Gare de Lyon), 87686006 (Gare de Lyon), 87686030 (Gare de Lyon), 87758581 (Gare de Lyon)
- Paris-Est 87113001 : présente, « Fontenay-aux-Roses » ; codes voisins par le nom : 7:8716479 (La Plaine Stade de France), 87116293 (Vaires - Torcy), 87164798 (La Plaine Stade de France), 87271163 (Pierrefitte - Stains)
_(durée : 0 s)_

## 7. Trains du jour par ligne, RER A et B

Trains du jour : 5296.
- RER A : 636 trains, 57 gares
- RER B : 549 trains, 53 gares
- Ligne L : 538 trains, 37 gares
- RER C : 491 trains, 76 gares
- Ligne H : 486 trains, 51 gares
- RER D : 455 trains, 62 gares
- Ligne J : 450 trains, 55 gares
- RER E : 396 trains, 25 gares
- TER : 347 trains, 57 gares
- Ligne N : 232 trains, 35 gares
- Ligne P : 223 trains, 32 gares
- Ligne R : 122 trains, 24 gares
- Ligne V : 103 trains, 7 gares
- Ligne U : 99 trains, 11 gares
- Car RER D : 81 trains, 41 gares
- Ligne K : 35 trains, 10 gares
- Car RER C : 22 trains, 29 gares
- Car Ligne R : 19 trains, 17 gares
- Car Ligne J : 12 trains, 26 gares

**RER A** : 57 gares. Trains du jour par gare : Achères Grand Cormier 92, Achères Ville 132, Auber 635, Boissy-Saint-Léger 261, Boissy-Saint-Léger 1, Bry-sur-Marne 322, Bussy-Saint-Georges 116, Cergy Préfecture 132, Cergy Saint-Christophe 132, Cergy le Haut 132, Champigny 262, Charles de Gaulle - Étoile 635, Chatou - Croissy 132, Chatou - Croissy 281, Châtelet - Les Halles 635, Conflans Fin d'Oise 132, Fontenay-aux-Roses 243, Fontenay-sous-Bois 262, Gare de Lyon 318, Gare de Lyon 317, Garges - Sarcelles 131, Houilles - Carrières-sur-Seine 224, Joinville-le-Pont 131, La Défense 635, La Varenne - Chennevières 262, Le Parc de Saint-Maur 262, Le Vésinet - Centre 133, Le Vésinet - Le Pecq 246, Lognes 159, Lognes 162, Maisons-Laffitte 224, Marne-la-Vallée - Chessy 125, Meudon Val Fleury 131, Nanterre - Préfecture 506, Nanterre - Ville 159, Nanterre Université 308, Nation 635, Nemours - Saint-Pierre 64, Neuilly-Plaisance 373, Neuville - Université 132, Nogent-sur-Marne 262, Noisiel 324, Noisy - Champs 373, Noisy-le-Grand - Mont d'Est 373, Poissy 92, Rueil-Malmaison 717, Rueil-Malmaison 283, Saint-Germain-en-Laye 86, Saint-Martin d'Étampes 79, Saint-Maur - Créteil 261, Saint-Maur - Créteil 1, Sartrouville 224, Sucy - Bonneuil 262, Torcy 373, Val d'Europe 249, Vincennes 317, Vosves 18
Gares témoins : Saint-Germain-en-Laye ✓, Cergy ✓, Poissy ✓, Boissy ✓, Chessy ✓, Vincennes ✓, Nation ✓, Auber ✓, Défense ✓, Nanterre ✓

**RER B** : 53 gares. Trains du jour par gare : Antony 356, Arcueil - Cachan 418, Aulnay-sous-Bois 521, Aéroport CDG (Terminal 2) - TGV 302, Aéroport CDG 1 (Terminal 3) 308, Bagneux 418, Bourg-la-Reine 522, Bures-sur-Yvette 95, Châtelet - Les Halles 540, Cité Universitaire 185, Courcelle-sur-Yvette 95, Denfert-Rochereau 538, Drancy 443, Fontaine Michalon 116, Fontenay-aux-Roses 1006, Fontenay-aux-Roses 84, Gare du Nord 520, Gare du Nord 1, Gentilly 152, Gif-Sur-Yvette 18, Gif-Sur-Yvette 77, La Courneuve - Aubervilliers 443, La Croix de Berny 356, La Hacquinière 95, La Plaine Stade de France 443, Laplace 429, Le Blanc-Mesnil 443, Le Bourget 443, Le Guichet 146, Les Baconnets 156, Lozère 5, Luxembourg 537, Massy - Palaiseau 240, Massy - Verrières 105, Mitry - Claye 196, Moret - Veneux-les-Sablons 187, Orsay - Ville 61, Orsay - Ville 86, Palaiseau 131, Palaiseau - Villebon 148, Palaiseau - Villebon 83, Parc de Sceaux 135, Parc des Expositions 230, Port Royal 350, Robinson 81, Saint-Michel Notre-Dame 350, Saint-Rémy-lès-Chevreuse 95, Sceaux 166, Sevran - Beaudottes 230, Sevran - Livry 196, Vert Galant 196, Villeparisis - Mitry-le-Neuf 196, Villepinte 230
Gares témoins : Robinson ✓, Rémy ✓, Massy ✓, Denfert ✓, Luxembourg ✓, Châtelet ✓, Nord ✓, Aéroport ✓, Mitry ✓, Cité Universitaire ✓
_(durée : 0 s)_

## 8. Taille des fichiers (format actuel : une gare, 9 jours)

601 gares avec des trains ; passages du jour dans toutes les gares : 84726.

| Gare | Code | Trains du jour | Fichier 9 jours, brut | compressé |
|---|---|---|---|---|
| Châtelet - Les Halles | 87758607 | 1481 | 577 Ko | 101.1 Ko |
| Fontenay-aux-Roses | 87113001 | 1473 | 616 Ko | 88.6 Ko |
| Gare Saint-Lazare | 87384008 | 1071 | 445 Ko | 61.0 Ko |
| Gare du Nord | 87271023 | 826 | 137 Ko | 25.9 Ko |
| La Défense | 87758011 | 758 | 489 Ko | 75.8 Ko |
| Rueil-Malmaison | 87988709 | 717 | 390 Ko | 55.1 Ko |
| Saint-Denis | 87271015 | 662 | 114 Ko | 18.7 Ko |
| Juvisy | 87545244 | 644 | 258 Ko | 30.1 Ko |
| Auber | 87758599 | 635 | 236 Ko | 27.4 Ko |
| Nation | 87758102 | 635 | 236 Ko | 26.6 Ko |
| Charles de Gaulle - Étoile | 87758003 | 635 | 236 Ko | 26.4 Ko |
| Versailles Chantiers | 87393009 | 593 | 263 Ko | 24.3 Ko |
| Asnières-sur-Seine | 87381137 | 584 | 269 Ko | 23.2 Ko |
| Aulnay-sous-Bois | 87271411 | 545 | 220 Ko | 19.2 Ko |
| Denfert-Rochereau | 87758631 | 538 | 215 Ko | 19.3 Ko |

Tous les fichiers de gares : 601 fichiers, 36.3 Mo bruts, 2.8 Mo compressés.
Fichiers des trains (9 jours) : 1541 fichiers, 16.3 Mo bruts, 3.0 Mo compressés ; numéros non numériques ignorés : {'AAAA99': 4975}.
_(durée : 2 s)_

## 9. Trains et gares en commun avec le fichier actuel (TER, Intercités, TGV)

Trains du jour dans le fichier actuel : 9880 numéros ; dans le fichier Transilien : 5868 numéros.
Numéros présents dans les deux : 347 — même train (mêmes gares) : 347 (TER TER × 347) ; train différent sous le même numéro : 0.
Gares présentes dans les deux fichiers : 62. Les plus chargées (passages du jour, fichier actuel / Transilien) :
- Fontenay-aux-Roses (87113001) : 165 / 1473
- Gare Saint-Lazare (87384008) : 129 / 1071
- Juvisy (87545244) : 12 / 644
- Versailles Chantiers (87393009) : 70 / 593
- Gare du Nord (87271007) : 245 / 533
- Gare de Lyon (87686006) : 202 / 317
- Gare Montparnasse (87391003) : 266 / 301
- Saint-Quentin en Yvelines - Montigny-le-Bretonneux (87393843) : 1 / 292
- Mantes-la-Jolie (87381509) : 60 / 256
- Persan - Beaumont (87276469) : 30 / 206
- Massy - Palaiseau (87393579) : 9 / 167
- Rambouillet (87393314) : 55 / 146
_(durée : 3 s)_

## 10. Numéros comparés au direct (Train Nomade)


**Châtelet-les-Halles (87758607)** : clés de la réponse ['collecte_le', 'donnee_du', 'fenetre', 'jour', 'maintenant_s', 'nb_passages', 'noms', 'passages', 'perime_apres', 'source', 'source_url', 'uics', 'verifie_le'] ; 78 passages ; formes des numéros : `AAAA99` × 76, `999999-999999` × 2
- exemple : `{"n": "PIED16", "a": 81480, "d": 81480, "ra": 180, "rd": 240, "v": "1B", "p": 1, "pr": "suburbanRailway", "o": "87001479", "de": "87758755", "s": "87758607"}`
- exemple : `{"n": "KANE18", "a": 81660, "d": 81660, "rd": 60, "v": "1B", "p": 1, "x": 1, "an": 1, "pr": "suburbanRailway", "o": "87001479", "de": "87758797", "s": "87758607"}`
- exemple : `{"n": "QIKI86", "a": 81660, "d": 81720, "ra": 60, "rd": 120, "v": "1A", "p": 1, "pr": "suburbanRailway", "o": "87758094", "de": "87754994", "s": "87758607"}`
- uics : `["87758607"]`
- noms : `{"87001479": "Aéroport - Charles-de-Gaulle 2 RER", "87271528": "Mitry - Claye", "87276006": "Creil", "87276246": "Goussainville", "87382655": "Cergy le Haut", "87386573": "Poissy", "87681007": "Corbeil-Essonnes", "87754994": "Marne la Vallée - Chessy", "87758011": "La Grande Arche de la Défense", "87758029": "Nanterre Préfecture - RER", "87758052": "Rueil-Malmaison - RER", "87758094": "Saint-Germain-en-Laye", "87758201": "Boissy-Saint-Léger", "87758375": "Torcy", "87758607": "Châtelet les Halles", "87758631": "Denfert Rochereau", "87758722": "Robinson", "87758755": "Antony", "87758797": "Massy - Palaiseau", "87758896": "Saint-Rémy-lès-Chevreuse"}`
- source : `"SNCF, SIRI Lite estimated timetable (transport.data.gouv.fr, ODbL)"`
- source_url : `"https://transport.data.gouv.fr/datasets/horaires-sncf"`
- fenetre : `{"de": 81720, "a": 94320}`
- jour : `"2026-12-23"`
- rapprochements (passage du direct ↔ train prévu à ±90 s) : fin du numéro = fin du numéro de train × 69, même numéro × 68, 4 premières lettres = mission × 68, aucun rapprochement × 9
    - `PIED16` à 22:38 → ERTE15 / ERTE (B) à 22:38, PIED16 / PIED (B) à 22:38
    - `KANE18` à 22:41 → QIKI86 / QIKI (A) à 22:42, ETOU17 / ETOU (B) à 22:41, 155900-155901 / ROPO (D) à 22:40
    - `QIKI86` à 22:42 → QIKI86 / QIKI (A) à 22:42, ETOU17 / ETOU (B) à 22:41, KANE18 / KANE (B) à 22:41
    - `TAXE91` à 22:44 → BERO77 / BERO (A) à 22:44
    - `ILTA19` à 22:47 → ILTA19 / ILTA (B) à 22:47, SOLE20 / SOLE (B) à 22:47, 127500-127501 / FOPA (D) à 22:48
    - `SOLE20` à 22:47 → ILTA19 / ILTA (B) à 22:47, SOLE20 / SOLE (B) à 22:47, 127500-127501 / FOPA (D) à 22:48
    - `127500-127501` à 22:48 → ILTA19 / ILTA (B) à 22:47, SOLE20 / SOLE (B) à 22:47, 127500-127501 / FOPA (D) à 22:48
    - `NANI86` à 22:50 → NANI86 / NANI (A) à 22:50, ZUMO93 / ZUMO (A) à 22:51

**Paris-Nord (87271007)** : clés de la réponse ['collecte_le', 'donnee_du', 'fenetre', 'jour', 'maintenant_s', 'nb_passages', 'noms', 'passages', 'perime_apres', 'source', 'source_url', 'uics', 'verifie_le'] ; 1 passages ; formes des numéros : `999999` × 1
- exemple : `{"n": "848537", "d": 82320, "v": "17", "p": 1, "pr": "regionalRail", "o": "87271007", "de": "87313874", "s": "87271007"}`
- uics : `["87271007"]`
- noms : `{"87271007": "Paris Nord", "87313874": "Amiens"}`
- source : `"SNCF, SIRI Lite estimated timetable (transport.data.gouv.fr, ODbL)"`
- source_url : `"https://transport.data.gouv.fr/datasets/horaires-sncf"`
- fenetre : `{"de": 81720, "a": 94320}`
- jour : `"2026-12-23"`
- rapprochements (passage du direct ↔ train prévu à ±90 s) : aucun train prévu à ±90 s × 1
    - `848537` à 22:52 → rien

**Cergy-le-Haut (87382655)** : clés de la réponse ['collecte_le', 'donnee_du', 'fenetre', 'jour', 'maintenant_s', 'nb_passages', 'noms', 'passages', 'perime_apres', 'source', 'source_url', 'uics', 'verifie_le'] ; 8 passages ; formes des numéros : `AAAA99` × 8
- exemple : `{"n": "NANI94", "d": 83040, "v": "4", "p": 1, "pr": "suburbanRailway", "o": "87382655", "de": "87758201", "s": "87382655"}`
- exemple : `{"n": "UZEL89", "a": 83700, "v": "2", "pr": "suburbanRailway", "o": "87758201", "de": "87382655", "s": "87382655"}`
- exemple : `{"n": "OPEN98", "d": 84840, "v": "2", "pr": "suburbanRailway", "o": "87382655", "de": "87758375", "s": "87382655"}`
- uics : `["87382655"]`
- noms : `{"87382655": "Cergy le Haut", "87758201": "Boissy-Saint-Léger", "87758375": "Torcy"}`
- source : `"SNCF, SIRI Lite estimated timetable (transport.data.gouv.fr, ODbL)"`
- source_url : `"https://transport.data.gouv.fr/datasets/horaires-sncf"`
- fenetre : `{"de": 81720, "a": 94320}`
- jour : `"2026-12-23"`
- rapprochements (passage du direct ↔ train prévu à ±90 s) : fin du numéro = fin du numéro de train × 8, même numéro × 8, 4 premières lettres = mission × 8
    - `NANI94` à 23:04 → NANI94 / NANI (A) à 23:04
    - `UZEL89` à 23:15 → UZEL89 / UZEL (A) à 23:15
    - `OPEN98` à 23:34 → OPEN98 / OPEN (A) à 23:34
    - `UZEL93` à 23:45 → UZEL93 / UZEL (A) à 23:45
    - `OPUS50` à 00:04 → OPUS50 / OPUS (A) à 00:04
    - `UZEL97` à 00:15 → UZEL97 / UZEL (A) à 00:15
    - `UZEL99` à 00:45 → UZEL99 / UZEL (A) à 00:45
    - `UBAL03` à 01:11 → UBAL03 / UBAL (A) à 01:11

**Massy-Palaiseau (87758797)** : clés de la réponse ['collecte_le', 'donnee_du', 'fenetre', 'jour', 'maintenant_s', 'nb_passages', 'noms', 'passages', 'perime_apres', 'source', 'source_url', 'uics', 'verifie_le'] ; 37 passages ; formes des numéros : `AAAA99` × 36, `AAAA99/9` × 1
- exemple : `{"n": "ENNE29", "a": 82560, "d": 82620, "v": "2", "p": 1, "x": 1, "an": 1, "pr": "suburbanRailway", "o": "87758896", "de": "87001479", "s": "87758797"}`
- exemple : `{"n": "PIED10", "a": 82020, "d": 82080, "ra": 720, "rd": 60, "v": "1", "p": 1, "x": 1, "pr": "suburbanRailway", "o": "87001479", "de": "87758896", "s": "87758797"}`
- exemple : `{"n": "PIED16", "a": 82920, "d": 82980, "rd": 60, "v": "1", "p": 1, "x": 1, "pr": "suburbanRailway", "o": "87001479", "de": "87758755", "s": "87758797"}`
- uics : `["87758797"]`
- noms : `{"87001479": "Aéroport - Charles-de-Gaulle 2 RER", "87271486": "Parc des Expositions", "87271528": "Mitry - Claye", "87758755": "Antony", "87758797": "Massy - Palaiseau", "87758839": "Le Guichet", "87758896": "Saint-Rémy-lès-Chevreuse"}`
- source : `"SNCF, SIRI Lite estimated timetable (transport.data.gouv.fr, ODbL)"`
- source_url : `"https://transport.data.gouv.fr/datasets/horaires-sncf"`
- fenetre : `{"de": 81720, "a": 94320}`
- jour : `"2026-12-23"`
- rapprochements (passage du direct ↔ train prévu à ±90 s) : aucun train prévu à ±90 s × 30, fin du numéro = fin du numéro de train × 7, même numéro × 7, 4 premières lettres = mission × 7
    - `ENNE29` à 22:57 → ENNE29 / ENNE (B) à 22:57
    - `PIED10` à 22:48 → rien
    - `PIED16` à 23:03 → rien
    - `ETOU33` à 23:11 → ETOU33 / ETOU (B) à 23:11
    - `KANE12` à 22:59 → rien
    - `KANE18` à 23:14 → rien
    - `POIN22` à 23:23 → rien
    - `ENNE37` à 23:27 → ENNE37 / ENNE (B) à 23:27
_(durée : 2 s)_
