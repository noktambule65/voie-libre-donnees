# Croisements en voie unique (mesure)

Mesuré le 2026-12-28 15:44 UTC. Horaires publiés : branche pages, 827fdb0 2026-12-28 00:57:49 +0000 ; jours 2026-12-27, 2026-12-28, 2026-12-29, 2026-12-30, 2026-12-31, 2027-01-01, 2027-01-02, 2027-01-03, 2027-01-04.

## Fichiers de SNCF Réseau

- **Liste des gares** : 6469 lignes, séparateur « [] », source https://ressources.data.sncf.com/api/explore/v2.1/catalog/datasets/liste-des-gares/exports/csv?use_labels=true
  - colonnes : code_uic, libelle, fret, voyageurs, code_ligne, rg_troncon, pk, commune, departemen, idreseau, idgaia, x_l93, y_l93, x_wgs84, y_wgs84, c_geo, geo_point, geo_shape
  - exemple : 87731448 | Porte Maillot | N | O | 979000 | 1 | 005+500 | PARIS | PARIS | 109993
  - exemple : 87487280 | Cerizay | O | O | 525000 | 1 | 107+926 | CERIZAY | DEUX-SEVRES | 109998
  - exemple : 87313221 | Ailly-sur-Noye | O | O | 272000 | 1 | 111+073 | AILLY-SUR-NOYE | SOMME | 109999
- **Régime d’exploitation des lignes** : 1113 lignes, séparateur « [] », source https://ressources.data.sncf.com/api/explore/v2.1/catalog/datasets/regime-dexploitation-des-lignes/exports/csv?use_labels=true
  - colonnes : code_ligne, lib_ligne, exploitati, rg_troncon, pkd, pkf, idgaia, x_d_l93, y_d_l93, x_f_l93, y_f_l93, x_d_wgs84, y_d_wgs84, x_f_wgs84, y_f_wgs84, c_geo_d, c_geo_f, geo_point, geo_shape
  - exemple : 115000 | Ligne de Strasbourg-Ville à St-Louis | Double voie | 1 | 000+000 | 141+318 | 77728ef0-e28c-11e8-92ff-01b064e0362d | 1048789.6657999977
  - exemple : 764000 | Ligne de St-Florentin-Vergigny à Moneteau-Gurgy | _Autre | 1 | 000+000 | 002+435 | 777573d4-e28c-11e8-92ff-01b064e0362d | 754534.1409000009
  - exemple : 718000 | Ligne de Brive-la-Gaillarde à Toulouse-Matabiau via Capdenac | Voie unique | 1 | 174+930 | 237+545 | 77795924-e28c-11e8-92ff-01b064e0362d | 594909.3237000033
  - valeurs du régime : Double voie (415), Voie unique (247), Voie banalisée (186), Voie unique à trafic restreint (consigne de ligne) (138), _Autre (81), Voie unique à signalisation simplifiée (30), Régime en navette (15), Régime particulier de voie unique autre que trafic restreint (1)
    - Double voie : par exemple Ligne de Strasbourg-Ville à St-Louis ; Ligne de Mommenheim à Sarreguemines ; Ligne de Corbeil-Essonnes à Montereau ; Ligne de Lyon-St-Clair à Bourg-en-Bresse ; Raccordement direct de Frouard
    - Voie unique : par exemple Ligne de Brive-la-Gaillarde à Toulouse-Matabiau via Capdenac ; Raccordement de St-Amand-Longpré (LGV) ; Ligne de Jarville-la-Malgrange à Mirecourt ; Ligne de Vendenheim à Wissembourg ; Embranchement d'Aix-en-Provence-Marchandises
    - Voie banalisée : par exemple Raccordement R1N de Redessan-Manduel ; Ligne de Ste-Pazanne à Pornic ; Raccordement de Mézidon ; Ligne de Longeray-Léaz au Bouveret ; Raccordement de Livron-Sud (bifurcation sud)
    - Voie unique à trafic restreint (consigne de ligne) : par exemple Ligne d'Étampes à Beaune-la-Rolande ; Ligne de Courtalain-St-Pellerin à Patay ; Ligne de Corbenay à Faymont ; Ligne de Conflans-Jarny à Metz-Ville ; Ligne de Morcenx à Bagnères-de-Bigorre
    - _Autre : par exemple Ligne de St-Florentin-Vergigny à Moneteau-Gurgy ; Ligne de Carignan à Messempré ; Ligne d'Alès à Port-L'Ardoise ; Ligne d'Évreux-Embranchement à Acquigny ; Voie-mère du Bourget (Garonor)
    - Voie unique à signalisation simplifiée : par exemple Ligne de St-Roch à Frévent ; Ligne d'Auray à Pontivy ; Ligne de Bayonne à St-Jean-Pied-de-Port ; Ligne de Guingamp à Carhaix ; Ligne de Nice à Breil-sur-Roya
    - Régime en navette : par exemple Ligne de Pau à Canfranc (frontière) ; Ligne de Haguenau à Hargarten-Falck ; Ligne de Colmar-Central à Neuf-Brisach ; Ligne du Havre-Graville à Tourville-les-Ifs ; Ligne de Ravezies à Pointe-de-Grave
    - Régime particulier de voie unique autre que trafic restreint : par exemple Voie-mère de Woippy n° 2
- Gares rattachées en plus à une ligne qui commence ou finit à moins de 1,2 km (bifurcations) : 874

## France entière, par jour

| Jour | Trains | Croisements en voie unique | Rencontres écartées (double voie…) | Tronçons au régime inconnu | Sens opposés sur un même tronçon VU | Arrêts ≥ 3 min en VU sans croisement |
|---|---|---|---|---|---|---|
| 2026-12-27 | 4964 | 574 | 1874 | 368 | 82 | 617 |
| 2026-12-28 | 8728 | 1284 | 3351 | 509 | 218 | 721 |
| 2026-12-29 | 8709 | 1272 | 3348 | 509 | 204 | 717 |
| 2026-12-30 | 8711 | 1269 | 3347 | 509 | 204 | 716 |
| 2026-12-31 | 8627 | 1278 | 3322 | 500 | 205 | 714 |
| 2027-01-01 | 5092 | 569 | 1890 | 364 | 100 | 657 |
| 2027-01-02 | 5796 | 749 | 2177 | 418 | 139 | 772 |
| 2027-01-03 | 5193 | 596 | 2009 | 391 | 99 | 661 |
| 2027-01-04 | 9657 | 1426 | 3897 | 521 | 294 | 698 |

Gares des horaires publiés reliées à une ligne de la liste des gares : 2358 sur 2549.

Croisements du 2026-12-29 selon le régime du tronçon en voie unique (France entière, chaque croisement compté pour ses deux trains) :
- Voie banalisée : 1059
- Voie unique : 843
- Double voie / Voie banalisée : 170
- Double voie / Voie unique : 154
- Voie unique à signalisation simplifiée : 75
- Voie banalisée / Voie unique : 40
- lignes 650000 et 648000 par 87611020 : 22
- Régime en navette : 20
- lignes 119000 et 119000 par 87182394 : 19
- Voie unique / Voie unique à signalisation simplifiée : 16
- lignes 514300 et 519000 par 87481085 : 16
- lignes 892000 et 890000 par 87745109 : 13
- lignes 431000 et 420000 par 87391516 : 12
- Voie unique à trafic restreint (consigne de ligne) : 12
- lignes 525000 et 525000 par 87487009 : 11
- lignes 250000 et 250306 par 87345538 : 10
- lignes 159000 et 159000 par 87213207 : 10
- lignes 250306 et 250000 par 87345538 : 8
- lignes 523000 et 523000 par 87485581 : 8
- lignes 790000 et 787000 par 87734053 : 4
- lignes 325000 et 316000 par 87316422 : 4
- lignes 579000 et 500000 par 87491076 : 3
- lignes 905000 et 912000 par 87763250 : 2
- lignes 590000 et 713000 par 87592030 : 2
- Régime en navette / Voie banalisée : 2
- Double voie / Voie banalisée / Voie unique à signalisation simplifiée : 2
- lignes 878000 et 878000 par 87743534 : 2
- lignes 316000 et 325000 par 87316422 : 1
- lignes 311000 et 232000 par 87313049 : 1
- lignes 405000 et 415000 par 87447649 : 1
- lignes 741000 et 718000 par 87615245 : 1
- Voie banalisée / Voie unique à signalisation simplifiée : 1

Lignes aux croisements les plus nombreux en « Voie banalisée » (2026-12-29) :
- 897000 Ligne d'Aix-les-Bains-Le Revard à Annemasse : 188
- 892000 Ligne de Longeray-Léaz au Bouveret : 103
- 905000 Ligne de Lyon-Perrache P1 à Marseille-St-Charles (via Grenoble) : 101
- 718000 Ligne de Brive-la-Gaillarde à Toulouse-Matabiau via Capdenac : 88
- 519000 Ligne de Nantes-Orléans à Châteaubriant : 64
- 132000 Ligne de Lutterbach à Rond point Stricker : 57
- 115306 Raccordement de Mulhouse-Dornach à Mulhouse-Nord : 57
- 648000 Ligne de St-Agne à Auch : 57
- 534000 Ligne de Nantes-État à La Roche-sur-Yon par Ste-Pazanne : 48
- 899000 Ligne de St-Pierre-d'Albigny à Bourg-St-Maurice : 34
- 584000 Ligne de Ravezies à Pointe-de-Grave : 32
- 854000 Ligne de Belfort à Delle : 30
- 350000 Ligne de Malaunay-Le Houlme à Dieppe : 27
- 516000 Ligne de St-Nazaire au Croisic : 26
- 927000 Ligne de Sorgues-Châteauneuf-du-Pape à Carpentras : 26
- 903000 Ligne de St-André-le-Gaz à Chambéry : 25
- 232000 Ligne d'Ormoy-Villers à Boves : 25
- 074000 Ligne d'Épernay à Reims : 22
- 067000 Ligne de Lunéville à St-Dié : 21
- 415000 Ligne de Lison à Lamballe : 21

## Toulouse – Foix – Latour-de-Carol · 2026-12-29

- **871400** (TER) Foix 05:57 → Toulouse Matabiau 07:12
  - croisement à Portet Saint-Simon 06:58–06:59 avec le 871451 (Toulouse Matabiau → Ax-les-Thermes, en gare 06:57–06:58) : le 871451 arrive le premier et attend
