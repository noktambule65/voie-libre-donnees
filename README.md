# voie-libre-donnees

Données publiques préparées pour l'appli **Voie libre** : horaires prévus des trains, gares desservies et voies
relevées dans les gares. Aucune donnée personnelle : seulement des horaires et des voies de trains.

Données SNCF (horaires prévus GTFS, temps réel SIRI ET Lite), licence ODbL. Trains d'autres opérateurs absents du
fichier SNCF : horaires Eurostar (Thalys compris), Renfe (AVE France-Espagne) et ZOU ! de Transdev Rail Sud
Intermétropole (Marseille–Toulon–Nice), publiés par les opérateurs sur transport.data.gouv.fr, Licence Ouverte 2.0
(date de chaque fichier notée dans `etat.json`).

## Fonctionnement

- `.github/workflows/nuit.yml`, passages à 22 h 13 et 23 h 13 (heure d'hiver), puis à 3 h 23, 4 h 23, 5 h 23,
  6 h 23, 9 h 17, 12 h 17 et 15 h 17 (GitHub les lance en ce moment avec 5 h 40 à 7 h 30 de retard) : lance
  `programme/nuit.py`, qui lit les horaires prévus SNCF (GTFS : trains et cars TER) et publie les fichiers ci-dessous
  sur la branche `pages`, servie par GitHub Pages à l'adresse https://noktambule65.github.io/voie-libre-donnees/
  (lue par Voie libre).
  - Le jour J n'est publié qu'avec le nouveau fichier SNCF, refait chaque nuit (il commence à la veille) : un passage
    qui trouve encore le fichier de la veille ne publie rien. À partir de 15 h, publication de secours avec le fichier
    de la veille, refaite dès que le nouveau arrive.
  - Garde-fou : un fichier dont un jour de la période (aujourd'hui et les 7 jours suivants) n'a aucun train ni car
    n'est pas publié (fichier qui s'arrête trop tôt ou presque vide) ; la tâche échoue (courriel de GitHub) et la
    publication précédente reste en ligne. Une baisse, même très forte (grève longue, intempéries, travaux), est
    publiée : les jours qui ont perdu plus de 10 % de leurs trains sont seulement signalés, dans le journal et sur la
    page de contrôle.
  - Lancement à la main : « forcer » publie tout de suite, sans attente ni contrôle ; « essai » télécharge, prépare
    et contrôle sans rien publier.
  - Trains d'autres opérateurs (`programme/etrangers.py`) : Eurostar, Renfe et ZOU ! (Transdev) sont lus chaque nuit
    et ajoutés aux horaires SNCF. Une source prête mais pas encore activée (`"actif": False`) n'est lue que par les
    essais sans publier (ZOU ! : en attente de la version 1.369 de l'appli, qui cite Transdev). Une source injoignable, illisible ou sans train dans la période est laissée de côté (journal, `etat.json`) :
    elle n'empêche jamais la publication. Seuls les trains qui s'arrêtent en France sont gardés ; un numéro déjà
    présent le même jour dans le fichier SNCF n'est pas ajouté (le fichier SNCF fait foi). Leurs gares sont rattachées
    aux gares du fichier SNCF (à moins de 400 m, ou de même nom à moins de 3 km) ; les autres (Londres, Amsterdam,
    Madrid…) prennent un code `eurostar:…` ou `renfe:…`, sans tableau à elles. Heures à l'heure locale de chaque gare
    (Londres : une heure de moins que Paris) ; arrêt où l'on peut seulement monter : sans arrivée, seulement
    descendre : sans départ. Les tronçons qu'une source publie en plus du trajet complet d'un train (Renfe : Figueres → Marseille en plus de
    Madrid → Marseille) sont retirés, pour ne pas le doubler dans les tableaux.
  - `etat.json` note l'empreinte et la première date du fichier SNCF utilisé, si c'était une publication de secours
    (`"frais":false`), le nombre de trains SNCF par jour (seuls comptés par les garde-fous), les fortes baisses
    (`"baisses"`) et, pour chaque source d'un autre opérateur, les trains ajoutés par jour, la date de son fichier ou la
    raison de son absence (`"etrangers"`).
- `programme/releve.py` (facultatif, pas lancé pour l'instant) : relevé des voies annoncées (flux SIRI ET Lite), pour
  des statistiques de voies habituelles.

## Fichiers publiés (branche `pages`, format 2)

Dates préparées : la veille (trains après minuit et trains de nuit), aujourd'hui et les 7 jours suivants. Heures au
format `HH:MM`, au-delà de 24:00 pour les passages après minuit.

- `t/<date>/<numéro sans ses 2 derniers chiffres>.json` : `{"v":2, "n":{numéro:[[ [code UIC, arrivée, départ], … ], …]},
  "c":[numéros des cars TER], "p":{numéro: type}, "g":{code UIC: nom}, "r":[codes UIC des simples arrêts de car]}`
  (exemple : le 872737 est dans `t/2026-12-19/8727.json`).
- `g/<code UIC>.json` : `{"v":2, "maj":date, "p":{date:[[arrivée, départ, numéro, origine, terminus, type], …]},
  "g":{code UIC: nom}}` (arrivée vide à l'origine, départ vide au terminus ; type : « TER », « Car TER »,
  « TGV INOUI », « Intercités », « Intercités de nuit », « OUIGO », « Eurostar », « AVE », « ZOU ! »…).
- `gares.json` : nom de chaque gare ; `etat.json` : date de publication ; `index.html` : page de contrôle.

## Autre hébergement (facultatif)

Voir `programme/INSTALLATION.md`.
