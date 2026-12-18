#!/usr/bin/env python3
"""Deuxième essai léger de l'API Transitous : filtre « trains seulement » sur les départs.

Compare le poids et le contenu des réponses avec et sans filtre (paramètre `mode`),
et sans les messages d'alerte (`withAlerts=false`). Sept requêtes, espacées de 2 s,
identifiées comme le premier essai (règles : https://transitous.org/api/).
"""
import json, time, urllib.request, urllib.parse, urllib.error, datetime
from zoneinfo import ZoneInfo

BASE = "https://api.transitous.org/api/v6/stoptimes"
UA = "VoieLibre/1.336 (essai leger avant publication; contact voielibreadc@gmail.com)"
PARIS = ZoneInfo("Europe/Paris")
GARES = {
    "Pau": (43.2917, -0.3696),
    "Tarbes": (43.2398, 0.0694),
    "Ax-les-Thermes": (42.7248, 1.8335),
    "Toulouse-Matabiau": (43.6115, 1.4536),
    "Luchon": (42.7973, 0.5966),
}
# RAIL comprend aussi le métro (SUBWAY) : on liste donc les seuls types de trains.
TRAINS = "HIGHSPEED_RAIL,LONG_DISTANCE,NIGHT_RAIL,REGIONAL_RAIL,SUBURBAN"
journal, nb = [], 0


def hm(iso):
    try:
        return datetime.datetime.fromisoformat(iso.replace("Z", "+00:00")).astimezone(PARIS).strftime("%d/%m %H:%M")
    except Exception:
        return "—"


def heure_utc(jour, hhmm):
    h, m = map(int, hhmm.split(":"))
    return datetime.datetime(jour.year, jour.month, jour.day, h, m, tzinfo=PARIS).astimezone(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def essai(titre, gare, mode=None, quand=None, n=6, arrivees=False, alertes=True, arrets=False):
    global nb
    lat, lon = GARES[gare]
    p = {"center": f"{lat},{lon}", "radius": 300, "n": n}
    if mode: p["mode"] = mode
    if quand: p["time"] = quand
    if arrivees: p["arriveBy"] = "true"
    if not alertes: p["withAlerts"] = "false"
    if arrets: p["fetchStops"] = "true"
    url = BASE + "?" + urllib.parse.urlencode(p, safe=",")
    nb += 1
    journal.append(f"\n## {titre}\n")
    journal.append(f"Paramètres : {', '.join(k + '=' + str(v) for k, v in p.items() if k not in ('center', 'radius'))}")
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"}), timeout=40) as r:
            corps = r.read()
    except urllib.error.HTTPError as e:
        journal.append(f"ERREUR HTTP {e.code} : {e.read()[:300].decode('utf-8', 'replace')}")
        time.sleep(2); return
    except Exception as e:
        journal.append(f"ERREUR : {e!r}"); time.sleep(2); return
    time.sleep(2)
    o = json.loads(corps)
    sts = o.get("stopTimes", [])
    journal.append(f"Réponse : {len(corps)/1024:.1f} Ko, {len(sts)} passages")
    for st in sts:
        P = st.get("place") or {}
        prevu = P.get("scheduledArrival" if arrivees else "scheduledDeparture")
        reel = P.get("arrival" if arrivees else "departure")
        fin = st.get("tripFrom" if arrivees else "tripTo") or {}
        ligne = (f"- {hm(prevu)} {st.get('displayName')} ({st.get('mode')}, {st.get('agencyName')}) "
                 f"{'de' if arrivees else 'vers'} {fin.get('name')} | voie {P.get('track') or '—'}"
                 f"{' | réel ' + hm(reel) if st.get('realTime') else ''}"
                 f"{' | SUPPRIMÉ' if st.get('cancelled') or st.get('tripCancelled') else ''}")
        if arrets:
            ligne += f" | {len(st.get('nextStops') or st.get('previousStops') or [])} gares"
        journal.append(ligne)


maintenant = datetime.datetime.now(PARIS)
demain = (maintenant + datetime.timedelta(days=1)).date()
journal.append(f"# Essai du filtre « trains seulement » — {maintenant.strftime('%d/%m/%Y %H:%M')}")

essai("Toulouse-Matabiau, arrivées, filtre RAIL (comprend le métro)", "Toulouse-Matabiau", mode="RAIL", arrivees=True, n=8)
essai("Toulouse-Matabiau, arrivées, trains seulement", "Toulouse-Matabiau", mode=TRAINS, arrivees=True, n=8)
essai("Toulouse-Matabiau, arrivées, trains seulement, sans alertes", "Toulouse-Matabiau", mode=TRAINS, arrivees=True, n=8, alertes=False)
essai("Pau demain matin, trains seulement, sans alertes", "Pau", mode=TRAINS, quand=heure_utc(demain, "06:00"), n=6, alertes=False)
essai("Tarbes demain matin, trains seulement, sans alertes, avec gares suivantes", "Tarbes", mode=TRAINS, quand=heure_utc(demain, "06:00"), n=6, alertes=False, arrets=True)
essai("Ax-les-Thermes demain matin, trains seulement, sans alertes", "Ax-les-Thermes", mode=TRAINS, quand=heure_utc(demain, "06:00"), n=4, alertes=False)
essai("Luchon demain, sans filtre (pour voir qui exploite les cars)", "Luchon", quand=heure_utc(demain, "06:00"), n=8, alertes=False)

journal.append(f"\n---\nNombre total de requêtes : {nb}")
open("mesures/transitous-filtre.md", "w", encoding="utf-8").write("\n".join(journal) + "\n")
print("\n".join(journal))
