#!/usr/bin/env python3
"""Derniers essais avant décision (lancé une seule fois à la main).

A. Solution « fichiers maison » : le GTFS SNCF contient-il les cars TER ? Quelle taille font les
   fichiers par gare et par train fabriqués par programme/nuit.py (sans rien publier) ?
B. Transitous : poids d'une page « façon Carto Tchoo » (trains + cars, gares suivantes, tri SNCF)
   à Tarbes et à Toulouse, et arrivées « à venir » (3 requêtes, règles https://transitous.org/api/).
"""
import os, sys, io, csv, json, gzip, time, zipfile, tempfile, statistics, resource, datetime, urllib.request, urllib.parse
from collections import Counter
from zoneinfo import ZoneInfo

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ETAT = tempfile.mkdtemp(prefix="vld-essai-")
os.environ["VLD_ETAT"] = ETAT
sys.path.insert(0, os.path.join(RACINE, "programme"))
PARIS = ZoneInfo("Europe/Paris")
GARES = {"87671008": "Tarbes", "87672006": "Pau", "87611004": "Toulouse Matabiau",
         "87611236": "Luchon", "87671339": "Lourdes"}
A, B = [], []
auj = datetime.datetime.now(PARIS)
A.append(f"# Essai de la solution « fichiers maison » — {auj:%d/%m/%Y %H:%M}\n")

# ---------- A1. téléchargement du GTFS SNCF et cars TER ----------
from commun import URL_GTFS, telecharger, uic            # noqa: E402
t0 = time.time()
donnees = telecharger(URL_GTFS)
chemin = os.path.join(ETAT, "gtfs.zip")
open(chemin, "wb").write(donnees)
os.environ["VLD_GTFS_FICHIER"] = chemin
A.append(f"GTFS SNCF téléchargé : {len(donnees)/1024:.0f} Ko en {time.time()-t0:.1f} s\n")
z = zipfile.ZipFile(io.BytesIO(donnees))
lire = lambda n: csv.DictReader(io.TextIOWrapper(z.open(n), encoding="utf-8-sig"))
types = {r["route_id"]: r.get("route_type", "?") for r in lire("routes.txt")}
A.append("## Cars TER dans le GTFS SNCF\n")
A.append("Lignes par type (0 tram, 1 métro, 2 train, 3 car/bus) : " + ", ".join(f"type {k} : {v}" for k, v in sorted(Counter(types.values()).items())))
trips = list(lire("trips.txt"))
par_type = Counter(types.get(t["route_id"], "?") for t in trips)
A.append("Circulations par type : " + ", ".join(f"type {k} : {v}" for k, v in sorted(par_type.items())))
cherche = {"95472", "95473", "95476", "95477"}
trouves = [t for t in trips if (t.get("trip_short_name") or t.get("trip_headsign") or "").strip() in cherche]
ids = {t["trip_id"] for t in trouves}
A.append(f"Cars TER de Luchon (95472, 95473, 95476, 95477) : {len(trouves)} circulations trouvées, "
         f"types {sorted({types.get(t['route_id'], '?') for t in trouves})}")
if trouves:
    A.append(f"Exemple d'identifiant : `{trouves[0]['trip_id'][:90]}`")
noms = {r["stop_id"]: r["stop_name"] for r in lire("stops.txt")}
prefixes = Counter(s.split("-")[0] for s in noms if s.startswith("StopPoint:"))
A.append("Familles d'arrêts : " + ", ".join(f"{k} : {v}" for k, v in prefixes.most_common(8)))
arr = {}
for r in lire("stop_times.txt"):
    if r["trip_id"] in ids:
        arr.setdefault(r["trip_id"], []).append((int(r["stop_sequence"]), noms.get(r["stop_id"], r["stop_id"]), r["departure_time"][:5]))
for tid, L in list(arr.items())[:2]:
    L.sort()
    num = next((t.get("trip_short_name") or t.get("trip_headsign")) for t in trouves if t["trip_id"] == tid)
    A.append(f"- {num} : " + " → ".join(f"{n} {h}" for _, n, h in L))

# ---------- A2. fabrication des fichiers (sans publier) ----------
import nuit                                              # noqa: E402
sys.argv = ["nuit.py", "--sans-publier"]
t0 = time.time()
code = nuit.main()
duree = time.time() - t0
mem = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024
site = os.path.join(ETAT, "site")
A.append(f"\n## Fichiers fabriqués (non publiés)\n")
A.append(f"Programme de nuit : code {code}, {duree:.0f} s, mémoire max {mem:.0f} Mo")
tailles, tailles_gz, parties = [], [], Counter()
for d, _, fs in os.walk(site):
    for f in fs:
        p = os.path.join(d, f); b = open(p, "rb").read()
        tailles.append(len(b)); tailles_gz.append(len(gzip.compress(b)))
        parties[os.path.relpath(p, site).split(os.sep)[0]] += 1
A.append(f"Total : {len(tailles)} fichiers, {sum(tailles)/1024/1024:.1f} Mo ({sum(tailles_gz)/1024/1024:.1f} Mo compressés) — "
         + ", ".join(f"{k} : {v}" for k, v in parties.items()))