- **871450** (TER) Ax-les-Thermes 06:13 → Toulouse Matabiau 08:14
  - croisement à Saverdun 07:25–07:28 avec le 871451 (Toulouse Matabiau → Ax-les-Thermes, en gare 07:26–07:27) : le 871450 arrive le premier et attend
  - croisement à Portet Saint-Simon 08:00–08:01 avec le 871471 (Toulouse Matabiau → Latour-de-Carol - Enveitg, en gare 07:59–08:00) : le 871471 arrive le premier et attend
  - arrêt de 3 min à Auterive (07:41–07:44) en voie unique, sans croisement trouvé
- **871402** (TER) Foix 06:28 → Toulouse Matabiau 07:46
  - croisement à Auterive 07:11–07:14 avec le 871451 (Toulouse Matabiau → Ax-les-Thermes, en gare 07:12–07:13) : le 871402 arrive le premier et attend
- **871451** (TER) Toulouse Matabiau 06:44 → Ax-les-Thermes 08:38
  - croisement à Auterive 07:12–07:13 avec le 871402 (Foix → Toulouse Matabiau, en gare 07:11–07:14) : le 871402 arrive le premier et attend
  - croisement à Saverdun 07:26–07:27 avec le 871450 (Ax-les-Thermes → Toulouse Matabiau, en gare 07:25–07:28) : le 871450 arrive le premier et attend
  - croisement à Pamiers 07:40–07:41 avec le 871404 (Foix → Toulouse Matabiau, en gare 07:39–07:42) : le 871404 arrive le premier et attend
  - croisement à Foix 07:56–07:57 avec le 871452 (Ax-les-Thermes → Toulouse Matabiau, en gare 07:55–07:58) : le 871452 arrive le premier et attend
  - croisement à Luzenac - Garanou 08:27–08:28 avec le 871470 (Latour-de-Carol - Enveitg → Toulouse Matabiau, en gare 08:26–08:29) : le 871470 arrive le premier et attend
- **871452** (TER) Ax-les-Thermes 07:12 → Toulouse Matabiau 09:14
  - croisement à Foix 07:55–07:58 avec le 871451 (Toulouse Matabiau → Ax-les-Thermes, en gare 07:56–07:57) : le 871452 arrive le premier et attend
  - croisement à Saverdun 08:28–08:30 avec le 871471 (Toulouse Matabiau → Latour-de-Carol - Enveitg, en gare 08:28–08:29) : on ne sait pas qui attend (même minute)
  - croisement à Portet Saint-Simon 09:00–09:01 avec le 871403 (Toulouse Matabiau → Foix, en gare 08:59–09:00) : le 871403 arrive le premier et attend
- **871404** (TER) Foix 07:22 → Toulouse Matabiau 08:46
  - croisement à Pamiers 07:39–07:42 avec le 871451 (Toulouse Matabiau → Ax-les-Thermes, en gare 07:40–07:41) : le 871404 arrive le premier et attend
  - croisement à Auterive 08:13–08:15 avec le 871471 (Toulouse Matabiau → Latour-de-Carol - Enveitg, en gare 08:14–08:16) : le 871404 arrive le premier et attend
  - arrêt de 3 min à Saverdun (07:57–08:00) en voie unique, sans croisement trouvé
- **871470** (TER) Latour-de-Carol - Enveitg 07:26 → Toulouse Matabiau 10:14
  - croisement à Luzenac - Garanou 08:26–08:29 avec le 871451 (Toulouse Matabiau → Ax-les-Thermes, en gare 08:27–08:28) : le 871470 arrive le premier et attend
  - croisement à Foix 09:00–09:02 avec le 871471 (Toulouse Matabiau → Latour-de-Carol - Enveitg, en gare 08:57–09:01) : le 871471 arrive le premier et attend
  - croisement à Saverdun 09:31–09:33 avec le 871403 (Toulouse Matabiau → Foix, en gare 09:31–09:32) : on ne sait pas qui attend (même minute)
  - croisement à Portet Saint-Simon 10:01–10:02 avec le 871473 (Toulouse Matabiau → Latour-de-Carol - Enveitg, en gare 10:01–10:02) : on ne sait pas qui attend (même minute)
- **871471** (TER) Toulouse Matabiau 07:48 → Latour-de-Carol - Enveitg 10:27
  - croisement à Portet Saint-Simon 07:59–08:00 avec le 871450 (Ax-les-Thermes → Toulouse Matabiau, en gare 08:00–08:01) : le 871471 arrive le premier et attend
  - croisement à Auterive 08:14–08:16 avec le 871404 (Foix → Toulouse Matabiau, en gare 08:13–08:15) : le 871404 arrive le premier et attend
  - croisement à Saverdun 08:28–08:29 avec le 871452 (Ax-les-Thermes → Toulouse Matabiau, en gare 08:28–08:30) : on ne sait pas qui attend (même minute)
  - croisement à Foix 08:57–09:01 avec le 871470 (Latour-de-Carol - Enveitg → Toulouse Matabiau, en gare 09:00–09:02) : le 871471 arrive le premier et attend
  - croisement à Luzenac - Garanou 09:30–09:31 avec le 871454 (Ax-les-Thermes → Toulouse Matabiau, en gare 09:29–09:32) : le 871454 arrive le premier et attend
- **871403** (TER) Toulouse Matabiau 08:47 → Foix 10:00
  - croisement à Portet Saint-Simon 08:59–09:00 avec le 871452 (Ax-les-Thermes → Toulouse Matabiau, en gare 09:00–09:01) : le 871403 arrive le premier et attend
  - croisement à Saverdun 09:31–09:32 avec le 871470 (Latour-de-Carol - Enveitg → Toulouse Matabiau, en gare 09:31–09:33) : on ne sait pas qui attend (même minute)
  - arrêt de 3 min à Auterive (09:16–09:19) en voie unique, sans croisement trouvé
- **871454** (TER) Ax-les-Thermes 09:20 → Toulouse Matabiau 11:15
  - croisement à Luzenac - Garanou 09:29–09:32 avec le 871471 (Toulouse Matabiau → Latour-de-Carol - Enveitg, en gare 09:30–09:31) : le 871454 arrive le premier et attend
  - croisement à Saverdun 10:31–10:32 avec le 871473 (Toulouse Matabiau → Latour-de-Carol - Enveitg, en gare 10:30–10:33) : le 871473 arrive le premier et attend
  - croisement à Auterive 10:43–10:44 avec le 871405 (Toulouse Matabiau → Pamiers, en gare 10:41–10:45) : le 871405 arrive le premier et attend
- **871473** (TER) Toulouse Matabiau 09:47 → Latour-de-Carol - Enveitg 12:29
  - croisement à Portet Saint-Simon 10:01–10:02 avec le 871470 (Latour-de-Carol - Enveitg → Toulouse Matabiau, en gare 10:01–10:02) : on ne sait pas qui attend (même minute)
  - croisement à Saverdun 10:30–10:33 avec le 871454 (Ax-les-Thermes → Toulouse Matabiau, en gare 10:31–10:32) : le 871473 arrive le premier et attend
  - croisement à Luzenac - Garanou 11:30–11:31 avec le 871472 (Latour-de-Carol - Enveitg → Toulouse Matabiau, en gare 11:29–11:32) : le 871472 arrive le premier et attend
  - arrêt de 3 min à Foix (10:58–11:01) en voie unique, sans croisement trouvé
- **871405** (TER) Toulouse Matabiau 10:08 → Pamiers 11:10
  - croisement à Auterive 10:41–10:45 avec le 871454 (Ax-les-Thermes → Toulouse Matabiau, en gare 10:43–10:44) : le 871405 arrive le premier et attend
- **871472** (TER) Latour-de-Carol - Enveitg 10:31 → Toulouse Matabiau 13:15
  - croisement à Luzenac - Garanou 11:29–11:32 avec le 871473 (Toulouse Matabiau → Latour-de-Carol - Enveitg, en gare 11:30–11:31) : le 871472 arrive le premier et attend
  - croisement à Auterive 12:45–12:46 avec le 871455 (Toulouse Matabiau → Ax-les-Thermes, en gare 12:44–12:47) : le 871455 arrive le premier et attend
  - arrêt de 3 min à Foix (12:02–12:05) en voie unique, sans croisement trouvé
- **871456** (TER) Ax-les-Thermes 12:13 → Toulouse Matabiau 14:14
  - croisement à Pamiers 13:14–13:16 avec le 871455 (Toulouse Matabiau → Ax-les-Thermes, en gare 13:14–13:15) : on ne sait pas qui attend (même minute)
  - croisement à Saverdun 13:29–13:31 avec le 871407 (Toulouse Matabiau → Foix, en gare 13:30–13:32) : le 871456 arrive le premier et attend
  - croisement à Portet Saint-Simon 13:59–14:00 avec le 871475 (Toulouse Matabiau → Latour-de-Carol - Enveitg, en gare 13:59–14:00) : on ne sait pas qui attend (même minute)
  - arrêt de 3 min à Foix (12:54–12:57) en voie unique, sans croisement trouvé
- **871455** (TER) Toulouse Matabiau 12:15 → Ax-les-Thermes 14:13
  - croisement à Auterive 12:44–12:47 avec le 871472 (Latour-de-Carol - Enveitg → Toulouse Matabiau, en gare 12:45–12:46) : le 871455 arrive le premier et attend
  - croisement à Pamiers 13:14–13:15 avec le 871456 (Ax-les-Thermes → Toulouse Matabiau, en gare 13:14–13:16) : on ne sait pas qui attend (même minute)
  - arrêt de 3 min à Foix (13:31–13:34) en voie unique, sans croisement trouvé
- **871407** (TER) Toulouse Matabiau 12:46 → Foix 13:59
  - croisement à Portet Saint-Simon 13:00–13:01 avec le 871472 (Latour-de-Carol - Enveitg → Toulouse Matabiau, en gare 13:01–13:02) : le 871407 arrive le premier et attend
  - croisement à Saverdun 13:30–13:32 avec le 871456 (Ax-les-Thermes → Toulouse Matabiau, en gare 13:29–13:31) : le 871456 arrive le premier et attend
- **871474** (TER) Latour-de-Carol - Enveitg 13:29 → Toulouse Matabiau 16:14
  - croisement à Foix 14:56–15:00 avec le 871475 (Toulouse Matabiau → Latour-de-Carol - Enveitg, en gare 14:57–15:01) : le 871474 arrive le premier et attend
  - croisement à Saverdun 15:30–15:33 avec le 871409 (Toulouse Matabiau → Foix, en gare 15:31–15:32) : le 871474 arrive le premier et attend
