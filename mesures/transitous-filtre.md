# Essai du filtre « trains seulement » — 18/12/2026 23:23

## Toulouse-Matabiau, arrivées, filtre RAIL (comprend le métro)

Paramètres : n=8, mode=RAIL, arriveBy=true
Réponse : 101.1 Ko, 8 passages
- 18/12 22:58 A (SUBWAY, Tisséo) de Basso Cambo | voie —
- 18/12 23:04 A (SUBWAY, Tisséo) de Balma-Gramont | voie —
- 18/12 23:05 A (SUBWAY, Tisséo) de Basso Cambo | voie —
- 18/12 23:11 A (SUBWAY, Tisséo) de Balma-Gramont | voie —
- 18/12 23:13 A (SUBWAY, Tisséo) de Basso Cambo | voie —
- 18/12 23:18 IC 4770 (LONG_DISTANCE, SNCF VOYAGEURS) de Marseille Saint-Charles | voie — | réel 18/12 23:18
- 18/12 23:19 A (SUBWAY, Tisséo) de Balma-Gramont | voie —
- 18/12 23:20 A (SUBWAY, Tisséo) de Basso Cambo | voie —

## Toulouse-Matabiau, arrivées, trains seulement

Paramètres : n=8, mode=HIGHSPEED_RAIL,LONG_DISTANCE,NIGHT_RAIL,REGIONAL_RAIL,SUBURBAN, arriveBy=true
Réponse : 16.3 Ko, 8 passages
- 18/12 21:44 TER 876236 (REGIONAL_RAIL, SNCF VOYAGEURS) de Narbonne | voie —
- 18/12 21:48 TGV INOUI 8517 (HIGHSPEED_RAIL, SNCF VOYAGEURS) de Paris Montparnasse Hall 1 - 2 | voie —
- 18/12 22:02 TER 870067 (REGIONAL_RAIL, SNCF VOYAGEURS) de Albi Ville | voie —
- 18/12 22:09 TER 871871 (REGIONAL_RAIL, SNCF VOYAGEURS) de Agen | voie —
- 18/12 20:37 IC 4669 (LONG_DISTANCE, SNCF VOYAGEURS) de Bordeaux Saint-Jean | voie 6
- 18/12 22:20 TER 872806 (REGIONAL_RAIL, SNCF VOYAGEURS) de Montréjeau - Gourdan-Polignan | voie —
- 18/12 22:21 TGV INOUI 6825 (HIGHSPEED_RAIL, SNCF VOYAGEURS) de Lyon Part Dieu | voie —
- 18/12 23:18 IC 4770 (LONG_DISTANCE, SNCF VOYAGEURS) de Marseille Saint-Charles | voie — | réel 18/12 23:18

## Toulouse-Matabiau, arrivées, trains seulement, sans alertes

Paramètres : n=8, mode=HIGHSPEED_RAIL,LONG_DISTANCE,NIGHT_RAIL,REGIONAL_RAIL,SUBURBAN, arriveBy=true, withAlerts=false
Réponse : 16.3 Ko, 8 passages
- 18/12 21:44 TER 876236 (REGIONAL_RAIL, SNCF VOYAGEURS) de Narbonne | voie —
- 18/12 21:48 TGV INOUI 8517 (HIGHSPEED_RAIL, SNCF VOYAGEURS) de Paris Montparnasse Hall 1 - 2 | voie —
- 18/12 22:02 TER 870067 (REGIONAL_RAIL, SNCF VOYAGEURS) de Albi Ville | voie —
- 18/12 22:09 TER 871871 (REGIONAL_RAIL, SNCF VOYAGEURS) de Agen | voie —
- 18/12 20:37 IC 4669 (LONG_DISTANCE, SNCF VOYAGEURS) de Bordeaux Saint-Jean | voie 6
- 18/12 22:20 TER 872806 (REGIONAL_RAIL, SNCF VOYAGEURS) de Montréjeau - Gourdan-Polignan | voie —
- 18/12 22:21 TGV INOUI 6825 (HIGHSPEED_RAIL, SNCF VOYAGEURS) de Lyon Part Dieu | voie —
- 18/12 23:18 IC 4770 (LONG_DISTANCE, SNCF VOYAGEURS) de Marseille Saint-Charles | voie — | réel 18/12 23:18

## Pau demain matin, trains seulement, sans alertes

