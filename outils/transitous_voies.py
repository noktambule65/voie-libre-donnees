#!/usr/bin/env python3
"""Essai en journée : voies données par Transitous comparées à celles de Train Nomade, pour les mêmes trains.

Pau, Tarbes, Toulouse-Matabiau, maintenant. 3 requêtes Transitous (trains seulement) + 3 requêtes Train Nomade.
Règles Transitous : https://transitous.org/api/
"""
import json, time, datetime, urllib.request, urllib.parse
from zoneinfo import ZoneInfo

PARIS = ZoneInfo("Europe/Paris")
UA = "VoieLibre/1.336 (essai leger avant publication; contact voielibreadc@gmail.com)"
TRAINS = "HIGHSPEED_RAIL,LONG_DISTANCE,NIGHT_RAIL,REGIONAL_RAIL,SUBURBAN"
GARES = [("Pau", "87672006", "43.2917,-0.3696"), ("Tarbes", "87671008", "43.2398,0.0694"),
         ("Toulouse Matabiau", "87611004", "43.6115,1.4536")]
J = [f"# Voies en journée : Transitous et Train Nomade — {datetime.datetime.now(PARIS):%d/%m/%Y %H:%M}\n"]


def lire(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"}), timeout=60) as r:
        c = r.read()
    time.sleep(2)
    return json.loads(c)


def hm(iso):
    try: return datetime.datetime.fromisoformat(iso.replace("Z", "+00:00")).astimezone(PARIS).strftime("%H:%M")
    except Exception: return "—"


total = {"communs": 0, "voie_tn": 0, "voie_tr": 0, "egales": 0, "differentes": 0}
for nom, code, coord in GARES:
    tr = lire("https://api.transitous.org/api/v6/stoptimes?" + urllib.parse.urlencode(
        {"center": coord, "radius": 300, "n": 15, "mode": TRAINS, "withAlerts": "false"}, safe=","))
    try:
        tn = lire(f"https://api.trainnomade.fr/gare/{code}.json")
    except Exception as e:
        tn = {"passages": []}; J.append(f"Train Nomade {nom} : erreur {e!r}")
    voies_tn = {}
    for p in tn.get("passages", []) if isinstance(tn, dict) else []:
        if isinstance(p, dict) and p.get("n"):
            voies_tn.setdefault(str(p["n"]), p.get("v") or "")
    J.append(f"## {nom}\n")
    J.append("| Heure | Train | Voie Transitous | Voie Train Nomade |")
    J.append("|---|---|---|---|")
    for s in tr.get("stopTimes", []):
        num = str(s.get("tripShortName") or "")
        P = s.get("place") or {}
        v_tr = P.get("track") or ""
        present = num in voies_tn
        v_tn = voies_tn.get(num, "")
        if present:
            total["communs"] += 1
            if v_tn: total["voie_tn"] += 1
            if v_tr: total["voie_tr"] += 1
            if v_tn and v_tr: total["egales" if v_tn == v_tr else "differentes"] += 1
        J.append(f"| {hm(P.get('scheduledDeparture'))} | {s.get('displayName')} | {v_tr or '—'} | {(v_tn or '—') if present else 'absent'} |")
    J.append("")
J.append(f"**Bilan** sur les trains présents des deux côtés : {total['communs']} trains ; voie donnée par Train Nomade : "
         f"{total['voie_tn']} ; par Transitous : {total['voie_tr']} ; voies identiques : {total['egales']} ; différentes : {total['differentes']}")
J.append("\nRequêtes : 3 Transitous, 3 Train Nomade")
open("mesures/transitous-voies.md", "w", encoding="utf-8").write("\n".join(J) + "\n")
print("\n".join(J))
