#!/usr/bin/env python3
"""Vérification unique : pour les gares hors de France que Voie libre connaît sans coordonnées, position trouvée par
leur nom comme le fait l'appli (Open-Meteo, count=1, language=fr, nom sans parenthèses), comparée à la position SNCF.
Puis Train Nomade pour les trois gares étrangères auxquelles l'appli prête un numéro commençant par 87.
Entrée : mesures/correspondances-etrangeres.json ; sortie : mesures/geocodage-etrangeres.tsv. Lancé à la main.
"""
import csv, json, math, os, time, urllib.error, urllib.parse, urllib.request
ICI = os.path.join(os.path.dirname(__file__), "..", "mesures")
UA = {"User-Agent": "voie-libre-donnees (verification unique)"}

def dist(a, b, c, d):
    return 6371 * 2 * math.asin(math.sqrt(math.sin(math.radians(c - a) / 2) ** 2 + math.cos(math.radians(a)) * math.cos(math.radians(c)) * math.sin(math.radians(d - b) / 2) ** 2))

def json_de(url):
    for essai in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=15) as r:
                return json.loads(r.read().decode("utf-8"))
        except urllib.error.URLError:
            if essai == 3: raise
            time.sleep(3 + 3 * essai)

T = json.load(open(os.path.join(ICI, "correspondances-etrangeres.json"), encoding="utf-8"))
out = []
for x in T:
    if x["coord"]:
        continue
    v, d = None, ""
    try:
        j = json_de("https://geocoding-api.open-meteo.com/v1/search?count=1&language=fr&name=" + urllib.parse.quote(x["recherche"]))
        v = (j.get("results") or [None])[0]
    except Exception as e:
        d = type(e).__name__
    if v:
        d = round(dist(v["latitude"], v["longitude"], x["lat"], x["lon"]), 1)
    ligne = {"code": x["code"], "recherche": x["recherche"], "trouve": (v or {}).get("name", "") + " (" + (v or {}).get("country_code", "") + ", " + (v or {}).get("admin1", "") + ")" if v else "rien",
             "ecart_km": d}
    print(ligne, flush=True); out.append(ligne); time.sleep(1.2)
with open(os.path.join(ICI, "geocodage-etrangeres.tsv"), "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["code", "recherche", "trouve", "ecart_km"], delimiter="\t"); w.writeheader(); w.writerows(out)

for n in ["87745901", "85010017", "87598219", "87187930"]:
    try:
        j = json_de("https://api.trainnomade.fr/gare/%s.json" % n)
        p = j.get("passages") if isinstance(j, dict) else None
        print("Train Nomade", n, ":", len(p) if isinstance(p, list) else "?", "passages", "·", (j.get("nom") or j.get("name") or "") if isinstance(j, dict) else "", flush=True)
    except Exception as e:
        print("Train Nomade", n, ":", getattr(e, "code", type(e).__name__), flush=True)
    time.sleep(1.5)