Paramètres : n=6, mode=HIGHSPEED_RAIL,LONG_DISTANCE,NIGHT_RAIL,REGIONAL_RAIL,SUBURBAN, time=2026-12-19T05:00:00Z, withAlerts=false
Réponse : 12.4 Ko, 6 passages
- 19/12 06:58 TER 872732 (REGIONAL_RAIL, SNCF VOYAGEURS) vers Toulouse Matabiau | voie —
- 19/12 07:22 TGV INOUI 8560 (HIGHSPEED_RAIL, SNCF VOYAGEURS) vers Paris Montparnasse Hall 1 - 2 | voie —
- 19/12 07:56 IC 14140 (LONG_DISTANCE, SNCF VOYAGEURS) vers Toulouse Matabiau | voie —
- 19/12 08:00 TER 867005 (REGIONAL_RAIL, SNCF VOYAGEURS) vers Bayonne | voie —
- 19/12 08:31 TER 867112 (REGIONAL_RAIL, SNCF VOYAGEURS) vers Bordeaux Saint-Jean | voie —
- 19/12 08:43 ICN 3731 (LONG_DISTANCE, ) vers Tarbes | voie — | réel 19/12 08:43

## Tarbes demain matin, trains seulement, sans alertes, avec gares suivantes

Paramètres : n=6, mode=HIGHSPEED_RAIL,LONG_DISTANCE,NIGHT_RAIL,REGIONAL_RAIL,SUBURBAN, time=2026-12-19T05:00:00Z, withAlerts=false, fetchStops=true
Réponse : 39.6 Ko, 6 passages
- 19/12 06:29 TGV INOUI 8560 (HIGHSPEED_RAIL, SNCF VOYAGEURS) vers Paris Montparnasse Hall 1 - 2 | voie — | 6 gares
- 19/12 06:42 TER 872702 (REGIONAL_RAIL, SNCF VOYAGEURS) vers Toulouse Matabiau | voie — | 10 gares
- 19/12 07:12 TER 867005 (REGIONAL_RAIL, SNCF VOYAGEURS) vers Bayonne | voie — | 12 gares
- 19/12 07:42 TER 872732 (REGIONAL_RAIL, SNCF VOYAGEURS) vers Toulouse Matabiau | voie — | 9 gares
- 19/12 07:46 TER 867112 (REGIONAL_RAIL, SNCF VOYAGEURS) vers Bordeaux Saint-Jean | voie — | 12 gares
- 19/12 08:48 IC 14140 (LONG_DISTANCE, SNCF VOYAGEURS) vers Toulouse Matabiau | voie — | 2 gares

## Ax-les-Thermes demain matin, trains seulement, sans alertes

Paramètres : n=4, mode=HIGHSPEED_RAIL,LONG_DISTANCE,NIGHT_RAIL,REGIONAL_RAIL,SUBURBAN, time=2026-12-19T05:00:00Z, withAlerts=false
Réponse : 8.0 Ko, 4 passages
- 19/12 06:13 TER 871450 (REGIONAL_RAIL, SNCF VOYAGEURS) vers Toulouse Matabiau | voie —
- 19/12 08:17 TER 871470 (REGIONAL_RAIL, SNCF VOYAGEURS) vers Toulouse Matabiau | voie —
- 19/12 09:17 ICN 3971 (LONG_DISTANCE, ) vers Latour-de-Carol - Enveitg | voie — | réel 19/12 09:22
- 19/12 09:41 TER 871481 (REGIONAL_RAIL, SNCF VOYAGEURS) vers Latour-de-Carol - Enveitg | voie —

## Luchon demain, sans filtre (pour voir qui exploite les cars)

Paramètres : n=8, time=2026-12-19T05:00:00Z, withAlerts=false
Réponse : 16.1 Ko, 8 passages
- 19/12 06:12 TER 872820 (REGIONAL_RAIL, SNCF VOYAGEURS) vers Toulouse Matabiau | voie —
- 19/12 08:36 TER 95472 (BUS, Autocar régional) vers Saint-Gaudens Renaissance | voie —
- 19/12 08:36 394 (BUS, .liO 31) vers SAINT-GAUDENS - Renaissance | voie —
- 19/12 08:52 LIPY1 (BUS, .liO TIL) vers BAGNÈRES-DE-LUCHON - Télécabine | voie —
- 19/12 09:08 LIPY1 (BUS, .liO TIL) vers BAGNÈRES-DE-LUCHON - Télécabine | voie —
- 19/12 09:10 LIPY2 (BUS, .liO TIL) vers GOUAUX-DE-LARBOUST - Station Peyragudes | voie —
- 19/12 09:24 LIPY1 (BUS, .liO TIL) vers BAGNÈRES-DE-LUCHON - Télécabine | voie —
- 19/12 09:37 TER 872882 (REGIONAL_RAIL, SNCF VOYAGEURS) vers Montréjeau - Gourdan-Polignan | voie —

---
Nombre total de requêtes : 7
