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

URLS_GTFS = ["https://eu.ftp.opendatasoft.com/sncf/plandata/Export_OpenData_SNCF_GTFS_NewTripId.zip",
             "https://eu.ftp.opendatasoft.com/sncf/plandata/export-opendata-sncf-gtfs.zip"]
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
    for u in URLS_GTFS:
        try: gtfs1(u)
        except Exception as e: note(f"\n**Erreur pour {u} : {e!r}**")

def gtfs1(url):
    note(f"\n## 1. Horaires prévus (GTFS) — {url.rsplit('/',1)[-1]}\n")
    brut, tr, typ, enc, dt = telecharger(url)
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
        tete = z.open("calendar_dates.txt").read(300).decode("utf-8", "replace").splitlines()[:3]
        note(f"- Début de calendar_dates.txt : `{' | '.join(tete)}`")
        dates = Counter(); typ = Counter()
        for r in lire("calendar_dates.txt"):
            r = {k.strip(): (v or "").strip() for k, v in r.items()}
            dates[r.get("date", "")] += 1; typ[r.get("exception_type", "")] += 1
            if r.get("date") == auj and r.get("exception_type") == "1": actifs.add(r["service_id"])
        note(f"- calendar_dates : {sum(dates.values())} lignes, dates de {min(dates)} à {max(dates)}, types {dict(typ)}, aujourd'hui {dates.get(auj, 0)} lignes")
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
        num = (t.get("trip_short_name") or t.get("trip_headsign") or "").strip()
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
    import xml.etree.ElementTree as ET
    note("\n## 2. Voies en temps réel (SIRI ET Lite, bêta)\n")
    brut, tr, typ, enc, dt = telecharger(URL_SIRI)
    note(f"- Téléchargé : {ko(tr)} transférés (compression : {enc or 'aucune'}), {ko(len(brut))} une fois décompressé, en {dt:.1f} s ; type : {typ}")
    m0 = mem(); t0 = time.time(); now = datetime.now(PARIS)
    loc = lambda tag: tag.rsplit("}", 1)[-1]
    chem = Counter(); pile = []; nj = 0; ncalls = 0; voies = Counter(); exemples = []; temoins = Counter()
    champs_trajet = Counter(); avance = []; statuts = Counter(); appels_tarbes = []
    def txt(e, nom):
        for x in e.iter():
            if loc(x.tag) == nom and x.text: return x.text.strip()
        return ""
    for ev, e in ET.iterparse(io.BytesIO(brut), events=("start", "end")):
        if ev == "start":
            pile.append(loc(e.tag))
            if len(pile) <= 12: chem["/".join(pile[2:])] += 1
            continue
        nom = pile.pop()
        if nom != "EstimatedVehicleJourney": continue
        nj += 1
        for c in e:
            if loc(c.tag) not in ("EstimatedCalls", "RecordedCalls"): champs_trajet[f"{loc(c.tag)}={(c.text or '').strip()[:40]}" if nj <= 2 else loc(c.tag)] += 1
        entete = " ".join((x.text or "") for x in e.iter() if loc(x.tag) not in ("EstimatedCall", "RecordedCall") and x.text)
        for num in TRAINS_TEMOINS:
            if num in entete: temoins[num] += 1
        passe = False
        for call in e.iter():
            if loc(call.tag) not in ("EstimatedCall", "RecordedCall"): continue
            ncalls += 1; sp = txt(call, "StopPointRef")
            for k in ("ArrivalPlatformName", "DeparturePlatformName", "ArrivalStopAssignment", "DepartureStopAssignment"):
                v = txt(call, k)
                if v: voies[k] += 1
            for k in ("DepartureStatus", "ArrivalStatus"):
                v = txt(call, k)
                if v: statuts[f"{k}={v}"] += 1
            dp = txt(call, "DeparturePlatformName"); ad = txt(call, "AimedDepartureTime")
            if dp and ad:
                try: avance.append((datetime.fromisoformat(ad.replace("Z", "+00:00")) - now).total_seconds() / 60)
                except Exception: pass
            if TARBES in sp:
                passe = True
                appels_tarbes.append((ad or txt(call, "AimedArrivalTime"), entete[:80], dp or txt(call, "ArrivalPlatformName"), txt(call, "DepartureStatus")))
        if passe and len(exemples) < 3: exemples.append(ET.tostring(e, encoding="unicode"))
        e.clear()
    note(f"- Lecture au fil de l'eau : {time.time()-t0:.1f} s ; mémoire max : {mem():.0f} Mo (avant : {m0:.0f} Mo)")
    note(f"- {nj} trajets, {ncalls} arrêts")
    note("- Structure (chemins les plus fréquents) :")
    for k, v in chem.most_common(40): note(f"  - `{k}` × {v}")
    note("- Champs d'un trajet (2 premiers avec valeur) : " + ", ".join(f"`{k}`×{v}" for k, v in champs_trajet.most_common(30)))
    note(f"- Arrêts avec voie : {dict(voies)}")
    note(f"- Statuts : {dict(statuts.most_common(12))}")
    if avance:
        avance.sort(); n = len(avance)
        note(f"- Voie de départ connue pour des départs prévus entre {avance[0]:.0f} et {avance[-1]:.0f} min par rapport à maintenant (médiane {avance[n//2]:.0f}, 90 % avant {avance[int(n*0.9)]:.0f} min)")
    note(f"- Trains témoins retrouvés : {dict(temoins)}")
    appels_tarbes.sort()
    note(f"- Passages à Tarbes dans le flux : {len(appels_tarbes)}")
    for a in appels_tarbes[:15]: note(f"  - {a[0][11:16]} · {a[1]} · voie {a[2] or '?'} {a[3]}")
    if exemples:
        with open(os.path.join(SORTIE, "exemple-siri-tarbes.xml"), "w") as f: f.write("\n\n".join(exemples))
        note("- Exemples complets enregistrés dans `mesures/exemple-siri-tarbes.xml`")

