# voie-libre-donnees

Données publiques préparées pour l'appli **Voie libre** : horaires prévus des trains, gares desservies et voies
relevées dans les gares. Aucune donnée personnelle : seulement des horaires et des voies de trains.

Données SNCF (horaires prévus GTFS, temps réel SIRI ET Lite), licence ODbL.

## Fonctionnement

- `programme/releve.py`, toutes les 30 minutes : lit le flux public SNCF des voies (SIRI ET Lite) et note, pour
  chaque train et chaque gare, la dernière voie annoncée de la journée.
- `programme/nuit.py`, chaque nuit : résume les relevés en statistiques depuis le dernier changement de service
  (2e dimanche de décembre), prépare les horaires prévus des 3 prochains jours, puis publie le tout sur la branche
  `pages` (servie par GitHub Pages).

## Fichiers publiés (branche `pages`)

- `t/<date>/<numéro sans ses 2 derniers chiffres>.json` : `{numéro: [[ [code UIC, arrivée, départ], … ], …]}`
  (exemple : le 872737 est dans `t/2026-12-18/8727.json` ; heures au-delà de 24:00 pour les trains après minuit).
- `g/<code UIC>.json` : passages prévus dans la gare (`[heure, numéro, terminus, "d"]`, ou `[heure d'arrivée, numéro, origine, "a"]` au terminus, par date) et voies relevées
  (`{numéro: {voie: nombre de jours}}`), depuis le début du service.
- `gares.json` : nom de chaque gare ; `etat.json` : date de publication et dernier relevé.
- `index.html` : page de contrôle.

## Installation sur l'hébergement

Voir `programme/INSTALLATION.md`.
