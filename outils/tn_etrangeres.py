#!/usr/bin/env python3
"""Vérification unique : Train Nomade interrogé avec le numéro que Voie libre donne maintenant à chaque gare hors de
France (mesures/correspondances-etrangeres.json). Une lecture par gare, espacées d'une seconde et demie.
Sortie : mesures/tn-etrangeres.tsv. Lancé à la main."""
import csv, json, os, time, urllib.error, urllib.request
from datetime import datetime
from zoneinfo import ZoneInfo
ICI = os.path.join(os.path.dirname(__file__), "..", "mesures")
UA = {"User-Agent": "voie-libre-donnees (verification unique)", "Accept": "application/json"}
T = json.load(open(os.path.join(ICI, "correspondances-etrangeres.json"), encoding="utf-8"))
vus, out = set(), []
heure = datetime.now(ZoneInfo("Europe/Paris")).strftime("%d/%m %H:%M")
for x in T:
    if x["numero"] in vus: continue
    vus.add(x["numero"])
    etat, dep, arr = "", 0, 0
    for essai in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request("https://api.trainnomade.fr/gare/%s.json" % x["numero"], headers=UA), timeout=15) as r:
                j = json.loads(r.read().decode("utf-8"))
            p = j.get("passages") or []
            dep = sum(1 for q in p if q.get("d") is not None); arr = sum(1 for q in p if q.get("a") is not None)
            etat = "ok"; break
        except urllib.error.HTTPError as e:
            etat = str(e.code); break
        except Exception as e:
            etat = type(e).__name__; time.sleep(3)
    l = {"code": x["code"], "nom": x["nom"], "numero": x["numero"], "etat": etat, "departs": dep, "arrivees": arr, "heure": heure}
    print(l, flush=True); out.append(l); time.sleep(1.5)
with open(os.path.join(ICI, "tn-etrangeres.tsv"), "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0]), delimiter="\t"); w.writeheader(); w.writerows(out)
