#!/usr/bin/env python3
"""Mesure ponctuelle, sans rien publier : Trenitalia France publie-t-il quelque part les numéros de ses trains (temps
réel, horaires) et la vraie destination des trains vers l'Italie ? Le direct (Train Nomade) montre-t-il ces trains ?
Écrit mesures/trenitalia.md."""
import csv, gzip, io, json, os, re, sys, time, urllib.request, zipfile
from collections import Counter, defaultdict
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "programme"))
from commun import maintenant

RT = "https://proxy.transport.data.gouv.fr/resource/trenitalia-gtfs-rt"
GTFS = "https://www.data.gouv.fr/api/1/datasets/r/bdecea2c-ebc9-4f22-812d-927e4a2e4bad"
TN = "https://api.trainnomade.fr/gare/"
UA_TN = "VoieLibre/mesure (voie-libre-donnees ; contact voielibreadc@gmail.com)"
TEMOINS = {"87686006": "Paris Gare de Lyon", "87723197": "Lyon Part-Dieu", "87742007": "Modane"}
L = ["# Trenitalia France : numéros des trains, destinations, direct", "", f"Mesuré le {maintenant():%Y-%m-%d %H:%M}, sans rien publier.", ""]


def lire(url, ua="voie-libre-donnees mesure"):
    req = urllib.request.Request(url, headers={"User-Agent": ua, "Accept-Encoding": "gzip"})
    with urllib.request.urlopen(req, timeout=90) as r:
        b = r.read(); return gzip.decompress(b) if r.headers.get("Content-Encoding") == "gzip" else b


# ---- protobuf sans bibliothèque : champs (numéro, type, valeur) d'un message ----
def varint(b, i):
    r = s = 0
    while True:
        c = b[i]; i += 1; r |= (c & 0x7F) << s; s += 7
        if c < 0x80: return r, i


def champs(b):
    i, n, out = 0, len(b), []
    while i < n:
        k, i = varint(b, i); f, t = k >> 3, k & 7
        if f == 0: raise ValueError("champ 0")
        if t == 0: v, i = varint(b, i)
        elif t == 1: v = int.from_bytes(b[i:i + 8], "little"); i += 8
        elif t == 2:
            l, i = varint(b, i); v = b[i:i + l]; i += l
        elif t == 5: v = int.from_bytes(b[i:i + 4], "little"); i += 4
        else: raise ValueError(f"type {t}")
        if i > n: raise ValueError("dépassement")
        out.append((f, t, v))
    return out


# noms des champs GTFS-RT utiles (FeedEntity, TripUpdate, TripDescriptor, VehicleDescriptor, StopTimeUpdate…)
NOMS = {"": {1: "en-tête", 2: "entité"}, "entité": {1: "id", 2: "supprimée", 3: "trajet", 4: "véhicule_pos", 5: "alerte"},
        "trajet": {1: "trip", 2: "arrêt", 3: "véhicule", 4: "horodatage", 5: "retard"},
        "véhicule_pos": {1: "trip", 2: "position", 8: "véhicule", 3: "stop_sequence", 7: "stop_id"},
        "trip": {1: "trip_id", 2: "start_time", 3: "start_date", 4: "schedule_relationship", 5: "route_id", 6: "direction_id"},
        "véhicule": {1: "id", 2: "label", 3: "license_plate"},
        "arrêt": {1: "stop_sequence", 2: "arrivée", 3: "départ", 4: "stop_id", 5: "schedule_relationship"},
        "arrivée": {1: "delay", 2: "time", 3: "uncertainty"}, "départ": {1: "delay", 2: "time", 3: "uncertainty"}}


def aplatir(b, chemin="", nom="", out=None, prof=0):
    """[(chemin, valeur)] : messages imbriqués dépliés, textes lisibles gardés, nombres entiers tels quels."""
    out = [] if out is None else out
    for f, t, v in champs(b):
        n = NOMS.get(nom, {}).get(f, str(f)); c = f"{chemin}.{n}" if chemin else n
        if t == 2:
            sous = None
            if prof < 8 and v:
                try: sous = champs(v)
                except (ValueError, IndexError): sous = None
            txt = None
            try: txt = v.decode("utf-8")
            except UnicodeDecodeError: pass
            if txt is not None and (sous is None or (txt.isprintable() and len(txt) < 80 and not any(ord(x) < 32 for x in txt))):
                out.append((c, txt))
            elif sous is not None: aplatir(v, c, n, out, prof + 1)
            else: out.append((c, f"<{len(v)} octets>"))
        else: out.append((c, v))
    return out


