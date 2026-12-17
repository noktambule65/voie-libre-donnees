# Mesure des flux SNCF — 17/12/2026 21:01 (heure de Paris)


## 1. Horaires prévus (GTFS) — Export_OpenData_SNCF_GTFS_NewTripId.zip

- Téléchargé : 4 723 Ko en 1.5 s
  - stops.txt : 699 Ko
  - agency.txt : 1 Ko
  - routes.txt : 63 Ko
  - trips.txt : 7 532 Ko
  - stop_times.txt : 60 086 Ko
  - calendar_dates.txt : 6 978 Ko
  - transfers.txt : 0 Ko
  - feed_info.txt : 0 Ko
- 8477 arrêts, 44780 circulations (trips)
- Colonnes de trips.txt : route_id, service_id, trip_id, trip_headsign, direction_id, block_id, shape_id
- Exemple de trip : `{"route_id": "FR:Line::85d3579c-996b-4671-89af-839855ede78a:", "service_id": "000001", "trip_id": "OCESN105241F1187_F:NAV:FR:Line::85d3579c-996b-4671-89af-839855ede78a::87571000:87571240:2:1959:20270430", "trip_headsign": "105241", "direction_id": "0", "block_id": "1", "shape_id": ""}`
- Exemple d'arrêt : `{"stop_id": "StopArea:OCE71043075", "stop_name": "FIGUERES-VILAFANT", "stop_desc": "", "stop_lat": "42.26458100", "stop_lon": "2.943028000", "zone_id": "", "stop_url": "", "location_type": "1", "parent_station": ""}`
- Début de calendar_dates.txt : `service_id,date,exception_type | 000001,20261221,1 | 000001,20261222,1`
- calendar_dates : 396993 lignes, dates de 20261216 à 20270531, types {'1': 396993}, aujourd'hui 2672 lignes
- Services actifs aujourd'hui (20261217) : 2672
- stop_times.txt : 380600 lignes lues ; mémoire max du programme : 68 Mo

**Train 872737 aujourd'hui** : Toulouse Matabiau 17:35 → Saint-Agne 17:41 → Muret 17:51 → Boussens 18:17 → Saint-Gaudens 18:31 → Montréjeau - Gourdan-Polignan 18:42 → Lannemezan 18:54 → Capvern 19:00 → Tournay 19:10 → Tarbes 19:22 → Lourdes 19:38 → Coarraze - Nay 19:55 → Pau 20:07
  (code d'arrêt exemple : `StopPoint:OCETrain TER-87611004`)

**Train 872740 aujourd'hui** : Pau 18:59 → Coarraze - Nay 19:11 → Lourdes 19:28 → Tarbes 19:44 → Tournay 19:56 → Capvern 20:06 → Lannemezan 20:12 → Montréjeau - Gourdan-Polignan 20:24 → Saint-Gaudens 20:33 → Boussens 20:47 → Muret 21:12 → Saint-Agne 21:24 → Toulouse Matabiau 21:29
  (code d'arrêt exemple : `StopPoint:OCETrain TER-87672006`)

**Train 872739 aujourd'hui** : Toulouse Matabiau 19:31 → Saint-Agne 19:37 → Muret 19:47 → Carbonne 19:59 → Cazères 20:09 → Boussens 20:17 → Saint-Gaudens 20:31 → Montréjeau - Gourdan-Polignan 20:42 → Lannemezan 20:54 → Tournay 21:08 → Tarbes 21:20 → Lourdes 21:36 → Coarraze - Nay 21:53 → Pau 22:05
  (code d'arrêt exemple : `StopPoint:OCETrain TER-87611004`)

**Train 14141 aujourd'hui** : Toulouse Matabiau 09:34 → Montréjeau - Gourdan-Polignan 10:32 → Tarbes 11:08 → Lourdes 11:26 → Pau 11:54 → Orthez 12:17 → Bayonne 12:59
  (code d'arrêt exemple : `StopPoint:OCEINTERCITES-87611004`)

**Train 8580 aujourd'hui** : Tarbes 10:33 → Lourdes 10:57 → Pau 11:26 → Dax 12:23 → Bordeaux Saint-Jean 13:46 → Paris Montparnasse Hall 1 - 2 15:49
  (code d'arrêt exemple : `StopPoint:OCETGV INOUI-87671008`)

**Tarbes aujourd'hui** : 46 passages prévus. Premiers : 05:45 872700, 06:12 867003, 06:30 8560, 06:43 872730, 07:42 872704, 08:19 867240, 08:19 872731, 08:58 14140, 09:20 872733, 09:46 872706, 10:19 872701, 10:33 8580

## 1. Horaires prévus (GTFS) — export-opendata-sncf-gtfs.zip

- Téléchargé : 4 630 Ko en 1.4 s
  - trips.txt : 7 000 Ko
  - routes.txt : 69 Ko
  - calendar_dates.txt : 7 171 Ko
  - transfers.txt : 0 Ko
  - stop_times.txt : 56 581 Ko
  - agency.txt : 0 Ko
  - feed_info.txt : 0 Ko
  - stops.txt : 716 Ko
- 8867 arrêts, 41818 circulations (trips)
- Colonnes de trips.txt : route_id, service_id, trip_id, trip_headsign, direction_id, block_id, shape_id
- Exemple de trip : `{"route_id": "FR:Line::B10C45A0-C32C-4232-85F2-4BB81B810084:", "service_id": "000001", "trip_id": "OCESN117756F1187_F:TER:FR:Line::B10C45A0-C32C-4232-85F2-4BB81B810084::87723197:87713040:10:1112:20260523", "trip_headsign": "117756", "direction_id": "1", "block_id": "1", "shape_id": ""}`
- Exemple d'arrêt : `{"stop_id": "StopArea:OCE71043075", "stop_name": "FIGUERES-VILAFANT", "stop_desc": "", "stop_lat": "42.2645810", "stop_lon": "2.94302800", "zone_id": "", "stop_url": "", "location_type": "1", "parent_station": ""}`
- Début de calendar_dates.txt : `service_id,date,exception_type | 000001,20260501,1 | 000001,20260508,1`
- calendar_dates : 407926 lignes, dates de 20251229 à 20260630, types {'1': 407926}, aujourd'hui 0 lignes
- Services actifs aujourd'hui (20261217) : 0
- stop_times.txt : 359138 lignes lues ; mémoire max du programme : 68 Mo

**Train 872737 aujourd'hui** : absent des horaires du jour

**Train 872740 aujourd'hui** : absent des horaires du jour

**Train 872739 aujourd'hui** : absent des horaires du jour

**Train 14141 aujourd'hui** : absent des horaires du jour

**Train 8580 aujourd'hui** : absent des horaires du jour

**Tarbes aujourd'hui** : 0 passages prévus. Premiers : 

Mémoire max du programme : 68 Mo