- **871475** (TER) Toulouse Matabiau 13:47 → Latour-de-Carol - Enveitg 16:49
  - croisement à Portet Saint-Simon 13:59–14:00 avec le 871456 (Ax-les-Thermes → Toulouse Matabiau, en gare 13:59–14:00) : on ne sait pas qui attend (même minute)
  - croisement à Saverdun 14:29–14:30 avec le 871408 (Foix → Toulouse Matabiau, en gare 14:29–14:31) : on ne sait pas qui attend (même minute)
  - croisement à Foix 14:57–15:01 avec le 871474 (Latour-de-Carol - Enveitg → Toulouse Matabiau, en gare 14:56–15:00) : le 871474 arrive le premier et attend
  - à vérifier : sens opposé au 871476 sur Porté-Puymorens – Latour-de-Carol - Enveitg (871475 16:27→16:49, 871476 16:21→16:36)
- **871408** (TER) Foix 14:01 → Toulouse Matabiau 15:14
  - croisement à Saverdun 14:29–14:31 avec le 871475 (Toulouse Matabiau → Latour-de-Carol - Enveitg, en gare 14:29–14:30) : on ne sait pas qui attend (même minute)
- **871409** (TER) Toulouse Matabiau 14:47 → Foix 16:01
  - croisement à Portet Saint-Simon 14:59–15:00 avec le 871408 (Foix → Toulouse Matabiau, en gare 14:59–15:00) : on ne sait pas qui attend (même minute)
  - croisement à Saverdun 15:31–15:32 avec le 871474 (Latour-de-Carol - Enveitg → Toulouse Matabiau, en gare 15:30–15:33) : le 871474 arrive le premier et attend
  - arrêt de 3 min à Auterive (15:17–15:20) en voie unique, sans croisement trouvé
- **871477** (TER) Toulouse Matabiau 15:47 → Latour-de-Carol - Enveitg 18:27
  - croisement à Portet Saint-Simon 15:59–16:00 avec le 871474 (Latour-de-Carol - Enveitg → Toulouse Matabiau, en gare 16:00–16:01) : le 871477 arrive le premier et attend
  - croisement à Saverdun 16:29–16:31 avec le 871410 (Foix → Toulouse Matabiau, en gare 16:30–16:32) : le 871477 arrive le premier et attend
  - croisement à Foix 16:57–16:59 avec le 871458 (Ax-les-Thermes → Toulouse Matabiau, en gare 16:55–16:58) : le 871458 arrive le premier et attend
  - croisement à Luzenac - Garanou 17:29–17:30 avec le 871476 (Latour-de-Carol - Enveitg → Toulouse Matabiau, en gare 17:28–17:31) : le 871476 arrive le premier et attend
  - croisement à Andorre l'Hospitalet 18:05–18:06 avec le 3970 (Latour-de-Carol - Enveitg → Paris Austerlitz, en gare 18:04–18:07) : le 3970 arrive le premier et attend
- **871410** (TER) Foix 16:02 → Toulouse Matabiau 17:14
  - croisement à Saverdun 16:30–16:32 avec le 871477 (Toulouse Matabiau → Latour-de-Carol - Enveitg, en gare 16:29–16:31) : le 871477 arrive le premier et attend
  - croisement à Auterive 16:44–16:46 avec le 871411 (Toulouse Matabiau → Foix, en gare 16:45–16:47) : le 871410 arrive le premier et attend
  - croisement à Portet Saint-Simon 17:00–17:01 avec le 871457 (Toulouse Matabiau → Ax-les-Thermes, en gare 16:59–17:00) : le 871457 arrive le premier et attend
- **871458** (TER) Ax-les-Thermes 16:15 → Toulouse Matabiau 18:14
  - croisement à Foix 16:55–16:58 avec le 871477 (Toulouse Matabiau → Latour-de-Carol - Enveitg, en gare 16:57–16:59) : le 871458 arrive le premier et attend
  - croisement à Pamiers 17:13–17:15 avec le 871411 (Toulouse Matabiau → Foix, en gare 17:12–17:14) : le 871411 arrive le premier et attend
  - croisement à Saverdun 17:28–17:31 avec le 871457 (Toulouse Matabiau → Ax-les-Thermes, en gare 17:29–17:30) : le 871458 arrive le premier et attend
  - croisement à Auterive 17:44–17:46 avec le 871413 (Toulouse Matabiau → Foix, en gare 17:45–17:47) : le 871458 arrive le premier et attend
- **871411** (TER) Toulouse Matabiau 16:16 → Foix 17:29
  - croisement à Auterive 16:45–16:47 avec le 871410 (Foix → Toulouse Matabiau, en gare 16:44–16:46) : le 871410 arrive le premier et attend
  - croisement à Pamiers 17:12–17:14 avec le 871458 (Ax-les-Thermes → Toulouse Matabiau, en gare 17:13–17:15) : le 871411 arrive le premier et attend
- **871476** (TER) Latour-de-Carol - Enveitg 16:21 → Toulouse Matabiau 19:15
  - croisement à Luzenac - Garanou 17:28–17:31 avec le 871477 (Toulouse Matabiau → Latour-de-Carol - Enveitg, en gare 17:29–17:30) : le 871476 arrive le premier et attend
  - croisement à Foix 18:01–18:05 avec le 871457 (Toulouse Matabiau → Ax-les-Thermes, en gare 18:03–18:04) : le 871476 arrive le premier et attend
  - croisement à Pamiers 18:18–18:19 avec le 871413 (Toulouse Matabiau → Foix, en gare 18:16–18:21) : le 871413 arrive le premier et attend
  - croisement à Saverdun 18:31–18:33 avec le 871459 (Toulouse Matabiau → Ax-les-Thermes, en gare 18:30–18:32) : le 871459 arrive le premier et attend
  - croisement à Auterive 18:46–18:48 avec le 871415 (Toulouse Matabiau → Foix, en gare 18:47–18:49) : le 871476 arrive le premier et attend
  - à vérifier : sens opposé au 871475 sur Latour-de-Carol - Enveitg – Porté-Puymorens (871476 16:21→16:36, 871475 16:27→16:49)
- **871457** (TER) Toulouse Matabiau 16:47 → Ax-les-Thermes 18:45
  - croisement à Portet Saint-Simon 16:59–17:00 avec le 871410 (Foix → Toulouse Matabiau, en gare 17:00–17:01) : le 871457 arrive le premier et attend
  - croisement à Saverdun 17:29–17:30 avec le 871458 (Ax-les-Thermes → Toulouse Matabiau, en gare 17:28–17:31) : le 871458 arrive le premier et attend
  - croisement à Pamiers 17:44–17:46 avec le 871412 (Foix → Toulouse Matabiau, en gare 17:45–17:47) : le 871457 arrive le premier et attend
  - croisement à Foix 18:03–18:04 avec le 871476 (Latour-de-Carol - Enveitg → Toulouse Matabiau, en gare 18:01–18:05) : le 871476 arrive le premier et attend
  - croisement à Ax-les-Thermes 18:45–18:45 avec le 3970 (Latour-de-Carol - Enveitg → Paris Austerlitz, en gare 18:40–18:46) : le 3970 arrive le premier et attend
- **871413** (TER) Toulouse Matabiau 17:16 → Foix 18:37
  - croisement à Auterive 17:45–17:47 avec le 871458 (Ax-les-Thermes → Toulouse Matabiau, en gare 17:44–17:46) : le 871458 arrive le premier et attend
  - croisement à Saverdun 17:59–18:01 avec le 871412 (Foix → Toulouse Matabiau, en gare 18:00–18:02) : le 871413 arrive le premier et attend
  - croisement à Pamiers 18:16–18:21 avec le 871476 (Latour-de-Carol - Enveitg → Toulouse Matabiau, en gare 18:18–18:19) : le 871413 arrive le premier et attend
- **871412** (TER) Foix 17:31 → Toulouse Matabiau 18:46
  - croisement à Pamiers 17:45–17:47 avec le 871457 (Toulouse Matabiau → Ax-les-Thermes, en gare 17:44–17:46) : le 871457 arrive le premier et attend
  - croisement à Saverdun 18:00–18:02 avec le 871413 (Toulouse Matabiau → Foix, en gare 17:59–18:01) : le 871413 arrive le premier et attend
  - croisement à Auterive 18:15–18:17 avec le 871459 (Toulouse Matabiau → Ax-les-Thermes, en gare 18:16–18:18) : le 871412 arrive le premier et attend
  - croisement à Portet Saint-Simon 18:31–18:32 avec le 871415 (Toulouse Matabiau → Foix, en gare 18:30–18:31) : le 871415 arrive le premier et attend
- **3970** (Intercités de nuit) Latour-de-Carol - Enveitg 17:37 → Paris Austerlitz 07:16
  - croisement à Andorre l'Hospitalet 18:04–18:07 avec le 871477 (Toulouse Matabiau → Latour-de-Carol - Enveitg, en gare 18:05–18:06) : le 3970 arrive le premier et attend
  - croisement à Ax-les-Thermes 18:40–18:46 avec le 871457 (Toulouse Matabiau → Ax-les-Thermes, en gare 18:45–18:45) : le 3970 arrive le premier et attend
  - croisement à Tarascon-sur-Ariège 19:12–19:15 avec le 871459 (Toulouse Matabiau → Ax-les-Thermes, en gare 19:13–19:14) : le 3970 arrive le premier et attend
  - arrêt de 4 min à Foix (19:30–19:34) en voie unique, sans croisement trouvé
  - arrêt de 3 min à Pamiers (19:46–19:49) en voie unique, sans croisement trouvé
  - arrêt de 6 min à Auterive (20:14–20:20) en voie unique, sans croisement trouvé
  - arrêt de 103 min à Toulouse Matabiau (20:40–22:23) en voie unique, sans croisement trouvé
- **871459** (TER) Toulouse Matabiau 17:46 → Ax-les-Thermes 19:39
  - croisement à Portet Saint-Simon 17:59–18:00 avec le 871458 (Ax-les-Thermes → Toulouse Matabiau, en gare 18:00–18:01) : le 871459 arrive le premier et attend
  - croisement à Auterive 18:16–18:18 avec le 871412 (Foix → Toulouse Matabiau, en gare 18:15–18:17) : le 871412 arrive le premier et attend
  - croisement à Saverdun 18:30–18:32 avec le 871476 (Latour-de-Carol - Enveitg → Toulouse Matabiau, en gare 18:31–18:33) : le 871459 arrive le premier et attend
  - croisement à Tarascon-sur-Ariège 19:13–19:14 avec le 3970 (Latour-de-Carol - Enveitg → Paris Austerlitz, en gare 19:12–19:15) : le 3970 arrive le premier et attend
  - croisement à Luzenac - Garanou 19:28–19:30 avec le 871478 (Latour-de-Carol - Enveitg → Toulouse Matabiau, en gare 19:29–19:31) : le 871459 arrive le premier et attend
