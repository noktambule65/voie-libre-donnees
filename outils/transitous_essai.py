#!/usr/bin/env python3
"""Essai léger de l'API Transitous (MOTIS 2), lancé une seule fois à la main.

But : vérifier si Voie libre pourrait retrouver un train par son numéro (départs d'une gare
à une heure donnée, puis parcours du train), et ce que contiennent les réponses
(voies, heures prévues et réelles, suppressions, gares desservies), avec leur poids.

Règles d'usage Transitous : https://transitous.org/api/ (essai léger permis avant la
publication du code ; chaque requête porte le nom de l'appli, sa version et un contact).
Une dizaine de requêtes au total, espacées de 2 secondes.
"""
import json, time, urllib.request, urllib.parse, urllib.error, datetime
from zoneinfo import ZoneInfo

BASE = "https://api.transitous.org"
UA = "VoieLibre/1.336 (essai leger avant publication; contact voielibreadc@gmail.com)"
PARIS = ZoneInfo("Europe/Paris")
GARES = {  # coordonnées déjà présentes dans Voie libre
    "Pau": (43.2917, -0.3696),
    "Tarbes": (43.2398, 0.0694),
    "Ax-les-Thermes": (42.7248, 1.8335),
    "Toulouse-Matabiau": (43.6115, 1.4536),
    "Luchon": (42.7973, 0.5966),
}
VERSIONS = ["v6", "v5", "v4"]
journal = []   # lignes du compte rendu
brut = {}      # extraits bruts pour contrôle
nb = 0


def appel(chemin, params):
    """Appelle /api/<version>/<chemin> en essayant v6 puis les versions précédentes."""
    global nb
    for v in VERSIONS:
        url = f"{BASE}/api/{v}/{chemin}?" + urllib.parse.urlencode(params)
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
        nb += 1
        try:
            with urllib.request.urlopen(req, timeout=40) as r:
                corps = r.read()
                time.sleep(2)
                return v, len(corps), json.loads(corps)
        except urllib.error.HTTPError as e:
            time.sleep(2)
            if e.code == 404 and v != VERSIONS[-1]:
                continue
            return v, 0, {"_erreur": f"HTTP {e.code}", "_texte": e.read()[:300].decode("utf-8", "replace")}
        except Exception as e:
            time.sleep(2)
            return v, 0, {"_erreur": repr(e)}
    return None, 0, {"_erreur": "aucune version"}


def hm(iso):
    if not iso:
        return "—"
    try:
        return datetime.datetime.fromisoformat(iso.replace("Z", "+00:00")).astimezone(PARIS).strftime("%d/%m %H:%M")
    except Exception:
        return iso


def ecart(prevu, reel):
    try:
        a = datetime.datetime.fromisoformat(prevu.replace("Z", "+00:00"))
        b = datetime.datetime.fromisoformat(reel.replace("Z", "+00:00"))
        m = round((b - a).total_seconds() / 60)
        return f"+{m}" if m > 0 else ("à l'heure" if m == 0 else str(m))
    except Exception:
        return "?"