def p_temps_reel():
    L.append("## Temps réel de Trenitalia (GTFS-RT)")
    try: b = lire(RT)
    except Exception as e: L.append(f"Illisible : {e}"); return None
    tete, entites = None, []
    for f, t, v in champs(b):
        if f == 1: tete = v
        elif f == 2: entites.append(v)
    L.append(f"- {len(b)} octets, {len(entites)} entités")
    if tete:
        L.append("- en-tête : " + ", ".join(f"{c}={v}" for c, v in aplatir(tete, "", "")))
    vals = defaultdict(Counter); tid = set(); arrets = Counter(); nombres = Counter()
    for e in entites:
        for c, v in aplatir(e, "", "entité"):
            vals[c][v] += 1
            if c.endswith("trip.trip_id"): tid.add(str(v))
            if c.endswith("arrêt.stop_id"): arrets[str(v)] += 1
            for m in re.findall(r"(?<!\d)\d{4}(?!\d)", str(v)) if isinstance(v, str) else []: nombres[(c, m)] += 1
    L.append("- champs rencontrés (nombre de valeurs différentes, exemples) :")
    for c in sorted(vals):
        ex = [str(x) for x, _ in vals[c].most_common(6)]
        L.append(f"  - `{c}` : {len(vals[c])} · " + ", ".join(f"`{x[:40]}`" for x in ex))
    L.append("- nombres à 4 chiffres dans des textes (champ : nombre) : "
             + (", ".join(f"`{c}` {m}" for (c, m), _ in nombres.most_common(20)) or "aucun"))
    for i, e in enumerate(entites[:3]):
        L.append(f"- entité {i + 1} en entier : " + " · ".join(f"{c}={v}" for c, v in aplatir(e, "", "entité"))[:1500])
    return {"trip_ids": tid, "stops": arrets}


def p_horaires(rt):
    L.append(""); L.append("## Fichier d'horaires de Trenitalia (GTFS)")
    try: z = zipfile.ZipFile(io.BytesIO(lire(GTFS)))
    except Exception as e: L.append(f"Illisible : {e}"); return
    lit = lambda n: [{(k or "").strip(): (v or "").strip() for k, v in r.items() if isinstance(k, str) and isinstance(v, str)}
                     for r in csv.DictReader(io.TextIOWrapper(z.open(n), encoding="utf-8-sig"))] if n in z.namelist() else []
    L.append("- fichiers : " + ", ".join(f"{n} ({z.getinfo(n).file_size} o)" for n in z.namelist()))
    for n in z.namelist():
        with z.open(n) as f: tete = f.readline().decode("utf-8-sig", "replace").strip()
        L.append(f"  - `{n}` : {tete[:200]}")
    stops = {s["stop_id"]: s.get("stop_name", "") for s in lit("stops.txt")}
    routes = lit("routes.txt"); trips = lit("trips.txt")
    L.append("- lignes : " + " ; ".join(f"`{r.get('route_id')}` {r.get('route_short_name', '')} « {r.get('route_long_name', '')} »" for r in routes)[:2500])
    L.append("- exemples de trajets : " + " ; ".join(", ".join(f"{k}={v}" for k, v in t.items()) for t in trips[:4]))
    st = defaultdict(list)
    for r in lit("stop_times.txt"): st[r.get("trip_id")].append(r)
    bouts = Counter()
    for t in trips:
        a = sorted(st.get(t.get("trip_id"), []), key=lambda r: float(r.get("stop_sequence") or 0))
        if a: bouts[(stops.get(a[0]["stop_id"], a[0]["stop_id"]), stops.get(a[-1]["stop_id"], a[-1]["stop_id"]), t.get("route_id"))] += 1
    L.append("- origine → terminus des trajets (ligne : nombre) : " + " ; ".join(f"{o} → {d} (`{r}` : {n})" for (o, d, r), n in bouts.most_common(30)))
    for f in ("feed_info.txt", "agency.txt"):
        for r in lit(f)[:2]: L.append(f"- {f} : " + ", ".join(f"{k}={v}" for k, v in r.items()))
    if rt:
        ids = {t.get("trip_id") for t in trips}
        com = rt["trip_ids"] & ids
        L.append(f"- trip_id du temps réel retrouvés dans le fichier d'horaires : {len(com)} sur {len(rt['trip_ids'])}"
                 + (f" (exemples absents : {', '.join(sorted(rt['trip_ids'] - ids)[:6])})" if rt["trip_ids"] - ids else ""))
        L.append("- arrêts du temps réel : " + ", ".join(f"`{s}` {stops.get(s, '(absent du fichier)')} ×{n}" for s, n in rt["stops"].most_common(25)))


def p_direct():
    L.append(""); L.append("## Le direct (Train Nomade) montre-t-il des trains Trenitalia ?")
    for code, nom in TEMOINS.items():
        try:
            P = [p for p in (json.loads(lire(TN + code + ".json", UA_TN)).get("passages") or []) if isinstance(p, dict)]
        except Exception as e:
            L.append(f"- {nom} : illisible ({e})"); time.sleep(2); continue
        cles = Counter(k for p in P for k in p)
        tr = [p for p in P if re.search(r"trenitalia|frecciarossa|\bfr\b", json.dumps(p, ensure_ascii=False), re.I)]
        L.append(f"- {nom} ({code}) : {len(P)} passages (de 30 min avant à 3 h après), champs {dict(cles)} ; "
                 f"passages qui citent Trenitalia ou Frecciarossa : {len(tr)}"
                 + (" · exemples : " + " | ".join(json.dumps(p, ensure_ascii=False)[:300] for p in tr[:3]) if tr else ""))
        for k in ("pr", "ty", "op", "m", "l"):
            if k in cles: L.append(f"  - valeurs de `{k}` : " + ", ".join(f"{v} ×{n}" for v, n in Counter(str(p.get(k)) for p in P).most_common(12)))
        time.sleep(2)


rt = p_temps_reel()
p_horaires(rt)
p_direct()
os.makedirs("mesures", exist_ok=True)
open("mesures/trenitalia.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
print("\n".join(L))