- **871415** (TER) Toulouse Matabiau 18:16 → Foix 19:33
  - croisement à Portet Saint-Simon 18:30–18:31 avec le 871412 (Foix → Toulouse Matabiau, en gare 18:31–18:32) : le 871415 arrive le premier et attend
  - croisement à Auterive 18:47–18:49 avec le 871476 (Latour-de-Carol - Enveitg → Toulouse Matabiau, en gare 18:46–18:48) : le 871476 arrive le premier et attend
  - croisement à Pamiers 19:14–19:17 avec le 871414 (Foix → Toulouse Matabiau, en gare 19:15–19:16) : le 871415 arrive le premier et attend
  - croisement à Foix 19:33–19:33 avec le 3970 (Latour-de-Carol - Enveitg → Paris Austerlitz, en gare 19:30–19:34) : le 3970 arrive le premier et attend
- **871478** (TER) Latour-de-Carol - Enveitg 18:31 → Toulouse Matabiau 21:14
  - croisement à Luzenac - Garanou 19:29–19:31 avec le 871459 (Toulouse Matabiau → Ax-les-Thermes, en gare 19:28–19:30) : le 871459 arrive le premier et attend
  - croisement à Foix 20:01–20:02 avec le 871479 (Toulouse Matabiau → Latour-de-Carol - Enveitg, en gare 20:00–20:03) : le 871479 arrive le premier et attend
  - croisement à Pamiers 20:16–20:18 avec le 871429 (Toulouse Matabiau → Foix, en gare 20:14–20:17) : le 871429 arrive le premier et attend
  - croisement à Saverdun 20:31–20:32 avec le 871417 (Toulouse Matabiau → Foix, en gare 20:31–20:33) : on ne sait pas qui attend (même minute)
  - croisement à Portet Saint-Simon 21:00–21:01 avec le 871419 (Toulouse Matabiau → Foix, en gare 20:59–21:00) : le 871419 arrive le premier et attend
- **871479** (TER) Toulouse Matabiau 18:48 → Latour-de-Carol - Enveitg 21:33
  - croisement à Portet Saint-Simon 19:01–19:02 avec le 871476 (Latour-de-Carol - Enveitg → Toulouse Matabiau, en gare 19:02–19:03) : le 871479 arrive le premier et attend
  - croisement à Saverdun 19:30–19:31 avec le 871414 (Foix → Toulouse Matabiau, en gare 19:29–19:32) : le 871414 arrive le premier et attend
  - croisement à Pamiers 19:44–19:47 avec le 3970 (Latour-de-Carol - Enveitg → Paris Austerlitz, en gare 19:46–19:49) : le 871479 arrive le premier et attend
  - croisement à Foix 20:00–20:03 avec le 871478 (Latour-de-Carol - Enveitg → Toulouse Matabiau, en gare 20:01–20:02) : le 871479 arrive le premier et attend
- **871414** (TER) Foix 19:00 → Toulouse Matabiau 20:14
  - croisement à Pamiers 19:15–19:16 avec le 871415 (Toulouse Matabiau → Foix, en gare 19:14–19:17) : le 871415 arrive le premier et attend
  - croisement à Saverdun 19:29–19:32 avec le 871479 (Toulouse Matabiau → Latour-de-Carol - Enveitg, en gare 19:30–19:31) : le 871414 arrive le premier et attend
  - croisement à Auterive 19:45–19:46 avec le 871429 (Toulouse Matabiau → Foix, en gare 19:45–19:47) : on ne sait pas qui attend (même minute)
  - croisement à Portet Saint-Simon 20:01–20:02 avec le 871417 (Toulouse Matabiau → Foix, en gare 20:00–20:01) : le 871417 arrive le premier et attend
- **871429** (TER) Toulouse Matabiau 19:15 → Foix 20:33
  - croisement à Auterive 19:45–19:47 avec le 871414 (Foix → Toulouse Matabiau, en gare 19:45–19:46) : on ne sait pas qui attend (même minute)
  - croisement à Saverdun 19:59–20:01 avec le 3970 (Latour-de-Carol - Enveitg → Paris Austerlitz, en gare 20:00–20:02) : le 871429 arrive le premier et attend
  - croisement à Pamiers 20:14–20:17 avec le 871478 (Latour-de-Carol - Enveitg → Toulouse Matabiau, en gare 20:16–20:18) : le 871429 arrive le premier et attend
- **871417** (TER) Toulouse Matabiau 19:49 → Foix 21:06
  - croisement à Portet Saint-Simon 20:00–20:01 avec le 871414 (Foix → Toulouse Matabiau, en gare 20:01–20:02) : le 871417 arrive le premier et attend
  - croisement à Auterive 20:18–20:19 avec le 3970 (Latour-de-Carol - Enveitg → Paris Austerlitz, en gare 20:14–20:20) : le 3970 arrive le premier et attend
  - croisement à Saverdun 20:31–20:33 avec le 871478 (Latour-de-Carol - Enveitg → Toulouse Matabiau, en gare 20:31–20:32) : on ne sait pas qui attend (même minute)
- **871419** (TER) Toulouse Matabiau 20:47 → Foix 21:59
  - croisement à Portet Saint-Simon 20:59–21:00 avec le 871478 (Latour-de-Carol - Enveitg → Toulouse Matabiau, en gare 21:00–21:01) : le 871419 arrive le premier et attend
- **3971** (Intercités de nuit) Paris Austerlitz 22:14 → Latour-de-Carol - Enveitg 10:10
  - arrêt de 32 min à Toulouse Matabiau (06:41–07:13) en voie unique, sans croisement trouvé
  - arrêt de 3 min à Tarascon-sur-Ariège (08:44–08:47) en voie unique, sans croisement trouvé

## Montréjeau – Luchon · 2026-12-29

- **872820** (TER) Luchon 06:12 → Toulouse Matabiau 08:20
  - arrêt de 10 min à Montréjeau - Gourdan-Polignan (06:46–06:56) en voie unique, sans croisement trouvé
- **872821** (TER) Toulouse Matabiau 06:39 → Luchon 08:48
  - arrêt de 10 min à Montréjeau - Gourdan-Polignan (08:04–08:14) en voie unique, sans croisement trouvé
- **872880** (TER) Luchon 09:37 → Montréjeau - Gourdan-Polignan 10:12
- **872881** (TER) Montréjeau - Gourdan-Polignan 10:42 → Luchon 11:17
- **872884** (TER) Luchon 12:43 → Montréjeau - Gourdan-Polignan 13:18
- **872885** (TER) Montréjeau - Gourdan-Polignan 13:51 → Luchon 14:26
- **872886** (TER) Luchon 14:37 → Montréjeau - Gourdan-Polignan 15:12
- **872887** (TER) Montréjeau - Gourdan-Polignan 15:51 → Luchon 16:26
- **872888** (TER) Luchon 17:37 → Montréjeau - Gourdan-Polignan 18:12
- **872889** (TER) Montréjeau - Gourdan-Polignan 18:51 → Luchon 19:26
- **872890** (TER) Luchon 19:37 → Montréjeau - Gourdan-Polignan 20:12
- **872891** (TER) Montréjeau - Gourdan-Polignan 20:51 → Luchon 21:26

## Toulouse – Tarbes – Pau (contrôle : double voie jusqu’à Puyoô) · 2026-12-29

88 trains ; ci-dessous, seulement ceux qui ont un croisement ou un cas à vérifier.
- **867001** (TER) Pau 06:08 → Bayonne 07:28
  - croisement à Peyrehorade 06:58–06:59 avec le 867002 (Bayonne → Pau, en gare 06:57–07:00) : le 867002 arrive le premier et attend
  - arrêt de 3 min à Urt (07:11–07:14) en voie unique, sans croisement trouvé
- **867003** (TER) Tarbes 06:12 → Bayonne 08:21
  - croisement à Urt 08:07–08:08 avec le 867006 (Bayonne → Pau, en gare 08:06–08:09) : le 867006 arrive le premier et attend
- **867002** (TER) Bayonne 06:34 → Pau 07:48
  - croisement à Peyrehorade 06:57–07:00 avec le 867001 (Pau → Bayonne, en gare 06:58–06:59) : le 867002 arrive le premier et attend
- **867411** (TER) Pau 07:15 → Bidos 07:55
  - croisement à Oloron-Sainte-Marie 07:50–07:51 avec le 867416 (Bedous → Pau, en gare 07:50–07:55) : on ne sait pas qui attend (même minute)
- **867416** (TER) Bedous 07:22 → Pau 08:31
  - croisement à Oloron-Sainte-Marie 07:50–07:55 avec le 867411 (Pau → Bidos, en gare 07:50–07:51) : on ne sait pas qui attend (même minute)
- **867006** (TER) Bayonne 07:53 → Pau 09:07
  - croisement à Urt 08:06–08:09 avec le 867003 (Tarbes → Bayonne, en gare 08:07–08:08) : le 867006 arrive le premier et attend
- **867007** (TER) Pau 09:20 → Hendaye 11:23
  - arrêt de 12 min à Bayonne (10:32–10:44) en voie unique, sans croisement trouvé
- **14142** (Intercités) Hendaye 10:21 → Toulouse Matabiau 14:27
  - arrêt de 10 min à Bayonne (10:53–11:03) en voie unique, sans croisement trouvé
- **14143** (Intercités) Toulouse Matabiau 11:34 → Bayonne 15:16
  - à vérifier : sens opposé au 14148 sur Orthez – Bayonne (14143 14:16→15:16, 14148 14:48→15:45)
- **867423** (TER) Pau 11:59 → Bedous 13:04
  - croisement à Oloron-Sainte-Marie 12:34–12:35 avec le 867426 (Bedous → Pau, en gare 12:34–12:39) : on ne sait pas qui attend (même minute)
- **867426** (TER) Bedous 12:06 → Pau 13:15
  - croisement à Oloron-Sainte-Marie 12:34–12:39 avec le 867423 (Pau → Bedous, en gare 12:34–12:35) : on ne sait pas qui attend (même minute)
- **867012** (TER) Hendaye 12:48 → Pau 14:46
  - arrêt de 10 min à Bayonne (13:24–13:34) en voie unique, sans croisement trouvé
- **14151** (Intercités) Toulouse Matabiau 13:34 → Bayonne 17:14
  - à vérifier : sens opposé au 14150 sur Orthez – Bayonne (14151 16:22→17:14, 14150 16:45→17:45)
