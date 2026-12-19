# Essai Train Nomade sncf.json

- lu le 2026-12-19 20:36:04 UTC en 0.7 s
- taille transmise : 0.12 Mo (encodage : gzip), décompressée : 0.83 Mo
- en-têtes : Content-Type=application/json; charset=utf-8, Cache-Control=public, max-age=30, Last-Modified=Sat, 19 Dec 2026 20:36:02 GMT, ETag=W/"1519505327f51b3fca6f88e306c99084"
- type racine : dict, clés de haut niveau : ['source', 'source_url', 'collecte_le', 'verifie_le', 'perime_apres', 'donnee_du', 'jour', 'flux', 'nb_trains', 'nb_annules', 'nb_non_suivis', 'nb_en_retard_5min', 'nb_a_l_heure', 'retard_median_s', 'retard_max_s']

- nombre d’entrées : 1079

## Train 3750
```json
{"p": "longDistance", "o": "87611004", "on": "Toulouse Matabiau", "de": "87547000", "dn": "Paris Austerlitz", "t": 1797703599, "r": 0, "ar": [{"s": "87611004", "d": 80580}, {"s": "87611244", "a": 82860, "d": 83100}, {"s": "87613356", "a": 83940, "d": 84060, "x": 1}, {"s": "87613000", "a": 85740, "d": 85860, "x": 1}, {"s": "87613141", "a": 87660, "d": 87780, "x": 1}, {"s": "87594333", "a": 88680, "d": 88800, "x": 1}, {"s": "87543017", "a": 108480, "d": 108780}, {"s": "87547000", "a": 112560}]}
```

## Train 3970
```json
{"p": "longDistance", "o": "87611483", "on": "Latour-de-Carol - Enveitg", "de": "87547000", "dn": "Paris Austerlitz", "t": 1797707066, "r": 0, "ar": [{"s": "87611483", "d": 63720, "rd": 600, "v": "1", "p": 1}, {"s": "87611509", "a": 64680, "d": 64800, "ra": 600, "rd": 600, "v": "U", "p": 1}, {"s": "87611517", "a": 65460, "d": 65760, "ra": 600, "rd": 600, "v": "2", "p": 1}, {"s": "87611525", "a": 66660, "d": 66780, "ra": 900, "rd": 300, "p": 1}, {"s": "87611533", "a": 67560, "d": 67680, "ra": 300, "rd": 300, "v": "1", "p": 1}, {"s": "87611558", "a": 68220, "d": 68280, "ra": 300, "rd": 300, "v": "1", "p": 1}, {"s": "87611574", "a": 68640, "d": 68700, "ra": 300, "rd": 300, "v": "1", "p": 1}, {"s": "87611590", "a": 69240, "d": 69420, "ra": 300, "rd": 300, "v": "2", "p": 1}, {"s": "87611616", "a": 70260, "d": 70380, "ra": 300, "rd": 300, "v": "1", "p": 1}, {"s": "87611343", "a": 71100, "d": 71220, "ra": 300, "rd": 300, "v": "2", "p": 1}, {"s": "87611368", "a": 72000, "d": 72120, "ra": 300, "rd": 300, "v": "1", "p": 1}, {"s": "87611384", "a": 72840, "d": 73200, "v": "2", "p": 1}, {"s": "87543017", "a": 108480, "d": 108780}, {"s": "87547000", "a": 112560}]}
```

## Train 14142
```json
absent
```

## Train 872884
```json
absent
```

## Exemple d’entrée (la première)
```json
["56", {"p": "longDistance", "o": "88140010", "on": "Bruxelles-Midi / Brussel-Zuid", "de": "87271007", "dn": "Paris Nord", "t": 1797711891, "r": 0, "ar": [{"s": "88140010", "d": 67080, "p": 1}, {"s": "88810000", "a": 69480, "d": 69720, "p": 1}, {"s": "87295600", "a": 71160, "d": 71400, "p": 1}, {"s": "87296004", "a": 73140, "d": 73320, "p": 1}, {"s": "87271007", "a": 77640, "v": "14", "p": 1}]}]
```

## Autres champs de la racine
```json
{"source": "SNCF, SIRI Lite estimated timetable (transport.data.gouv.fr, ODbL)", "source_url": "https://transport.data.gouv.fr/datasets/horaires-sncf", "collecte_le": "2026-12-19T21:36:00+01:00", "verifie_le": "2026-12-19T21:36:00+01:00", "perime_apres": "2026-12-19T21:49:44+01:00", "donnee_du": "2026-12-19T20:34:44.958Z", "jour": "2026-12-19", "flux": {"courses": 1115, "cars_bus_ignores": 36}, "nb_trains": 1079, "nb_annules": 31, "nb_non_suivis": 0, "nb_en_retard_5min": 126, "nb_a_l_heure": 804, "retard_median_s": 0, "retard_max_s": 20400, "nb_arrets_lisibles": 14294}
```