def rt():
    note("\n## 3. Retards (GTFS-RT Trip Updates)\n")
    brut, tr, typ, enc, dt = telecharger(URL_RT)
    note(f"- Téléchargé : {ko(tr)} transférés, {ko(len(brut))} décompressés, en {dt:.1f} s ; type : {typ}")

def frequence(tours=11, pause=60):
    """Lit le flux des voies toutes les minutes pendant 10 min : à quelle fréquence change-t-il ?"""
    import hashlib, xml.etree.ElementTree as ET
    note("## Fréquence de mise à jour du flux des voies (SIRI ET Lite)\n")
    loc = lambda t: t.rsplit("}", 1)[-1]
    prec = None
    for i in range(tours):
        t0 = time.time()
        req = urllib.request.Request(URL_SIRI, headers={"User-Agent": "voie-libre-donnees (mesure unique)"})
        with urllib.request.urlopen(req, timeout=120) as r:
            brut = r.read(); h = {k: r.headers.get(k, "") for k in ("Last-Modified", "ETag", "Cache-Control", "Age", "Expires", "Date")}
        voies, plus_recent = {}, ""
        for ev, e in ET.iterparse(io.BytesIO(brut), events=("end",)):
            if loc(e.tag) != "EstimatedVehicleJourney": continue
            nums = [x.text for x in e.iter() if loc(x.tag) == "TrainNumberRef"]
            ra = next((x.text for x in e if loc(x.tag) == "RecordedAtTime"), "") or ""
            plus_recent = max(plus_recent, ra)
            for c in e.iter():
                if loc(c.tag) not in ("RecordedCall", "EstimatedCall"): continue
                u = next((x.text for x in c if loc(x.tag) == "StopPointRef"), "")
                v = next((x.text for x in c if loc(x.tag) in ("DeparturePlatformName", "ArrivalPlatformName")), "")
                d = next((x.text for x in c if loc(x.tag) in ("ExpectedDepartureTime", "ExpectedArrivalTime")), "")
                for n in nums: voies[(n, u)] = (v, d)
            e.clear()
        empreinte = hashlib.md5(brut).hexdigest()[:8]
        if prec is None:
            diff = "—"
        else:
            nv = sum(1 for k, x in voies.items() if k in prec and x[0] != prec[k][0])
            nr = sum(1 for k, x in voies.items() if k in prec and x[1] != prec[k][1])
            nn = sum(1 for k in voies if k not in prec)
            diff = f"{nn} arrêts nouveaux, {nv} voies changées, {nr} heures prévues changées"
        note(f"- {datetime.now(PARIS):%H:%M:%S} · {ko(len(brut))} · empreinte {empreinte} · trajet le plus récent {plus_recent[11:19]} · {diff} · en-têtes {h}")
        prec = voies
        if i < tours - 1: time.sleep(max(0, pause - (time.time() - t0)))

if __name__ == "__main__" and "--frequence" in sys.argv:
    os.makedirs(SORTIE, exist_ok=True); frequence()
    with open(os.path.join(SORTIE, "frequence.md"), "w") as fh: fh.write("\n".join(lignes) + "\n")
    sys.exit(0)

if __name__ == "__main__":
    os.makedirs(SORTIE, exist_ok=True)
    note(f"# Mesure des flux SNCF — {datetime.now(PARIS):%d/%m/%Y %H:%M} (heure de Paris)\n")
    for f in ((gtfs,) if "--gtfs" in sys.argv else (siri, rt, gtfs)):
        try: f()
        except Exception as e: note(f"\n**Erreur dans {f.__name__} : {e!r}**")
    note(f"\nMémoire max du programme : {mem():.0f} Mo")
    with open(os.path.join(SORTIE, "rapport.md"), "w") as fh: fh.write("\n".join(lignes) + "\n")