- **14148** (Intercités) Bayonne 14:48 → Toulouse Matabiau 18:27
  - à vérifier : sens opposé au 14143 sur Bayonne – Orthez (14148 14:48→15:45, 14143 14:16→15:16)
- **14155** (Intercités) Toulouse Matabiau 16:35 → Hendaye 20:56
  - arrêt de 13 min à Bayonne (20:01–20:14) en voie unique, sans croisement trouvé
- **14150** (Intercités) Bayonne 16:45 → Toulouse Matabiau 20:28
  - à vérifier : sens opposé au 14151 sur Bayonne – Orthez (14150 16:45→17:45, 14151 16:22→17:14)
- **867011** (TER) Pau 17:01 → Bayonne 18:22
  - croisement à Peyrehorade 17:55–17:58 avec le 867024 (Bayonne → Pau, en gare 17:56–17:57) : le 867011 arrive le premier et attend
- **867024** (TER) Bayonne 17:32 → Pau 18:44
  - croisement à Peyrehorade 17:56–17:57 avec le 867011 (Pau → Bayonne, en gare 17:55–17:58) : le 867011 arrive le premier et attend
- **867435** (TER) Pau 17:36 → Bedous 18:41
  - croisement à Oloron-Sainte-Marie 18:11–18:12 avec le 867438 (Bidos → Pau, en gare 18:11–18:16) : on ne sait pas qui attend (même minute)
- **867438** (TER) Bidos 18:08 → Pau 18:52
  - croisement à Oloron-Sainte-Marie 18:11–18:16 avec le 867435 (Pau → Bedous, en gare 18:11–18:12) : on ne sait pas qui attend (même minute)
- **3740** (Intercités de nuit) Tarbes 19:00 → Paris Austerlitz 07:03
  - arrêt de 3 min à Orthez (20:09–20:12) en voie unique, sans croisement trouvé
  - arrêt de 3 min à Bayonne (20:57–21:00) en voie unique, sans croisement trouvé
- **867437** (TER) Pau 19:09 → Bedous 20:14
  - croisement à Oloron-Sainte-Marie 19:44–19:45 avec le 867442 (Bedous → Pau, en gare 19:44–19:49) : on ne sait pas qui attend (même minute)
- **867442** (TER) Bedous 19:16 → Pau 20:25
  - croisement à Oloron-Sainte-Marie 19:44–19:49 avec le 867437 (Pau → Bedous, en gare 19:44–19:45) : on ne sait pas qui attend (même minute)
- **3731** (Intercités de nuit) Paris Austerlitz 21:41 → Tarbes 09:48
  - arrêt de 3 min à Bayonne (07:28–07:31) en voie unique, sans croisement trouvé
  - arrêt de 3 min à Orthez (08:26–08:29) en voie unique, sans croisement trouvé

## Régime des tronçons des lignes détaillées (à vérifier sur le terrain)

| Ligne | Tronçon | Régime | Repérage |
|---|---|---|---|
| Montréjeau – Luchon | Boussens – Martres-Tolosane | DV | ligne 650000 PK 61.6–65.7 : Double voie |
| Montréjeau – Luchon | Carbonne – Longages - Noé | DV | ligne 650000 PK 34.2–41.4 : Double voie |
| Montréjeau – Luchon | Le Fauga – Muret | DV | ligne 650000 PK 28.3–20.8 : Double voie |
| Montréjeau – Luchon | Longages - Noé – Le Fauga | DV | ligne 650000 PK 28.3–34.2 : Double voie |
| Montréjeau – Luchon | Loures - Barbazan – Montréjeau - Gourdan-Polignan | VU | ligne 668000 PK 111.3–104.3 : Voie unique |
| Montréjeau – Luchon | Luchon – Marignac - Saint-Béat | VU | ligne 668000 PK 139.3–124.1 : Voie unique |
| Montréjeau – Luchon | Marignac - Saint-Béat – Saléchan - Siradan | VU | ligne 668000 PK 124.1–118.6 : Voie unique |
| Montréjeau – Luchon | Martres-Tolosane – Cazères | DV | ligne 650000 PK 55.8–61.6 : Double voie |
| Montréjeau – Luchon | Muret – Portet Saint-Simon | DV | ligne 650000 PK 20.8–11.7 : Double voie |
| Montréjeau – Luchon | Saint-Gaudens – Saint-Martory | DV | ligne 650000 PK 90.3–71.7 : Double voie |
| Montréjeau – Luchon | Saint-Martory – Boussens | DV | ligne 650000 PK 71.7–65.7 : Double voie |
| Montréjeau – Luchon | Saléchan - Siradan – Loures - Barbazan | VU | ligne 668000 PK 118.1–111.3 : Voie unique |
| Toulouse – Foix – Latour-de-Carol | Andorre l'Hospitalet – Mérens-les-Vals | VU | ligne 672000 PK 144.0–133.1 : Voie unique |
| Toulouse – Foix – Latour-de-Carol | Auterive – Pins-Justaret | VU | ligne 672000 PK 33.4–17.4 : Voie unique |
| Toulouse – Foix – Latour-de-Carol | Auterive – Toulouse Matabiau | VU | lignes 672000 et 650000 par 87611400 |
| Toulouse – Foix – Latour-de-Carol | Auterive – Venerque - Le Vernet | VU | ligne 672000 PK 22.9–33.4 : Voie unique |
| Toulouse – Foix – Latour-de-Carol | Ax-les-Thermes – Luzenac - Garanou | VU | ligne 672000 PK 123.3–115.0 : Voie unique |
| Toulouse – Foix – Latour-de-Carol | Cahors – Les Aubrais | DV | ligne 590000 PK 600.1–118.9 : Double voie |
| Toulouse – Foix – Latour-de-Carol | Cintegabelle – Auterive | VU | ligne 672000 PK 33.4–39.8 : Voie unique |
| Toulouse – Foix – Latour-de-Carol | Foix – Pamiers | VU | ligne 672000 PK 82.2–64.2 : Voie unique |
| Toulouse – Foix – Latour-de-Carol | Foix – Saint-Jean-de-Verges | VU | ligne 672000 PK 82.2–77.3 : Voie unique |
| Toulouse – Foix – Latour-de-Carol | Latour-de-Carol - Enveitg – Porté-Puymorens | VU | ligne 672000 PK 163.0–150.3 : Voie unique |
| Toulouse – Foix – Latour-de-Carol | Le Vernet d'Ariège – Saverdun | VU | ligne 672000 PK 56.0–48.4 : Voie unique |
| Toulouse – Foix – Latour-de-Carol | Les Aubrais – Paris Austerlitz | DV | ligne 570000 PK 0.0–118.9 : Double voie |
| Toulouse – Foix – Latour-de-Carol | Les Cabannes – Tarascon-sur-Ariège | VU | ligne 672000 PK 108.5–98.0 : Voie unique |
| Toulouse – Foix – Latour-de-Carol | Luzenac - Garanou – Les Cabannes | VU | ligne 672000 PK 115.0–108.5 : Voie unique |
| Toulouse – Foix – Latour-de-Carol | Montauban Ville Bourbon – Cahors | DV | ligne 590000 PK 663.1–600.1 : Double voie |
| Toulouse – Foix – Latour-de-Carol | Mérens-les-Vals – Ax-les-Thermes | VU | ligne 672000 PK 123.3–133.1 : Voie unique |
| Toulouse – Foix – Latour-de-Carol | Pamiers – Le Vernet d'Ariège | VU | ligne 672000 PK 56.0–64.2 : Voie unique |
| Toulouse – Foix – Latour-de-Carol | Pamiers – Saverdun | VU | ligne 672000 PK 64.2–48.4 : Voie unique |
| Toulouse – Foix – Latour-de-Carol | Pins-Justaret – Portet Saint-Simon | VU | ligne 672000 PK 17.4–12.1 : Voie unique |
| Toulouse – Foix – Latour-de-Carol | Portet Saint-Simon – Saint-Agne | DV | ligne 650000 PK 11.7–3.9 : Double voie |
| Toulouse – Foix – Latour-de-Carol | Porté-Puymorens – Andorre l'Hospitalet | VU | ligne 672000 PK 150.3–144.0 : Voie unique |
| Toulouse – Foix – Latour-de-Carol | Saint-Agne – Toulouse Matabiau | DV | ligne 650000 PK 0.4–3.9 : Double voie |
| Toulouse – Foix – Latour-de-Carol | Saint-Jean-de-Verges – Varilhes | VU | ligne 672000 PK 73.5–77.3 : Voie unique |
| Toulouse – Foix – Latour-de-Carol | Saverdun – Auterive | VU | ligne 672000 PK 48.4–33.4 : Voie unique |
| Toulouse – Foix – Latour-de-Carol | Saverdun – Cintegabelle | VU | ligne 672000 PK 48.4–39.8 : Voie unique |
| Toulouse – Foix – Latour-de-Carol | Tarascon-sur-Ariège – Foix | VU | ligne 672000 PK 98.0–82.2 : Voie unique |
| Toulouse – Foix – Latour-de-Carol | Tarascon-sur-Ariège – Luzenac - Garanou | VU | ligne 672000 PK 98.0–115.0 : Voie unique |
| Toulouse – Foix – Latour-de-Carol | Toulouse Matabiau – Montauban Ville Bourbon | DV | ligne 640000 PK 256.4–205.9 : Double voie |
| Toulouse – Foix – Latour-de-Carol | Varilhes – Foix | VU | ligne 672000 PK 82.2–73.5 : Voie unique |
| Toulouse – Foix – Latour-de-Carol | Varilhes – Pamiers | VU | ligne 672000 PK 64.2–73.5 : Voie unique |
| Toulouse – Foix – Latour-de-Carol | Venerque - Le Vernet – Pins-Justaret | VU | ligne 672000 PK 17.4–22.9 : Voie unique |
| Toulouse – Foix – Latour-de-Carol | Venerque - Le Vernet – Portet Saint-Simon | VU | ligne 672000 PK 12.1–22.9 : Voie unique |
| Toulouse – Tarbes – Pau | Artix – Orthez | DV | ligne 650000 PK 236.0–255.5 : Double voie |
| Toulouse – Tarbes – Pau | Assat – Pau | DV | ligne 650000 PK 208.2–215.7 : Double voie |
| Toulouse – Tarbes – Pau | Bayonne – Biarritz | DV | ligne 655000 PK 207.3–197.6 : Double voie |
| Toulouse – Tarbes – Pau | Bedous – Sarrance | VU | ligne 664000 PK 268.8–275.3 : Régime en navette |
| Toulouse – Tarbes – Pau | Biarritz – Guéthary | DV | ligne 655000 PK 214.1–207.3 : Double voie |
| Toulouse – Tarbes – Pau | Biganos Facture – Ychoux | DV | ligne 655000 PK 75.5–39.3 : Double voie |
| Toulouse – Tarbes – Pau | Bordeaux Saint-Jean – Pessac | DV | ligne 655000 PK 0.0–7.0 : Double voie |
| Toulouse – Tarbes – Pau | Boussens – Muret | DV | ligne 650000 PK 65.7–20.8 : Double voie |
| Toulouse – Tarbes – Pau | Buzy en Béarn – Ogeu-les-Bains | VU | ligne 664000 PK 240.0–235.3 : Voie unique |
| Toulouse – Tarbes – Pau | Capvern – Lannemezan | DV | ligne 650000 PK 126.0–120.5 : Double voie |
| Toulouse – Tarbes – Pau | Carbonne – Cazères | DV | ligne 650000 PK 41.4–55.8 : Double voie |
| Toulouse – Tarbes – Pau | Cazères – Boussens | DV | ligne 650000 PK 55.8–65.7 : Double voie |
| Toulouse – Tarbes – Pau | Coarraze - Nay – Assat | DV | ligne 650000 PK 198.9–208.2 : Double voie |
| Toulouse – Tarbes – Pau | Croix du Prince – Gan | VU | ligne 664000 PK 223.2–217.0 : Voie unique |
| Toulouse – Tarbes – Pau | Dax – Puyoô | DV | ligne 656000 PK 300.4–270.4 : Double voie |
| Toulouse – Tarbes – Pau | Gan – Buzy en Béarn | VU | ligne 664000 PK 235.3–223.2 : Voie unique |
| Toulouse – Tarbes – Pau | Guéthary – Saint-Jean-de-Luz - Ciboure | DV | ligne 655000 PK 214.1–220.4 : Double voie |
| Toulouse – Tarbes – Pau | Labouheyre – Morcenx | DV | ligne 655000 PK 108.5–88.9 : Double voie |
| Toulouse – Tarbes – Pau | Lannemezan – Montréjeau - Gourdan-Polignan | DV | ligne 650000 PK 103.9–120.5 : Double voie |
| Toulouse – Tarbes – Pau | Lannemezan – Tournay | DV | ligne 650000 PK 120.5–138.6 : Double voie |
| Toulouse – Tarbes – Pau | Les Deux Jumeaux – Hendaye | DV | ligne 655000 PK 232.8–230.2 : Double voie |
| Toulouse – Tarbes – Pau | Lourdes – Coarraze - Nay | DV | ligne 650000 PK 198.9–176.9 : Double voie |
| Toulouse – Tarbes – Pau | Lourdes – Saint-Pé-de-Bigorre | DV | ligne 650000 PK 176.9–187.2 : Double voie |
| Toulouse – Tarbes – Pau | Lurbe-Saint-Christau – Bidos | inconnu | gare absente de la liste des gares |
| Toulouse – Tarbes – Pau | Montaut Bétharram – Coarraze - Nay | DV | ligne 650000 PK 191.8–198.9 : Double voie |
| Toulouse – Tarbes – Pau | Montréjeau - Gourdan-Polignan – Saint-Gaudens | DV | ligne 650000 PK 90.3–103.9 : Double voie |
| Toulouse – Tarbes – Pau | Morcenx – Biganos Facture | DV | ligne 655000 PK 108.5–39.3 : Double voie |
| Toulouse – Tarbes – Pau | Morcenx – Dax | DV | ligne 655000 PK 108.5–147.5 : Double voie |
| Toulouse – Tarbes – Pau | Muret – Carbonne | DV | ligne 650000 PK 20.8–41.4 : Double voie |
| Toulouse – Tarbes – Pau | Muret – Saint-Agne | DV | ligne 650000 PK 3.9–20.8 : Double voie |
| Toulouse – Tarbes – Pau | Ogeu-les-Bains – Oloron-Sainte-Marie | VU | ligne 664000 PK 240.0–250.6 : Voie unique |
| Toulouse – Tarbes – Pau | Oloron-Sainte-Marie – Bidos | inconnu | gare absente de la liste des gares |
| Toulouse – Tarbes – Pau | Orthez – Puyoô | DV | ligne 650000 PK 255.5–270.2 : Double voie |
| Toulouse – Tarbes – Pau | Pau – Artix | DV | ligne 650000 PK 236.0–215.7 : Double voie |
| Toulouse – Tarbes – Pau | Pau – Coarraze - Nay | DV | ligne 650000 PK 215.7–198.9 : Double voie |
| Toulouse – Tarbes – Pau | Pau – Croix du Prince | VU | ligne 664000 PK 217.0–215.9 : Voie unique |
| Toulouse – Tarbes – Pau | Pessac – Biganos Facture | DV | ligne 655000 PK 39.3–7.0 : Double voie |
| Toulouse – Tarbes – Pau | Peyrehorade – Urt | VU | ligne 650000 PK 287.8–304.9 : Voie unique |
| Toulouse – Tarbes – Pau | Puyoô – Peyrehorade | VU | ligne 650000 PK 270.2–287.8 : Double voie / Voie unique |
| Toulouse – Tarbes – Pau | Saint-Gaudens – Boussens | DV | ligne 650000 PK 65.7–90.3 : Double voie |
| Toulouse – Tarbes – Pau | Saint-Jean-de-Luz - Ciboure – Les Deux Jumeaux | DV | ligne 655000 PK 220.4–230.2 : Double voie |
| Toulouse – Tarbes – Pau | Saint-Pé-de-Bigorre – Montaut Bétharram | DV | ligne 650000 PK 187.2–191.8 : Double voie |
| Toulouse – Tarbes – Pau | Sarrance – Lurbe-Saint-Christau | VU | ligne 664000 PK 259.6–268.8 : Régime en navette |
| Toulouse – Tarbes – Pau | Tarbes – Lourdes | DV | ligne 650000 PK 156.3–176.9 : Double voie |
| Toulouse – Tarbes – Pau | Tarbes – Tournay | DV | ligne 650000 PK 156.3–138.6 : Double voie |
| Toulouse – Tarbes – Pau | Tournay – Capvern | DV | ligne 650000 PK 138.6–126.0 : Double voie |
| Toulouse – Tarbes – Pau | Urt – Bayonne | VU | ligne 650000 PK 319.4–304.9 : Voie unique |
| Toulouse – Tarbes – Pau | Ychoux – Labouheyre | DV | ligne 655000 PK 88.9–75.5 : Double voie |

