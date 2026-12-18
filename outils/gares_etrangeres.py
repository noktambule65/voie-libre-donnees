#!/usr/bin/env python3
"""Vérification unique : gares hors de France desservies par des trains du GTFS SNCF.

Pour chaque gare dont le numéro ne commence pas par 87 : nom, position, numéro à 8 chiffres, nombre de trains
(circulations du fichier), familles de trains (TER, TGV INOUI, Lyria…). Puis une lecture Train Nomade par gare
(une seule, espacées d'une seconde et demie), pour savoir si un tableau des départs serait possible dans Voie libre.
Écrit mesures/gares-etrangeres.tsv. Lancé à la main depuis GitHub, jamais en boucle.

Source : horaires SNCF (GTFS, licence ODbL)
  https://eu.ftp.opendatasoft.com/sncf/plandata/Export_OpenData_SNCF_GTFS_NewTripId.zip
"""
import csv, io, json, os, re, time, urllib.request, zipfile
from collections import Counter, defaultdict

URL_GTFS = "https://eu.ftp.opendatasoft.com/sncf/plandata/Export_OpenData_SNCF_GTFS_NewTripId.zip"
URL_TN = "https://api.trainnomade.fr/gare/{}.json"
SORTIE = os.path.join(os.path.dirname(__file__), "..", "mesures", "gares-etrangeres.tsv")
UA = {"User-Agent": "voie-libre-donnees (verification unique)"}


def lire(z, nom):
    with z.open(nom) as f:
        yield from csv.DictReader(io.TextIOWrapper(f, encoding="utf-8-sig"))


def main():
    req = urllib.request.Request(URL_GTFS, headers=UA)
    with urllib.request.urlopen(req, timeout=180) as r:
        z = zipfile.ZipFile(io.BytesIO(r.read()))
    print("fichiers :", z.namelist(), flush=True)

    aires, parent = {}, {}
    for s in lire(z, "stops.txt"):
        sid = s["stop_id"]
        if s.get("location_type") == "1" or sid.startswith("StopArea"):
            aires[sid] = s
        else:
            parent[sid] = s.get("parent_station") or ""
            if not parent[sid]:
                aires.setdefault(sid, s)

    def numero(aire_id):
        m = re.search(r"(\d{7,8})$", aire_id)
        return m.group(1) if m else ""

    trains = defaultdict(set)        # aire → trips
    familles = defaultdict(Counter)  # aire → familles (préfixe du StopPoint : « OCETrain TER- », « OCETGV INOUI- »…)
    for st in lire(z, "stop_times.txt"):
        sp = st["stop_id"]; a = parent.get(sp) or sp
        n = numero(a)
        if not n or n.startswith("87"):
            continue
        trains[a].add(st["trip_id"])
        m = re.match(r"StopPoint:OCE(.+?)-\d+$", sp)
        familles[a][m.group(1) if m else "?"] += 1

    lignes = []
    for a, t in sorted(trains.items(), key=lambda x: numero(x[0])):
        s = aires.get(a, {})
        lignes.append({"numero": numero(a), "nom": s.get("stop_name", ""), "lat": s.get("stop_lat", ""),
                       "lon": s.get("stop_lon", ""), "trains": len(t),
                       "familles": ", ".join(f for f, _ in familles[a].most_common())})
    print(len(lignes), "gares hors de France desservies", flush=True)

    for l in lignes:
        etat = ""
        try:
            req = urllib.request.Request(URL_TN.format(l["numero"]), headers=dict(UA, Accept="application/json"))
            with urllib.request.urlopen(req, timeout=15) as r:
                j = json.loads(r.read().decode("utf-8"))
            p = j.get("passages") if isinstance(j, dict) else None
            v = j.get("voieTrains") if isinstance(j, dict) else None
            etat = f"200 · {len(p) if isinstance(p, list) else '-'} passages · {len(v) if isinstance(v, list) else '-'} voies"
        except urllib.error.HTTPError as e:
            etat = f"{e.code}"
        except Exception as e:
            etat = type(e).__name__
        l["trainnomade"] = etat
        print(l, flush=True)
        time.sleep(1.5)

    os.makedirs(os.path.dirname(SORTIE), exist_ok=True)
    with open(SORTIE, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["numero", "nom", "lat", "lon", "trains", "familles", "trainnomade"], delimiter="\t")
        w.writeheader(); w.writerows(lignes)


if __name__ == "__main__":
    main()