for rep in ("t", "g"):
    L = []
    for d, _, fs in os.walk(os.path.join(site, rep)):
        L += [os.path.getsize(os.path.join(d, f)) for f in fs]
    if L:
        A.append(f"Fichiers « {rep} » : {len(L)}, médiane {statistics.median(L)/1024:.1f} Ko, plus gros {max(L)/1024:.0f} Ko")
jours = sorted(os.listdir(os.path.join(site, "t"))) if os.path.isdir(os.path.join(site, "t")) else []
A.append(f"Dates préparées : {', '.join(jours)}")
for u, n in GARES.items():
    p = os.path.join(site, "g", u + ".json")
    if os.path.exists(p):
        b = open(p, "rb").read(); o = json.loads(b)
        nb = {d: len(v) for d, v in o.get("passages", {}).items()}
        A.append(f"- Gare {n} : {len(b)/1024:.1f} Ko ({len(gzip.compress(b))/1024:.1f} Ko compressé), passages par jour {nb}")
    else:
        A.append(f"- Gare {n} : pas de fichier")
if jours:
    for k in ("8727", "954", "8728"):
        p = os.path.join(site, "t", jours[0], k + ".json")
        if os.path.exists(p):
            b = open(p, "rb").read(); o = json.loads(b)
            A.append(f"- Fichier trains {k}xx du {jours[0]} : {len(b)/1024:.1f} Ko ({len(gzip.compress(b))/1024:.1f} Ko compressé), {len(o)} numéros")
    p = os.path.join(site, "t", jours[0], "954.json")
    if os.path.exists(p):
        o = json.load(open(p)); g = json.load(open(os.path.join(site, "gares.json")))
        for num in ("95472",):
            for L in o.get(num, [])[:1]:
                A.append(f"- Car TER {num} dans nos fichiers : " + " → ".join(f"{g.get(x[0], x[0])} {x[2] or x[1]}" for x in L))
open(os.path.join(RACINE, "mesures", "solution1.md"), "w", encoding="utf-8").write("\n".join(A) + "\n")
print("\n".join(A))

# ---------- B. Transitous : page façon Carto Tchoo ----------
UA = "VoieLibre/1.336 (essai leger avant publication; contact voielibreadc@gmail.com)"
TRAINS = "HIGHSPEED_RAIL,LONG_DISTANCE,NIGHT_RAIL,REGIONAL_RAIL,SUBURBAN"
COORD = {"Tarbes": "43.2398,0.0694", "Toulouse-Matabiau": "43.6115,1.4536"}
B.append(f"# Transitous : page façon Carto Tchoo — {datetime.datetime.now(PARIS):%d/%m/%Y %H:%M}\n")
jour = datetime.datetime.now(PARIS).date()
t7 = datetime.datetime(jour.year, jour.month, jour.day, 7, 0, tzinfo=PARIS).astimezone(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def hm(iso):
    try: return datetime.datetime.fromisoformat(iso.replace("Z", "+00:00")).astimezone(PARIS).strftime("%H:%M")
    except Exception: return "—"


def appel(p):
    url = "https://api.transitous.org/api/v6/stoptimes?" + urllib.parse.urlencode(p, safe=",")
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"}), timeout=60) as r:
        c = r.read()
    time.sleep(2)
    return len(c), json.loads(c)


for gare, n in (("Tarbes", 40), ("Toulouse-Matabiau", 60)):
    poids, o = appel({"center": COORD[gare], "radius": 300, "n": n, "time": t7, "mode": TRAINS + ",BUS,COACH",
                      "withAlerts": "false", "fetchStops": "true"})
    sts = o.get("stopTimes", [])
    garde = [s for s in sts if "horaires-sncf" in (s.get("tripId") or "")]
    B.append(f"## {gare}, à partir de 07:00, trains + cars, gares suivantes\n")
    B.append(f"Réponse : {poids/1024:.0f} Ko, {len(sts)} passages, {len(garde)} gardés après tri SNCF")
    if garde:
        B.append(f"Période couverte par les passages gardés : {hm(garde[0]['place'].get('scheduledDeparture'))} → {hm(garde[-1]['place'].get('scheduledDeparture'))}")
    for s in garde[:12]:
        sorte = "CAR TER" if "ROUTIER" in s.get("tripId", "") else "train"
        suiv = s.get("nextStops") or []
        B.append(f"- {hm(s['place'].get('scheduledDeparture'))} {s.get('displayName')} ({sorte}) vers {(s.get('tripTo') or {}).get('name')} | "
                 + " • ".join(f"{x.get('name')} {hm(x.get('scheduledArrival') or x.get('scheduledDeparture'))}" for x in suiv[:5]) + (" …" if len(suiv) > 5 else ""))
    B.append("")

poids, o = appel({"center": COORD["Toulouse-Matabiau"], "radius": 300, "n": 8, "time": t7, "mode": TRAINS,
                  "arriveBy": "true", "direction": "LATER", "withAlerts": "false"})
B.append("## Toulouse-Matabiau, arrivées avec direction=LATER à partir de 07:00\n")
B.append(f"Réponse : {poids/1024:.0f} Ko — heures : " + ", ".join(hm((s.get('place') or {}).get('scheduledArrival')) for s in o.get("stopTimes", [])))
B.append("\nRequêtes Transitous : 3")
open(os.path.join(RACINE, "mesures", "transitous-page.md"), "w", encoding="utf-8").write("\n".join(B) + "\n")
print("\n".join(B))