## Tronçons au régime inconnu (premiers cas, France entière)

- Genève Cornavin – Lancy-Pont-Rouge : gare absente de la liste des gares (171 fois)
- Lancy-Pont-Rouge – Genève Cornavin : gare absente de la liste des gares (171 fois)
- Lancy-Bachet – Lancy-Pont-Rouge : gare absente de la liste des gares (93 fois)
- Lancy-Pont-Rouge – Lancy-Bachet : gare absente de la liste des gares (93 fois)
- Lyon Perrache – Lyon Part Dieu : pas de ligne commune (85 fois)
- Lyon Part Dieu – Lyon Perrache : pas de ligne commune (85 fois)
- Genève Cornavin – Genève-Sécheron : gare absente de la liste des gares (80 fois)
- Genève-Sécheron – Genève Cornavin : gare absente de la liste des gares (80 fois)
- Genthod-Bellevue – Creux-de-Genthod : gare absente de la liste des gares (75 fois)
- Creux-de-Genthod – Versoix : gare absente de la liste des gares (75 fois)
- Versoix – Creux-de-Genthod : gare absente de la liste des gares (75 fois)
- Creux-de-Genthod – Genthod-Bellevue : gare absente de la liste des gares (75 fois)
- Genève-Sécheron – Chambésy : gare absente de la liste des gares (74 fois)
- Chambésy – Les Tuileries : gare absente de la liste des gares (74 fois)
- Les Tuileries – Chambésy : gare absente de la liste des gares (74 fois)
- Chambésy – Genève-Sécheron : gare absente de la liste des gares (74 fois)
- Pont-Céard – Mies : gare absente de la liste des gares (73 fois)
- Mies – Tannay : gare absente de la liste des gares (73 fois)
- Tannay – Mies : gare absente de la liste des gares (73 fois)
- Mies – Pont-Céard : gare absente de la liste des gares (73 fois)
- Chêne-Bourg – Annemasse : gare absente de la liste des gares (59 fois)
- Annemasse – Chêne-Bourg : gare absente de la liste des gares (59 fois)
- Roquebrune-Cap-Martin – Monaco-Monte-Carlo : gare absente de la liste des gares (42 fois)
- Monaco-Monte-Carlo – Roquebrune-Cap-Martin : gare absente de la liste des gares (42 fois)
- Cernay – Graffenwald : pas de ligne commune (41 fois)

## Toulouse – Foix – Latour-de-Carol · 2027-01-02

- **871400** (TER) Foix 05:57 → Toulouse Matabiau 07:12
  - croisement à Portet Saint-Simon 06:58–06:59 avec le 871461 (Toulouse Matabiau → Ax-les-Thermes, en gare 06:58–06:59) : on ne sait pas qui attend (même minute)
- **871450** (TER) Ax-les-Thermes 06:13 → Toulouse Matabiau 08:14
  - croisement à Saverdun 07:25–07:28 avec le 871461 (Toulouse Matabiau → Ax-les-Thermes, en gare 07:26–07:27) : le 871450 arrive le premier et attend
  - croisement à Portet Saint-Simon 08:00–08:01 avec le 871481 (Toulouse Matabiau → Latour-de-Carol - Enveitg, en gare 07:59–08:00) : le 871481 arrive le premier et attend
  - arrêt de 3 min à Auterive (07:41–07:44) en voie unique, sans croisement trouvé
- **871461** (TER) Toulouse Matabiau 06:46 → Ax-les-Thermes 08:40
  - croisement à Saverdun 07:26–07:27 avec le 871450 (Ax-les-Thermes → Toulouse Matabiau, en gare 07:25–07:28) : le 871450 arrive le premier et attend
  - croisement à Luzenac - Garanou 08:27–08:28 avec le 871470 (Latour-de-Carol - Enveitg → Toulouse Matabiau, en gare 08:26–08:29) : le 871470 arrive le premier et attend
