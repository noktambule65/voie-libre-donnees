#!/usr/bin/env python3
"""Mesure unique des flux publics SNCF (taille, structure, mémoire), pour préparer le programme de Voie libre.

Écrit un rapport lisible dans mesures/rapport.md et quelques exemples courts dans mesures/.
Lancé à la main depuis GitHub (essai de développement), jamais en boucle.

Sources (données SNCF, licence ODbL) :
  - horaires prévus (GTFS)        https://eu.ftp.opendatasoft.com/sncf/plandata/export-opendata-sncf-gtfs.zip
  - voies en temps réel (SIRI ET Lite, bêta)  https://proxy.transport.data.gouv.fr/resource/sncf-siri-lite-estimated-timetable
  - retards (GTFS-RT Trip Updates) https://proxy.transport.data.gouv.fr/resource/sncf-gtfs-rt-trip-updates
"""
import csv, gzip, io, json, os, resource, sys, time, urllib.request, zipfile
from collections import Counter, defaultdict
from datetime import datetime
from zoneinfo import ZoneInfo

URL_GTFS = "https://eu.ftp.opendatasoft.com/sncf/plandata/export-opendata-sncf-gtfs.zip"
URL_SIRI = "https://proxy.transport.data.gouv.fr/resource/sncf-siri-lite-estimated-timetable"
URL_RT = "https://proxy.transport.data.gouv.fr/resource/sncf-gtfs-rt-trip-updates"
TARBES = "87671008"          # code UIC de Tarbes, gare témoin
TRAINS_TEMOINS = ["872737", "872740", "872739", "14141", "8580"]
PARIS = ZoneInfo("Europe/Paris")
SORTIE = os.path.join(os.path.dirname(__file__), "..", "mesures")

lignes = []
def note(t=""):
    print(t, flush=True); lignes.append(t)

def ko(n): return f"{n/1024:,.0f} Ko".replace(",", " ")
def mem(): return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024  # Mo (Linux : ko)

def telecharger(url):
    req = urllib.request.Request(url, headers={"Accept-Encoding": "gzip", "User-Agent": "voie-libre-donnees (mesure unique)"})
    t0 = time.time()
    with urllib.request.urlopen(req, timeout=120) as r:
        brut = r.read(); enc = r.headers.get("Content-Encoding", ""); typ = r.headers.get("Content-Type", "")
    transfert = len(brut)
    if enc == "gzip": brut = gzip.decompress(brut)
    return brut, transfert, typ, enc, time.time() - t0

def chemins(o, p="", c=None, prof=0):
    """Compte les chemins de clés (structure), sans descendre trop loin."""
    if c is None: c = Counter()
    if prof > 12: return c
    if isinstance(o, dict):
        for k, v in o.items():
            q = f"{p}.{k}"; c[q] += 1; chemins(v, q, c, prof + 1)
    elif isinstance(o, list):
        for v in o[:400]: chemins(v, p + "[]", c, prof + 1)
    return c

def cles_voie(o, acc, p=""):
    if isinstance(o, dict):
        for k, v in o.items():
            q = f"{p}.{k}"
            if any(m in k for m in ("Platform", "Quay", "Voie", "Track")):
                acc[q].append(v)
            cles_voie(v, acc, q)
    elif isinstance(o, list):
        for v in o: cles_voie(v, acc, p + "[]")

def valeur(v):
    if isinstance(v, dict): return v.get("value", json.dumps(v, ensure_ascii=False)[:60])
    if isinstance(v, list): return valeur(v[0]) if v else ""
    return v

def gtfs():
    note("## 1. Horaires prévus (GTFS)\n")
    brut, tr, typ, enc, dt = telecharger(URL_GTFS)
    note(f"- Téléchargé : {ko(tr)} en {dt:.1f} s")
    z = zipfile.ZipFile(io.BytesIO(brut))
    for i in z.infolist(): note(f"  - {i.filename} : {ko(i.file_size)}")
    lire = lambda n: csv.DictReader(io.TextIOWrapper(z.open(n), encoding="utf-8-sig"))
    stops = {r["stop_id"]: r for r in lire("stops.txt")}
    trips = {r["trip_id"]: r for r in lire("trips.txt")}
    note(f"- {len(stops)} arrêts, {len(trips)} circulations (trips)")
    ex = next(iter(trips.values())); note(f"- Colonnes de trips.txt : {', '.join(ex.keys())}")
    note(f"- Exemple de trip : `{json.dumps(ex, ensure_ascii=False)[:300]}`")
    exs = next(iter(stops.values())); note(f"- Exemple d'arrêt : `{json.dumps(exs, ensure_ascii=False)[:300]}`")
    # calendrier : services actifs aujourd'hui
    auj = datetime.now(PARIS).strftime("%Y%m%d"); actifs = set()
    noms = z.namelist()
    if "calendar_dates.txt" in noms:
        for r in lire("calendar_dates.txt"):
            if r["date"] == auj and r.get("exception_type") == "1": actifs.add(r["service_id"])
    if "calendar.txt" in noms:
        jour = ["monday","tuesday","wednesday","thursday","friday","saturday","sunday"][datetime.now(PARIS).weekday()]
        for r in lire("calendar.txt"):
            if r["start_date"] <= auj <= r["end_date"] and r.get(jour) == "1": actifs.add(r["service_id"])
    note(f"- Services actifs aujourd'hui ({auj}) : {len(actifs)}")
    # arrêts des trains témoins aujourd'hui + départs de Tarbes
    temoins = defaultdict(list); tarbes = []
    m0 = mem(); n = 0
    for r in lire("stop_times.txt"):
        n += 1
        t = trips.get(r["trip_id"])
        if not t or t["service_id"] not in actifs: continue
        num = t.get("trip_short_name") or t.get("trip_headsign") or ""
        s = stops.get(r["stop_id"], {})
        if num in TRAINS_TEMOINS: temoins[num].append((int(r["stop_sequence"]), r["arrival_time"], r["departure_time"], s.get("stop_name", r["stop_id"]), r["stop_id"]))
        if TARBES in r["stop_id"]: tarbes.append((r["departure_time"], num, t.get("trip_headsign", "")))
    note(f"- stop_times.txt : {n} lignes lues ; mémoire max du programme : {mem():.0f} Mo")
    for num in TRAINS_TEMOINS:
        L = sorted(temoins.get(num, []))
        note(f"\n**Train {num} aujourd'hui** : " + (" → ".join(f"{x[3]} {x[2][:5]}" for x in L) if L else "absent des horaires du jour"))
        if L: note(f"  (code d'arrêt exemple : `{L[0][4]}`)")
    tarbes.sort()
    note(f"\n**Tarbes aujourd'hui** : {len(tarbes)} passages prévus. Premiers : " + ", ".join(f"{h[:5]} {num}" for h, num, _ in tarbes[:12]))

