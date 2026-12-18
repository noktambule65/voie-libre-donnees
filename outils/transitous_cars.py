#!/usr/bin/env python3
"""Troisième essai léger de l'API Transitous : les cars TER viennent-ils du fichier SNCF ?

Deux requêtes (Luchon et Tarbes, demain matin, trains et bus), puis tri : on ne garde que les
passages dont l'identifiant indique le fichier des horaires SNCF (« horaires-sncf »).
Règles d'usage : https://transitous.org/api/
"""
import json, time, urllib.request, urllib.parse, datetime
from zoneinfo import ZoneInfo

BASE = "https://api.transitous.org/api/v6/stoptimes"
UA = "VoieLibre/1.336 (essai leger avant publication; contact voielibreadc@gmail.com)"
PARIS = ZoneInfo("Europe/Paris")
MODES = "HIGHSPEED_RAIL,LONG_DISTANCE,NIGHT_RAIL,REGIONAL_RAIL,SUBURBAN,BUS,COACH"
GARES = {"Luchon": (42.7973, 0.5966, "08:00", 10), "Tarbes": (43.2398, 0.0694, "06:00", 20)}
journal = []
maintenant = datetime.datetime.now(PARIS)
demain = (maintenant + datetime.timedelta(days=1)).date()
journal.append(f"# Essai cars TER — {maintenant.strftime('%d/%m/%Y %H:%M')}")

for gare, (lat, lon, hhmm, n) in GARES.items():
    h, m = map(int, hhmm.split(":"))
    quand = datetime.datetime(demain.year, demain.month, demain.day, h, m, tzinfo=PARIS).astimezone(datetime.timezone.utc)
    p = {"center": f"{lat},{lon}", "radius": 300, "n": n, "mode": MODES, "withAlerts": "false",
         "time": quand.strftime("%Y-%m-%dT%H:%M:%SZ")}
    url = BASE + "?" + urllib.parse.urlencode(p, safe=",")
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"}), timeout=40) as r:
        corps = r.read()
    time.sleep(2)
    sts = json.loads(corps).get("stopTimes", [])
    garde = [s for s in sts if "horaires-sncf" in (s.get("tripId") or "")]
    journal.append(f"\n## {gare}, demain à partir de {hhmm}, trains et bus\n")
    journal.append(f"Réponse : {len(corps)/1024:.1f} Ko, {len(sts)} passages, dont {len(garde)} du fichier SNCF")
    for s in sts:
        P = s.get("place") or {}
        tid = s.get("tripId") or ""
        sncf = "horaires-sncf" in tid
        fichier = tid.split("_", 2)[2].split("_FR:")[0] if tid.count("_") >= 2 else "?"
        journal.append(f"- {'GARDÉ ' if sncf else 'écarté'} | "
                       f"{datetime.datetime.fromisoformat(P.get('scheduledDeparture','').replace('Z','+00:00')).astimezone(PARIS).strftime('%H:%M') if P.get('scheduledDeparture') else '—'} "
                       f"{s.get('displayName')} ({s.get('mode')}, {s.get('agencyName')}) vers {(s.get('tripTo') or {}).get('name')} "
                       f"| fichier : {fichier} | identifiant : {tid[-60:]}")

open("mesures/transitous-cars.md", "w", encoding="utf-8").write("\n".join(journal) + "\n")
print("\n".join(journal))