- **871470** (TER) Latour-de-Carol - Enveitg 07:26 → Toulouse Matabiau 10:14
  - croisement à Luzenac - Garanou 08:26–08:29 avec le 871461 (Toulouse Matabiau → Ax-les-Thermes, en gare 08:27–08:28) : le 871470 arrive le premier et attend
  - croisement à Foix 09:00–09:02 avec le 871481 (Toulouse Matabiau → Latour-de-Carol - Enveitg, en gare 08:57–09:01) : le 871481 arrive le premier et attend
  - croisement à Saverdun 09:31–09:33 avec le 871453 (Toulouse Matabiau → Ax-les-Thermes, en gare 09:30–09:32) : le 871453 arrive le premier et attend
- **871481** (TER) Toulouse Matabiau 07:46 → Latour-de-Carol - Enveitg 10:29
  - croisement à Saverdun 08:28–08:29 avec le 871416 (Foix → Toulouse Matabiau, en gare 08:27–08:30) : le 871416 arrive le premier et attend
  - croisement à Foix 08:57–09:01 avec le 871470 (Latour-de-Carol - Enveitg → Toulouse Matabiau, en gare 09:00–09:02) : le 871481 arrive le premier et attend
- **871416** (TER) Foix 07:56 → Toulouse Matabiau 09:14
  - croisement à Saverdun 08:27–08:30 avec le 871481 (Toulouse Matabiau → Latour-de-Carol - Enveitg, en gare 08:28–08:29) : le 871416 arrive le premier et attend
  - croisement à Portet Saint-Simon 09:00–09:01 avec le 871453 (Toulouse Matabiau → Ax-les-Thermes, en gare 09:00–09:01) : on ne sait pas qui attend (même minute)
- **871453** (TER) Toulouse Matabiau 08:47 → Ax-les-Thermes 10:42
  - croisement à Portet Saint-Simon 09:00–09:01 avec le 871416 (Foix → Toulouse Matabiau, en gare 09:00–09:01) : on ne sait pas qui attend (même minute)
  - croisement à Saverdun 09:30–09:32 avec le 871470 (Latour-de-Carol - Enveitg → Toulouse Matabiau, en gare 09:31–09:33) : le 871453 arrive le premier et attend
  - croisement à Luzenac - Garanou 10:31–10:32 avec le 871460 (Ax-les-Thermes → Toulouse Matabiau, en gare 10:28–10:33) : le 871460 arrive le premier et attend
- **871460** (TER) Ax-les-Thermes 10:18 → Toulouse Matabiau 12:14
  - croisement à Luzenac - Garanou 10:28–10:33 avec le 871453 (Toulouse Matabiau → Ax-les-Thermes, en gare 10:31–10:32) : le 871460 arrive le premier et attend
  - croisement à Saverdun 11:30–11:32 avec le 871483 (Toulouse Matabiau → Latour-de-Carol - Enveitg, en gare 11:30–11:31) : on ne sait pas qui attend (même minute)
- **871480** (TER) Latour-de-Carol - Enveitg 10:32 → Toulouse Matabiau 13:15
  - croisement à Foix 12:00–12:02 avec le 871483 (Toulouse Matabiau → Latour-de-Carol - Enveitg, en gare 11:59–12:01) : le 871483 arrive le premier et attend
  - croisement à Portet Saint-Simon 13:01–13:02 avec le 871463 (Toulouse Matabiau → Ax-les-Thermes, en gare 13:00–13:01) : le 871463 arrive le premier et attend
- **871483** (TER) Toulouse Matabiau 10:46 → Latour-de-Carol - Enveitg 13:39
  - croisement à Saverdun 11:30–11:31 avec le 871460 (Ax-les-Thermes → Toulouse Matabiau, en gare 11:30–11:32) : on ne sait pas qui attend (même minute)
  - croisement à Foix 11:59–12:01 avec le 871480 (Latour-de-Carol - Enveitg → Toulouse Matabiau, en gare 12:00–12:02) : le 871483 arrive le premier et attend
  - croisement à Luzenac - Garanou 12:32–12:33 avec le 871464 (Ax-les-Thermes → Toulouse Matabiau, en gare 12:31–12:34) : le 871464 arrive le premier et attend
  - à vérifier : sens opposé au 871482 sur Porté-Puymorens – Latour-de-Carol - Enveitg (871483 13:19→13:39, 871482 13:12→13:29)
- **871464** (TER) Ax-les-Thermes 12:21 → Toulouse Matabiau 14:14
  - croisement à Luzenac - Garanou 12:31–12:34 avec le 871483 (Toulouse Matabiau → Latour-de-Carol - Enveitg, en gare 12:32–12:33) : le 871464 arrive le premier et attend
  - croisement à Saverdun 13:33–13:35 avec le 871463 (Toulouse Matabiau → Ax-les-Thermes, en gare 13:32–13:34) : le 871463 arrive le premier et attend
  - croisement à Portet Saint-Simon 14:00–14:01 avec le 871485 (Toulouse Matabiau → Latour-de-Carol - Enveitg, en gare 14:00–14:01) : on ne sait pas qui attend (même minute)
  - arrêt de 3 min à Foix (13:03–13:06) en voie unique, sans croisement trouvé
- **871463** (TER) Toulouse Matabiau 12:47 → Ax-les-Thermes 14:46
  - croisement à Portet Saint-Simon 13:00–13:01 avec le 871480 (Latour-de-Carol - Enveitg → Toulouse Matabiau, en gare 13:01–13:02) : le 871463 arrive le premier et attend
  - croisement à Saverdun 13:32–13:34 avec le 871464 (Ax-les-Thermes → Toulouse Matabiau, en gare 13:33–13:35) : le 871463 arrive le premier et attend
  - croisement à Luzenac - Garanou 14:33–14:35 avec le 871482 (Latour-de-Carol - Enveitg → Toulouse Matabiau, en gare 14:30–14:34) : le 871482 arrive le premier et attend
  - arrêt de 3 min à Foix (14:00–14:03) en voie unique, sans croisement trouvé
- **871482** (TER) Latour-de-Carol - Enveitg 13:12 → Toulouse Matabiau 16:14
  - croisement à Luzenac - Garanou 14:30–14:34 avec le 871463 (Toulouse Matabiau → Ax-les-Thermes, en gare 14:33–14:35) : le 871482 arrive le premier et attend
  - croisement à Foix 15:04–15:05 avec le 871485 (Toulouse Matabiau → Latour-de-Carol - Enveitg, en gare 15:01–15:06) : le 871485 arrive le premier et attend
  - croisement à Portet Saint-Simon 16:00–16:01 avec le 871477 (Toulouse Matabiau → Latour-de-Carol - Enveitg, en gare 15:59–16:00) : le 871477 arrive le premier et attend
  - à vérifier : sens opposé au 871483 sur Latour-de-Carol - Enveitg – Porté-Puymorens (871482 13:12→13:29, 871483 13:19→13:39)
  - arrêt de 4 min à Ax-les-Thermes (14:13–14:17) en voie unique, sans croisement trouvé
- **871485** (TER) Toulouse Matabiau 13:47 → Latour-de-Carol - Enveitg 16:39
  - croisement à Portet Saint-Simon 14:00–14:01 avec le 871464 (Ax-les-Thermes → Toulouse Matabiau, en gare 14:00–14:01) : on ne sait pas qui attend (même minute)
  - croisement à Foix 15:01–15:06 avec le 871482 (Latour-de-Carol - Enveitg → Toulouse Matabiau, en gare 15:04–15:05) : le 871485 arrive le premier et attend
  - croisement à Mérens-les-Vals 16:00–16:03 avec le 871484 (Latour-de-Carol - Enveitg → Toulouse Matabiau, en gare 16:01–16:02) : le 871485 arrive le premier et attend
- **871484** (TER) Latour-de-Carol - Enveitg 15:24 → Toulouse Matabiau 18:14
  - croisement à Mérens-les-Vals 16:01–16:02 avec le 871485 (Toulouse Matabiau → Latour-de-Carol - Enveitg, en gare 16:00–16:03) : le 871485 arrive le premier et attend
  - croisement à Foix 16:56–17:00 avec le 871477 (Toulouse Matabiau → Latour-de-Carol - Enveitg, en gare 16:58–16:59) : le 871484 arrive le premier et attend
  - croisement à Saverdun 17:29–17:32 avec le 871423 (Toulouse Matabiau → Foix, en gare 17:30–17:31) : le 871484 arrive le premier et attend
  - croisement à Portet Saint-Simon 18:00–18:01 avec le 871489 (Toulouse Matabiau → Latour-de-Carol - Enveitg, en gare 17:59–18:00) : le 871489 arrive le premier et attend
- **871477** (TER) Toulouse Matabiau 15:47 → Latour-de-Carol - Enveitg 18:37
  - croisement à Portet Saint-Simon 15:59–16:00 avec le 871482 (Latour-de-Carol - Enveitg → Toulouse Matabiau, en gare 16:00–16:01) : le 871477 arrive le premier et attend
  - croisement à Foix 16:58–16:59 avec le 871484 (Latour-de-Carol - Enveitg → Toulouse Matabiau, en gare 16:56–17:00) : le 871484 arrive le premier et attend
  - croisement à Luzenac - Garanou 17:29–17:30 avec le 871462 (Ax-les-Thermes → Toulouse Matabiau, en gare 17:28–17:31) : le 871462 arrive le premier et attend
  - croisement à Mérens-les-Vals 17:57–18:00 avec le 871486 (Latour-de-Carol - Enveitg → Toulouse Matabiau, en gare 17:59–18:01) : le 871477 arrive le premier et attend
  - croisement à Andorre l'Hospitalet 18:14–18:15 avec le 3970 (Latour-de-Carol - Enveitg → Paris Austerlitz, en gare 18:11–18:16) : le 3970 arrive le premier et attend
- **871423** (TER) Toulouse Matabiau 16:46 → Foix 18:00
  - croisement à Saverdun 17:30–17:31 avec le 871484 (Latour-de-Carol - Enveitg → Toulouse Matabiau, en gare 17:29–17:32) : le 871484 arrive le premier et attend
- **871462** (TER) Ax-les-Thermes 17:19 → Toulouse Matabiau 19:16
  - croisement à Luzenac - Garanou 17:28–17:31 avec le 871477 (Toulouse Matabiau → Latour-de-Carol - Enveitg, en gare 17:29–17:30) : le 871462 arrive le premier et attend
  - croisement à Saverdun 18:30–18:31 avec le 871489 (Toulouse Matabiau → Latour-de-Carol - Enveitg, en gare 18:29–18:32) : le 871489 arrive le premier et attend
  - croisement à Portet Saint-Simon 19:01–19:02 avec le 871425 (Toulouse Matabiau → Foix, en gare 19:00–19:01) : le 871425 arrive le premier et attend