def siri():
    note("\n## 2. Voies en temps réel (SIRI ET Lite, bêta)\n")
    brut, tr, typ, enc, dt = telecharger(URL_SIRI)
    note(f"- Téléchargé : {ko(tr)} transférés (compression : {enc or 'aucune'}), {ko(len(brut))} une fois décompressé, en {dt:.1f} s ; type : {typ}")
    m0 = mem()
    try:
        d = json.loads(brut); forme = "JSON"
    except Exception as e:
        note(f"- Pas du JSON ({e}) ; début : `{brut[:300]!r}`"); return
    note(f"- Format : {forme} ; mémoire max après lecture complète : {mem():.0f} Mo (avant : {m0:.0f} Mo)")
    c = chemins(d)
    note("- Structure (chemins les plus fréquents) :")
    for k, v in c.most_common(45): note(f"  - `{k}` × {v}")
    acc = defaultdict(list); cles_voie(d, acc)
    note("- Champs qui ressemblent à une voie :")
    for k, L in acc.items():
        vals = [valeur(x) for x in L]; pleins = [v for v in vals if v not in ("", None)]
        note(f"  - `{k}` : {len(L)} fois, {len(pleins)} remplis ; exemples : {Counter(map(str, pleins)).most_common(8)}")
    # trajets qui passent à Tarbes
    texte = brut.decode("utf-8", "replace"); note(f"- « {TARBES} » apparaît {texte.count(TARBES)} fois ; « Tarbes » {texte.count('Tarbes')} fois")
    trajets = []
    def chercher(o):
        if isinstance(o, dict):
            if "EstimatedCalls" in o or "RecordedCalls" in o: trajets.append(o); return
            for v in o.values(): chercher(v)
        elif isinstance(o, list):
            for v in o: chercher(v)
    chercher(d); note(f"- Trajets (EstimatedVehicleJourney) : {len(trajets)}")
    passe = [t for t in trajets if TARBES in json.dumps(t)]
    note(f"- Dont passant par Tarbes : {len(passe)}")
    if passe:
        with open(os.path.join(SORTIE, "exemple-siri-tarbes.json"), "w") as f: json.dump(passe[:3], f, ensure_ascii=False, indent=1)
        note("- Trois exemples complets enregistrés dans `mesures/exemple-siri-tarbes.json`")
    elif trajets:
        with open(os.path.join(SORTIE, "exemple-siri.json"), "w") as f: json.dump(trajets[:2], f, ensure_ascii=False, indent=1)
        note("- Deux exemples enregistrés dans `mesures/exemple-siri.json`")
    numeros = Counter()
    for t in trajets:
        s = json.dumps({k: v for k, v in t.items() if k not in ("EstimatedCalls", "RecordedCalls")}, ensure_ascii=False)
        for num in TRAINS_TEMOINS:
            if num in s: numeros[num] += 1
    note(f"- Trains témoins retrouvés (hors arrêts) : {dict(numeros)}")

def rt():
    note("\n## 3. Retards (GTFS-RT Trip Updates)\n")
    brut, tr, typ, enc, dt = telecharger(URL_RT)
    note(f"- Téléchargé : {ko(tr)} transférés, {ko(len(brut))} décompressés, en {dt:.1f} s ; type : {typ}")

if __name__ == "__main__":
    os.makedirs(SORTIE, exist_ok=True)
    note(f"# Mesure des flux SNCF — {datetime.now(PARIS):%d/%m/%Y %H:%M} (heure de Paris)\n")
    for f in (siri, rt, gtfs):
        try: f()
        except Exception as e: note(f"\n**Erreur dans {f.__name__} : {e!r}**")
    note(f"\nMémoire max du programme : {mem():.0f} Mo")
    with open(os.path.join(SORTIE, "rapport.md"), "w") as fh: fh.write("\n".join(lignes) + "\n")
