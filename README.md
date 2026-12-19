# voie-libre-donnees

Données publiques préparées pour l'appli **Voie libre** : horaires prévus des trains, gares desservies et voies
relevées dans les gares. Aucune donnée personnelle : seulement des horaires et des voies de trains.

Données SNCF (horaires prévus GTFS, temps réel SIRI ET Lite), licence ODbL.

## Fonctionnement

- `.github/workflows/nuit.yml`, chaque nuit vers 3 h 30 (rattrapages à 4 h 30, 5 h 30 et 6 h 30 si besoin, et un nouvel essai 5 min après un échec) : lance `programme/nuit.py`, qui lit les horaires prévus SNCF
  (GTFS : trains et cars TER) et publie les fichiers ci-dessous sur la branche `pages`, servie par GitHub Pages à
  l'adresse https://noktambule65.github.io/voie-libre-donnees/ (lue par Voie libre).
- `programme/releve.py` (facultatif, pas lancé pour l'instant) : relevé des voies annoncées (flux SIRI ET Lite), pour
  des statistiques de voies habituelles.

## Fichiers publiés (branche `pages`, format 2)

Dates préparées : la veille (trains après minuit et trains de nuit), aujourd'hui et les 2 jours suivants. Heures au
format `HH:MM`, au-delà de 24:00 pour les passages après minuit.

- `t/<date>/<numéro sans ses 2 derniers chiffres>.json` : `{"v":2, "n":{numéro:[[ [code UIC, arrivée, départ], … ], …]},
  "c":[numéros des cars TER], "p":{numéro: type}, "g":{code UIC: nom}, "r":[codes UIC des simples arrêts de car]}`
  (exemple : le 872737 est dans `t/2026-12-19/8727.json`).
- `g/<code UIC>.json` : `{"v":2, "maj":date, "p":{date:[[arrivée, départ, numéro, origine, terminus, type], …]},
  "g":{code UIC: nom}}` (arrivée vide à l'origine, départ vide au terminus ; type : « TER », « Car TER »,
  « TGV INOUI », « Intercités », « Intercités de nuit », « OUIGO »…).
- `gares.json` : nom de chaque gare ; `etat.json` : date de publication ; `index.html` : page de contrôle.

## Autre hébergement (facultatif)

Voir `programme/INSTALLATION.md`.