- **871486** (TER) Latour-de-Carol - Enveitg 17:21 → Toulouse Matabiau 20:14
  - croisement à Mérens-les-Vals 17:59–18:01 avec le 871477 (Toulouse Matabiau → Latour-de-Carol - Enveitg, en gare 17:57–18:00) : le 871477 arrive le premier et attend
  - croisement à Foix 18:57–19:01 avec le 871489 (Toulouse Matabiau → Latour-de-Carol - Enveitg, en gare 18:59–19:00) : le 871486 arrive le premier et attend
  - croisement à Saverdun 19:30–19:32 avec le 871425 (Toulouse Matabiau → Foix, en gare 19:30–19:31) : on ne sait pas qui attend (même minute)
  - croisement à Portet Saint-Simon 20:00–20:01 avec le 871465 (Toulouse Matabiau → Ax-les-Thermes, en gare 20:00–20:01) : on ne sait pas qui attend (même minute)
- **3970** (Intercités de nuit) Latour-de-Carol - Enveitg 17:42 → Paris Austerlitz 07:16
  - croisement à Andorre l'Hospitalet 18:11–18:16 avec le 871477 (Toulouse Matabiau → Latour-de-Carol - Enveitg, en gare 18:14–18:15) : le 3970 arrive le premier et attend
  - croisement à Tarascon-sur-Ariège 19:14–19:17 avec le 871489 (Toulouse Matabiau → Latour-de-Carol - Enveitg, en gare 19:15–19:16) : le 3970 arrive le premier et attend
  - arrêt de 6 min à Auterive (20:14–20:20) en voie unique, sans croisement trouvé
  - arrêt de 103 min à Toulouse Matabiau (20:40–22:23) en voie unique, sans croisement trouvé
- **871489** (TER) Toulouse Matabiau 17:46 → Latour-de-Carol - Enveitg 20:30
  - croisement à Portet Saint-Simon 17:59–18:00 avec le 871484 (Latour-de-Carol - Enveitg → Toulouse Matabiau, en gare 18:00–18:01) : le 871489 arrive le premier et attend
  - croisement à Saverdun 18:29–18:32 avec le 871462 (Ax-les-Thermes → Toulouse Matabiau, en gare 18:30–18:31) : le 871489 arrive le premier et attend
  - croisement à Foix 18:59–19:00 avec le 871486 (Latour-de-Carol - Enveitg → Toulouse Matabiau, en gare 18:57–19:01) : le 871486 arrive le premier et attend
  - croisement à Tarascon-sur-Ariège 19:15–19:16 avec le 3970 (Latour-de-Carol - Enveitg → Paris Austerlitz, en gare 19:14–19:17) : le 3970 arrive le premier et attend
  - croisement à Luzenac - Garanou 19:30–19:31 avec le 871468 (Ax-les-Thermes → Toulouse Matabiau, en gare 19:29–19:32) : le 871468 arrive le premier et attend
- **871425** (TER) Toulouse Matabiau 18:46 → Foix 20:00
  - croisement à Portet Saint-Simon 19:00–19:01 avec le 871462 (Ax-les-Thermes → Toulouse Matabiau, en gare 19:01–19:02) : le 871425 arrive le premier et attend
  - croisement à Saverdun 19:30–19:31 avec le 871486 (Latour-de-Carol - Enveitg → Toulouse Matabiau, en gare 19:30–19:32) : on ne sait pas qui attend (même minute)
  - croisement à Pamiers 19:44–19:46 avec le 3970 (Latour-de-Carol - Enveitg → Paris Austerlitz, en gare 19:45–19:47) : le 871425 arrive le premier et attend
- **871468** (TER) Ax-les-Thermes 19:20 → Toulouse Matabiau 21:14
  - croisement à Luzenac - Garanou 19:29–19:32 avec le 871489 (Toulouse Matabiau → Latour-de-Carol - Enveitg, en gare 19:30–19:31) : le 871468 arrive le premier et attend
  - croisement à Saverdun 20:31–20:32 avec le 871465 (Toulouse Matabiau → Ax-les-Thermes, en gare 20:30–20:33) : le 871465 arrive le premier et attend
- **871465** (TER) Toulouse Matabiau 19:46 → Ax-les-Thermes 21:48
  - croisement à Portet Saint-Simon 20:00–20:01 avec le 871486 (Latour-de-Carol - Enveitg → Toulouse Matabiau, en gare 20:00–20:01) : on ne sait pas qui attend (même minute)
  - croisement à Auterive 20:18–20:19 avec le 3970 (Latour-de-Carol - Enveitg → Paris Austerlitz, en gare 20:14–20:20) : le 3970 arrive le premier et attend
  - croisement à Saverdun 20:30–20:33 avec le 871468 (Ax-les-Thermes → Toulouse Matabiau, en gare 20:31–20:32) : le 871465 arrive le premier et attend
- **3971** (Intercités de nuit) Paris Austerlitz 22:14 → Latour-de-Carol - Enveitg 10:10
  - arrêt de 32 min à Toulouse Matabiau (06:41–07:13) en voie unique, sans croisement trouvé
  - arrêt de 3 min à Auterive (07:40–07:43) en voie unique, sans croisement trouvé
  - arrêt de 3 min à Foix (08:25–08:28) en voie unique, sans croisement trouvé
  - arrêt de 3 min à Tarascon-sur-Ariège (08:44–08:47) en voie unique, sans croisement trouvé

## Montréjeau – Luchon · 2027-01-02

- **872820** (TER) Luchon 06:12 → Toulouse Matabiau 08:20
  - arrêt de 10 min à Montréjeau - Gourdan-Polignan (06:46–06:56) en voie unique, sans croisement trouvé
- **872823** (TER) Toulouse Matabiau 07:01 → Luchon 08:58
  - arrêt de 10 min à Montréjeau - Gourdan-Polignan (08:14–08:24) en voie unique, sans croisement trouvé
- **872882** (TER) Luchon 09:37 → Montréjeau - Gourdan-Polignan 10:12
- **872883** (TER) Montréjeau - Gourdan-Polignan 10:42 → Luchon 11:17
- **872884** (TER) Luchon 12:43 → Montréjeau - Gourdan-Polignan 13:18
- **872885** (TER) Montréjeau - Gourdan-Polignan 13:51 → Luchon 14:26
- **872886** (TER) Luchon 14:37 → Montréjeau - Gourdan-Polignan 15:12
- **872887** (TER) Montréjeau - Gourdan-Polignan 15:51 → Luchon 16:26
- **872824** (TER) Luchon 17:00 → Toulouse Matabiau 18:55
  - arrêt de 10 min à Montréjeau - Gourdan-Polignan (17:34–17:44) en voie unique, sans croisement trouvé
- **872825** (TER) Toulouse Matabiau 17:01 → Luchon 18:58
  - arrêt de 10 min à Montréjeau - Gourdan-Polignan (18:14–18:24) en voie unique, sans croisement trouvé
- **872890** (TER) Luchon 19:37 → Montréjeau - Gourdan-Polignan 20:12
- **872891** (TER) Montréjeau - Gourdan-Polignan 20:51 → Luchon 21:26

## Toulouse – Tarbes – Pau (contrôle : double voie jusqu’à Puyoô) · 2027-01-02

63 trains ; ci-dessous, seulement ceux qui ont un croisement ou un cas à vérifier.
- **867419** (TER) Pau 08:50 → Bedous 09:55
  - croisement à Oloron-Sainte-Marie 09:25–09:26 avec le 867422 (Bedous → Pau, en gare 09:25–09:30) : on ne sait pas qui attend (même minute)
- **867422** (TER) Bedous 08:56 → Pau 10:06
  - croisement à Oloron-Sainte-Marie 09:25–09:30 avec le 867419 (Pau → Bedous, en gare 09:25–09:26) : on ne sait pas qui attend (même minute)
- **867007** (TER) Pau 09:20 → Hendaye 11:23
  - arrêt de 12 min à Bayonne (10:32–10:44) en voie unique, sans croisement trouvé
- **14142** (Intercités) Hendaye 10:21 → Toulouse Matabiau 14:27
  - arrêt de 10 min à Bayonne (10:53–11:03) en voie unique, sans croisement trouvé
- **867423** (TER) Pau 11:59 → Bedous 13:04
  - croisement à Oloron-Sainte-Marie 12:34–12:35 avec le 867426 (Bedous → Pau, en gare 12:34–12:39) : on ne sait pas qui attend (même minute)
- **867426** (TER) Bedous 12:06 → Pau 13:15
  - croisement à Oloron-Sainte-Marie 12:34–12:39 avec le 867423 (Pau → Bedous, en gare 12:34–12:35) : on ne sait pas qui attend (même minute)
- **867427** (TER) Pau 14:34 → Bedous 15:39
  - croisement à Oloron-Sainte-Marie 15:09–15:10 avec le 867428 (Bedous → Pau, en gare 15:09–15:14) : on ne sait pas qui attend (même minute)
- **867428** (TER) Bedous 14:40 → Pau 15:50
  - croisement à Oloron-Sainte-Marie 15:09–15:14 avec le 867427 (Pau → Bedous, en gare 15:09–15:10) : on ne sait pas qui attend (même minute)
- **14157** (Intercités) Toulouse Matabiau 18:05 → Hendaye 22:22
  - arrêt de 14 min à Bayonne (21:34–21:48) en voie unique, sans croisement trouvé
- **867030** (TER) Hendaye 18:37 → Pau 20:35
  - arrêt de 11 min à Bayonne (19:13–19:24) en voie unique, sans croisement trouvé
- **867437** (TER) Pau 19:09 → Bedous 20:14
  - croisement à Oloron-Sainte-Marie 19:44–19:45 avec le 867442 (Bedous → Pau, en gare 19:44–19:49) : on ne sait pas qui attend (même minute)
- **867442** (TER) Bedous 19:16 → Pau 20:25
  - croisement à Oloron-Sainte-Marie 19:44–19:49 avec le 867437 (Pau → Bedous, en gare 19:44–19:45) : on ne sait pas qui attend (même minute)
- **3740** (Intercités de nuit) Tarbes 20:33 → Paris Austerlitz 07:03
  - arrêt de 3 min à Orthez (21:43–21:46) en voie unique, sans croisement trouvé
  - arrêt de 3 min à Bayonne (22:31–22:34) en voie unique, sans croisement trouvé
- **3731** (Intercités de nuit) Paris Austerlitz 21:41 → Tarbes 09:18
  - arrêt de 3 min à Bayonne (07:16–07:19) en voie unique, sans croisement trouvé
  - arrêt de 3 min à Orthez (08:05–08:08) en voie unique, sans croisement trouvé

Durée : 16 s.
