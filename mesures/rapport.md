# Mesure des flux SNCF — 17/12/2026 20:59 (heure de Paris)


## 2. Voies en temps réel (SIRI ET Lite, bêta)

- Téléchargé : 12 038 Ko transférés (compression : aucune), 12 038 Ko une fois décompressé, en 2.5 s ; type : text/xml; charset=UTF-8
- Pas du JSON (Expecting value: line 1 column 1 (char 0)) ; début : `b'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Siri xmlns="http://www.siri.org.uk/siri" xmlns:acsb="http://www.ifopt.org.uk/acsb" xmlns:ifopt="http://www.ifopt.org.uk/ifopt" xmlns:datex="http://datex2.eu/schema/2_0RC1/2_0" xmlns:xs="http://www.w3.org/2001/XMLSchema" xmlns:xsi="http://www.w3'`

## 3. Retards (GTFS-RT Trip Updates)

- Téléchargé : 125 Ko transférés, 660 Ko décompressés, en 1.0 s ; type : application/x-protobuf; charset=UTF-8
## 1. Horaires prévus (GTFS)

- Téléchargé : 4 630 Ko en 1.6 s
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
- Services actifs aujourd'hui (20261217) : 0
- stop_times.txt : 359138 lignes lues ; mémoire max du programme : 64 Mo

**Train 872737 aujourd'hui** : absent des horaires du jour

**Train 872740 aujourd'hui** : absent des horaires du jour

**Train 872739 aujourd'hui** : absent des horaires du jour

**Train 14141 aujourd'hui** : absent des horaires du jour

**Train 8580 aujourd'hui** : absent des horaires du jour

**Tarbes aujourd'hui** : 0 passages prévus. Premiers : 

Mémoire max du programme : 64 Mo