def heure_utc(jour, hhmm):
    h, m = map(int, hhmm.split(":"))
    d = datetime.datetime(jour.year, jour.month, jour.day, h, m, tzinfo=PARIS)
    return d.astimezone(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def depart(gare, quand=None, n=8, arrivees=False, avec_arrets=False, titre=""):
    lat, lon = GARES[gare]
    p = {"center": f"{lat},{lon}", "radius": 300, "n": n}
    if quand:
        p["time"] = quand
    if arrivees:
        p["arriveBy"] = "true"
    if avec_arrets:
        p["fetchStops"] = "true"
    v, poids, o = appel("stoptimes", p)
    journal.append(f"\n## {titre or gare}\n")
    journal.append(f"Requête : départs{' (arrivées)' if arrivees else ''} de {gare}, API {v}, réponse {poids/1024:.1f} Ko")
    if "_erreur" in o:
        journal.append(f"ERREUR : {o['_erreur']} {o.get('_texte','')}")
        return o
    pl = o.get("place") or {}
    journal.append(f"Gare trouvée : {pl.get('name')} (identifiant {pl.get('stopId')})")
    for st in o.get("stopTimes", []):
        P = st.get("place") or {}
        prevu = P.get("scheduledArrival" if arrivees else "scheduledDeparture")
        reel = P.get("arrival" if arrivees else "departure")
        voie = P.get("track") or "—"
        voie_p = P.get("scheduledTrack") or "—"
        supp = " SUPPRIMÉ" if (st.get("cancelled") or st.get("tripCancelled")) else ""
        rt = "temps réel" if st.get("realTime") else "théorique"
        ligne = (f"- {st.get('displayName')} | n° {st.get('tripShortName')} | vers {st.get('headsign')} | "
                 f"prévu {hm(prevu)} | {'réel ' + hm(reel) + ' (' + ecart(prevu, reel) + ')' if st.get('realTime') else ''} {rt} | "
                 f"voie {voie} (prévue {voie_p}){supp}")
        if avec_arrets:
            suiv = st.get("nextStops") or st.get("previousStops") or []
            ligne += f" | {len(suiv)} gares suivantes : " + ", ".join((s.get('name') or '?') for s in suiv[:6]) + (" …" if len(suiv) > 6 else "")
        journal.append(ligne)
    return o


def parcours(trip_id, titre):
    v, poids, o = appel("trip", {"tripId": trip_id, "detailedLegs": "false"})
    journal.append(f"\n### Parcours : {titre}\n")
    journal.append(f"Requête : parcours du train, API {v}, réponse {poids/1024:.1f} Ko")
    if "_erreur" in o:
        journal.append(f"ERREUR : {o['_erreur']} {o.get('_texte','')}")
        return o
    for leg in o.get("legs", []):
        journal.append(f"Train : {leg.get('displayName')} n° {leg.get('tripShortName')} | "
                       f"{'temps réel' if leg.get('realTime') else 'théorique'}{' | SUPPRIMÉ' if leg.get('cancelled') else ''}")
        arrets = [leg.get("from") or {}] + (leg.get("intermediateStops") or []) + [leg.get("to") or {}]
        for P in arrets:
            pa, ra = P.get("scheduledArrival"), P.get("arrival")
            pd, rd = P.get("scheduledDeparture"), P.get("departure")
            h = hm(pd or pa)
            r = ""
            if leg.get("realTime") and (rd or ra):
                r = f" → réel {hm(rd or ra)} ({ecart(pd or pa, rd or ra)})"
            journal.append(f"  - {h}{r}  {P.get('name')}  voie {P.get('track') or '—'}{' SUPPRIMÉ' if P.get('cancelled') else ''}")
    return o


def premier(o, numero=None):
    for st in (o.get("stopTimes") or []):
        if numero is None or str(st.get("tripShortName")) == numero or numero in str(st.get("displayName")):
            return st
    return None


maintenant = datetime.datetime.now(PARIS)
demain = (maintenant + datetime.timedelta(days=1)).date()
journal.append(f"# Essai Transitous — {maintenant.strftime('%d/%m/%Y %H:%M')} (heure de Paris)")
journal.append(f"Identification envoyée : {UA}")

# 1-2. Retrouver un train par son numéro : TER 872732, Pau 06:58 demain → Toulouse
o = depart("Pau", heure_utc(demain, "06:45"), n=6, titre="Pau demain matin (recherche du TER 872732)")
st = premier(o, "872732")
brut["stoptimes_pau_exemple"] = (o.get("stopTimes") or [None])[0]
if st:
    journal.append(f"\n→ TER 872732 trouvé par son numéro (identifiant interne {st.get('tripId')})")
    t = parcours(st["tripId"], "TER 872732 de demain")
    brut["trip_872732"] = {k: v for k, v in t.items() if k != "legs"}
    if t.get("legs"):
        l0 = dict(t["legs"][0]); l0.pop("legGeometry", None)
        l0["intermediateStops"] = (l0.get("intermediateStops") or [])[:2]
        brut["trip_872732_leg0_extrait"] = l0
else:
    journal.append("\n→ TER 872732 NON trouvé dans les départs de Pau")

# 3. Pau maintenant (direct : retards, voies)
depart("Pau", None, n=10, titre="Pau maintenant (direct)")

# 4. Tarbes maintenant avec l'option expérimentale « gares suivantes »
o4 = depart("Tarbes", None, n=6, avec_arrets=True, titre="Tarbes maintenant, option « gares suivantes » (expérimentale)")

# 5-6. Ax-les-Thermes demain matin, puis parcours du premier train
o5 = depart("Ax-les-Thermes", heure_utc(demain, "07:00"), n=4, titre="Ax-les-Thermes demain matin")
st5 = premier(o5)
if st5:
    parcours(st5["tripId"], f"premier train d'Ax demain ({st5.get('displayName')})")

# 7. Luchon demain (ligne Montréjeau–Luchon)
depart("Luchon", heure_utc(demain, "07:00"), n=4, titre="Luchon demain matin")

# 8. Toulouse-Matabiau : arrivées maintenant
depart("Toulouse-Matabiau", None, n=10, arrivees=True, titre="Toulouse-Matabiau, arrivées maintenant")

journal.append(f"\n---\nNombre total de requêtes envoyées : {nb}")
open("mesures/transitous-essai.md", "w", encoding="utf-8").write("\n".join(journal) + "\n")
open("mesures/transitous-essai-brut.json", "w", encoding="utf-8").write(json.dumps(brut, ensure_ascii=False, indent=1))
print("\n".join(journal))
