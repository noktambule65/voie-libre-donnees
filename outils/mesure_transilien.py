#!/usr/bin/env python3
"""Mesure ponctuelle n° 2, sans rien publier : fichier des horaires Transilien de la SNCF (RER et Transilien).
La première mesure a montré que les arrêts n'y portent pas de code UIC à 8 chiffres dans leur identifiant
(codes Île-de-France Mobilités). Celle-ci regarde la structure des fichiers, cherche le lien vers les codes UIC
(object_codes_extension.txt, gare parente, stop_code), puis refait les comptes : trains par gare, taille des
fichiers, RER A et B complets, trains en commun avec le fichier actuel, numéros comparés au direct (Train Nomade).
Écrit mesures/transilien.md. Essai sans réseau : VLD_TR_FICHIER, VLD_GTFS_FICHIER, VLD_GARES_FICHIER, VLD_SANS_RESEAU=1."""
import csv, gzip, io, json, os, re, sys, time, traceback, urllib.request, zipfile
from collections import Counter, defaultdict
from datetime import timedelta
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "programme"))
from commun import URL_GTFS, cle_fichier, maintenant, numero, telecharger, uic

URL_TR = "https://eu.ftp.opendatasoft.com/sncf/gtfs/transilien-gtfs.zip"
# fichier de transcodification (V8) joint au jeu « Horaires des lignes Transilien » (data.gouv.fr)
URL_TRANS = "https://www.data.gouv.fr/api/1/datasets/r/0d4161e0-2e27-43b3-b52b-a084b3a41caf"
TN = "https://api.trainnomade.fr/gare/"
SITE = "https://noktambule65.github.io/voie-libre-donnees/"
# gares témoins : codes UIC sous lesquels l'appli demande le direct de ces gares
TEMOINS = {"87758607": "Châtelet-les-Halles", "87271007": "Paris-Nord", "87382655": "Cergy-le-Haut",
           "87111849": "Marne-la-Vallée-Chessy", "87758797": "Massy-Palaiseau", "87758029": "Nanterre-Préfecture",
           "87545244": "Juvisy", "87393009": "Versailles-Chantiers", "87001479": "Roissy-Aéroport-CDG 2-RER",
           "87384008": "Paris-St-Lazare", "87686006": "Paris-Gare-de-Lyon", "87113001": "Paris-Est"}
DIRECT = ["87758607", "87271007", "87382655", "87758797"]
SANS_RESEAU = os.environ.get("VLD_SANS_RESEAU") == "1"
SORTIE = os.environ.get("VLD_SORTIE", "mesures/transilien.md")

auj = maintenant().date(); J = auj.isoformat()
dates = [auj + timedelta(days=i) for i in range(-1, 8)]
L = ["# Horaires Transilien (RER et Transilien) : mesure n° 4", "",
     f"Mesuré le {maintenant():%Y-%m-%d %H:%M} (heure de Paris), sans rien publier. Jour étudié : {J}."]
court = lambda v, n=70: (str(v) if len(str(v)) <= n else str(v)[:n] + "…")
forme = lambda s: re.sub(r"[A-Z]", "A", re.sub(r"[a-z]", "a", re.sub(r"\d", "9", s or "")))
hm = lambda s: f"{s // 3600:02d}:{s % 3600 // 60:02d}"
sec = lambda h: int(h[:2]) * 3600 + int(h[3:5]) * 60 if re.match(r"\d\d:\d\d", h or "") else None


def partie(titre, f):
    L.extend(["", "## " + titre, ""]); t = time.time()
    try: f()
    except Exception as e:
        L.append(f"**Erreur** : {e!r}"); L.extend("    " + x for x in traceback.format_exc().splitlines()[-6:])
    L.append(f"_(durée : {time.time() - t:.0f} s)_")


def ecrire_sortie():
    os.makedirs(os.path.dirname(SORTIE) or ".", exist_ok=True)
    open(SORTIE, "w", encoding="utf-8").write("\n".join(L) + "\n")


def ouvrir(var, url):
    f = os.environ.get(var)
    return zipfile.ZipFile(io.BytesIO(open(f, "rb").read() if f else telecharger(url)))


z = ouvrir("VLD_TR_FICHIER", URL_TR)
lire = lambda nom, zz=None: (csv.DictReader(io.TextIOWrapper((zz or z).open(nom), encoding="utf-8-sig"))
                             if nom in (zz or z).namelist() else iter(()))


def tete(nom, n=3):
    rows = []
    with z.open(nom) as f:
        for k, row in enumerate(csv.reader(io.TextIOWrapper(f, encoding="utf-8-sig"))):
            rows.append(row)
            if k >= n: break
    return rows


# ---------- 1. structure des fichiers ----------
def p_structure():
    for i in z.infolist():
        rows = tete(i.filename, 3)
        L.append(f"**{i.filename}** ({i.file_size / 1e6:.1f} Mo) — colonnes : " + (", ".join(rows[0]) if rows else "(vide)"))
        L.extend("- " + " | ".join(court(v, 38) for v in r) for r in rows[1:])
        L.append("")


# ---------- 2. codes complémentaires (object_codes_extension.txt) ----------
OC = defaultdict(lambda: defaultdict(list))           # identifiant → système → codes


def p_codes():
    nom = "object_codes_extension.txt"
    if nom not in z.namelist(): L.append("Pas de fichier object_codes_extension.txt."); return
    rows = csv.reader(io.TextIOWrapper(z.open(nom), encoding="utf-8-sig"))
    h = next(rows); ix = {c.strip(): i for i, c in enumerate(h)}
    it, ii, isy, ic = (ix.get("object_type", 0), ix.get("object_id", 1), ix.get("object_system", 2), ix.get("object_code", 3))
    cnt, ex = Counter(), defaultdict(list)
    for r in rows:
        if len(r) <= max(it, ii, isy, ic): continue
        k = (r[it], r[isy]); cnt[k] += 1
        if len(ex[k]) < 3: ex[k].append(f"`{court(r[ii], 45)}` → `{court(r[ic], 40)}`")
        OC[r[ii]][r[isy]].append(r[ic])
    L.extend(["| Objet | Système | Nombre | Exemples |", "|---|---|---|---|"])
    L.extend(f"| {a} | {b} | {n} | {' ; '.join(ex[(a, b)])} |" for (a, b), n in cnt.most_common(30))


# ---------- 3. arrêts ----------
STOPS = {}


def p_stops():
    for r in lire("stops.txt"): STOPS[r["stop_id"]] = r
    lt = Counter(r.get("location_type", "") for r in STOPS.values())
    L.append("Arrêts par type (location_type) : " + ", ".join(f"`{k or 'vide'}` × {v}" for k, v in sorted(lt.items())))
    vus = Counter()
    for r in STOPS.values():
        t = r.get("location_type", "")
        if vus[t] >= 2: continue
        vus[t] += 1
        L.append(f"- type `{t or 'vide'}` : " + " · ".join(f"{k}=`{court(v, 45)}`" for k, v in r.items() if v))
        for sy, cs in OC.get(r["stop_id"], {}).items():
            L.append(f"    - code « {sy} » : " + ", ".join(f"`{court(c, 40)}`" for c in cs[:3]))
    sc = Counter(forme(r.get("stop_code", "")) for r in STOPS.values())
    L.append("Formes du champ stop_code : " + ", ".join(f"`{k or 'vide'}` × {v}" for k, v in sc.most_common(6)))


# ---------- 4. horaires ----------
AG, ROUTES, SERV, TRIPS, ARRETS = {}, {}, defaultdict(set), {}, defaultdict(list)


def ligne_de(t):
    rt = ROUTES.get(t["rid"], {})
    return (rt.get("route_short_name") or rt.get("route_long_name") or t["rid"]).strip(), AG.get(rt.get("agency_id", ""), rt.get("agency_id", "")), rt.get("route_type", "")


def p_horaires():
    AG.update({r.get("agency_id", ""): r.get("agency_name", "") for r in lire("agency.txt")})
    ROUTES.update({r["route_id"]: r for r in lire("routes.txt")})
    cles = {d.strftime("%Y%m%d"): d.isoformat() for d in dates}
    bornes, jsem = [], ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]
    for r in lire("calendar.txt"):
        bornes += [r["start_date"], r["end_date"]]
        for d in dates:
            k = d.strftime("%Y%m%d")
            if r["start_date"] <= k <= r["end_date"] and r.get(jsem[d.weekday()]) == "1": SERV[r["service_id"]].add(d.isoformat())
    for r in lire("calendar_dates.txt"):
        k = r["date"].strip(); bornes.append(k)
        if k in cles:
            if r["exception_type"].strip() == "1": SERV[r["service_id"]].add(cles[k])
            else: SERV[r["service_id"]].discard(cles[k])
    for r in lire("trips.txt"):
        ds = SERV.get(r["service_id"])
        if ds: TRIPS[r["trip_id"]] = {"num": (r.get("trip_short_name") or "").strip(), "hs": (r.get("trip_headsign") or "").strip(),
                                      "rid": r["route_id"], "ds": set(ds)}
    for r in lire("stop_times.txt"):
        if r["trip_id"] in TRIPS:
            ARRETS[r["trip_id"]].append((int(r["stop_sequence"]), r["stop_id"], r["arrival_time"][:5], r["departure_time"][:5]))
    for v in ARRETS.values(): v.sort()
    L.append(f"Période du fichier : {min(bornes)} → {max(bornes)} ; trajets roulant entre le {dates[0]} et le {dates[-1]} : "
             f"{len(TRIPS)} ; lignes d'horaires de ces trajets : {sum(len(v) for v in ARRETS.values())}.")
    utilises = Counter(sid for v in ARRETS.values() for _, sid, _, _ in v)
    fam = Counter((re.sub(r"\d+", "9", sid), STOPS.get(sid, {}).get("location_type", "?")) for sid in utilises)
    L.append("Arrêts cités dans les horaires (forme de l'identifiant, type) : " +
             ", ".join(f"`{a}` type `{b or 'vide'}` × {n}" for (a, b), n in fam.most_common(6)))
    for sid in list(utilises)[:3]:
        s = STOPS.get(sid, {}); p = s.get("parent_station", "")
        L.append(f"- `{sid}` : {s.get('stop_name', '?')} ; gare parente `{p}` ({STOPS.get(p, {}).get('stop_name', '')})")
    fn, fh = defaultdict(Counter), defaultdict(Counter)
    for t in TRIPS.values():
        nl, ag, ty = ligne_de(t); k = f"{nl} · {ag} · type {ty}"
        fn[k][forme(t["num"])] += 1; fh[k][forme(t["hs"])] += 1
    L.extend(["", "| Ligne | Formes des numéros (trip_short_name) | Formes des destinations (trip_headsign) |", "|---|---|---|"])
    for k in sorted(fn):
        L.append(f"| {k} | " + ", ".join(f"`{a or 'vide'}` × {b}" for a, b in fn[k].most_common(3)) + " | " +
                 ", ".join(f"`{a or 'vide'}` × {b}" for a, b in fh[k].most_common(3)) + " |")


# ---------- 5. lien vers les codes UIC ----------
VERS, NOM, CONNUS, TRANS = {}, {}, {}, {}
RX = re.compile(r"(?<!\d)(87\d{5,6})(?!\d)")
coeur = lambda s: (re.findall(r"\d{4,7}", s or "") or [""])[-1]       # « IDFM:monomodalStopPlace:58566 » → « 58566 »


# codes sous lesquels le direct (Train Nomade, d'après le flux SIRI Lite de la SNCF) donne ces gares
DIRECT_CODES = {"87758722": "Robinson", "87758755": "Antony", "87758631": "Denfert-Rochereau", "87758201": "Boissy-Saint-Léger",
                "87758375": "Torcy", "87758094": "Saint-Germain-en-Laye", "87758011": "La Grande Arche de la Défense",
                "87758052": "Rueil-Malmaison RER", "87754994": "Marne-la-Vallée - Chessy", "87758896": "Saint-Rémy-lès-Chevreuse",
                "87758839": "Le Guichet", "87001479": "Aéroport CDG 2 RER", "87271486": "Parc des Expositions",
                "87271528": "Mitry - Claye", "87276006": "Creil", "87276246": "Goussainville", "87386573": "Poissy",
                "87681007": "Corbeil-Essonnes", "87758029": "Nanterre-Préfecture RER", "87758797": "Massy - Palaiseau",
                "87758607": "Châtelet les Halles", "87382655": "Cergy le Haut", "87271007": "Paris Nord"}
ZONE = defaultdict(Counter)        # « z:<ZDLr> » (zone d'arrêt) ou « q:<ZDEr> » (quai) → (transporteur, code UIC) → lignes


def p_trans():
    f = os.environ.get("VLD_TRANS_FICHIER")
    b = open(f, "rb").read() if f else telecharger(URL_TRANS)
    try: txt = b.decode("utf-8-sig")
    except UnicodeDecodeError: txt = b.decode("cp1252")
    rows = list(csv.DictReader(io.StringIO(txt), delimiter=";"))
    L.append(f"{len(b) / 1e3:.0f} Ko, {len(rows)} lignes. Transporteurs : " +
             ", ".join(f"{k} × {v}" for k, v in Counter(r.get("Transporteur Nom", "") for r in rows).most_common()))
    etat = Counter()
    for r in rows:
        tr = (r.get("Transporteur Nom") or "").strip(); u8 = (r.get("UIC8") or "").strip(); u7 = (r.get("UIC7") or "").strip()
        if not re.fullmatch(r"87\d{6}", u8):
            if re.fullmatch(r"87\d{5}", u7): u8 = "7:" + u7; etat["sans UIC8, avec UIC7"] += 1
            else: etat["sans code UIC"] += 1; continue
        for col, pre in (("__ZDLr_ID", "z:"), ("__ZDEr_ID", "q:")):
            v = (r.get(col) or "").strip()
            if v.isdigit(): ZONE[pre + v][(tr, u8)] += 1
    L.append(f"Zones d'arrêt (ZDLr) avec un code : {sum(1 for k in ZONE if k[0] == 'z')} ; quais (ZDEr) : {sum(1 for k in ZONE if k[0] == 'q')}"
             + (" ; lignes " + ", ".join(f"{k} × {v}" for k, v in etat.items()) if etat else "") + ".")


# ---------- 6. lien vers les codes UIC ----------
VERS, NOM, CONNUS = {}, {}, {}                  # arrêt → codes UIC (le principal d'abord) ; code → nom ; codes du site actuel


def p_uic():
    try:
        f = os.environ.get("VLD_GARES_FICHIER")
        CONNUS.update(json.loads(open(f, encoding="utf-8").read() if f else telecharger(SITE + "gares.json")))
    except Exception as e: L.append(f"(gares.json du site illisible : {e})")
    utilises = {sid for v in ARRETS.values() for _, sid, _, _ in v}
    comment, nb, ratp_seul, plusieurs, sans = Counter(), Counter(), [], [], []
    for sid in sorted(utilises):
        m1 = re.fullmatch(r"IDFM:monomodalStopPlace:(\d+)", sid); m2 = re.fullmatch(r"IDFM:(\d+)", sid)
        cles = (["z:" + m1.group(1)] if m1 else []) + (["q:" + m2.group(1), "z:" + m2.group(1)] if m2 else []) + \
               ["q:" + c for c in OC.get(sid, {}).get("netex_zder_quay", [])]
        c, via = Counter(), ""
        for k in cles:
            if ZONE.get(k): c, via = ZONE[k], {"z": "zone d'arrêt", "q": "quai"}[k[0]] + (" (quai de la zone)" if k not in cles[:2] else ""); break
        sncf = Counter({u: n for (tr, u), n in c.items() if tr == "SNCF"}); autres = Counter({u: n for (tr, u), n in c.items() if tr != "SNCF"})
        nom = STOPS.get(sid, {}).get("stop_name", sid)
        if sncf: codes = [u for u, _ in sncf.most_common()]; comment[(via, "SNCF")] += 1
        elif autres: codes = [u for u, _ in autres.most_common()]; comment[(via, "autre transporteur")] += 1; ratp_seul.append(f"{nom} → {', '.join(codes)}")
        else: sans.append(nom); continue
        nb[min(len(codes), 3)] += 1
        if len(codes) > 1: plusieurs.append(f"{nom} → " + ", ".join(f"{u} ({sncf.get(u) or autres.get(u)})" for u in codes))
        VERS[sid] = codes
        for u in codes: NOM.setdefault(u, nom.strip())
    L.append(f"Arrêts cités dans les horaires : {len(utilises)} ; reliés : {len(VERS)} ; sans code : {len(sans)}" + (f" ({', '.join(sans[:8])})" if sans else "") + ".")
    L.append("Chemin suivi : " + ", ".join(f"{a}, lignes {b} × {n}" for (a, b), n in comment.most_common()))
    L.append("Nombre de codes par arrêt : " + ", ".join(f"{'3 ou plus' if k == 3 else k} × {v}" for k, v in sorted(nb.items())))
    L.append(f"Arrêts à plusieurs codes ({len(plusieurs)}) : " + " ; ".join(plusieurs[:40]))
    L.append(f"Arrêts reliés seulement par des lignes d'un autre transporteur que la SNCF ({len(ratp_seul)}) : " + " ; ".join(ratp_seul[:30]))
    par_code = defaultdict(set)
    for sid, codes in VERS.items(): par_code[codes[0]].add(STOPS.get(sid, {}).get("stop_name", sid))
    doublons = {u: n for u, n in par_code.items() if len(n) > 1}
    L.append(f"Codes principaux partagés par des arrêts de noms différents ({len(doublons)}) : " +
             " ; ".join(f"{u} : {', '.join(sorted(n)[:5])}" for u, n in list(doublons.items())[:25]))
    tous = {u for cs in VERS.values() for u in cs}
    L.append(f"Codes distincts : {len(tous)} ; déjà dans gares.json du site actuel : {len(tous & set(CONNUS))}.")
    ok = [k for k in DIRECT_CODES if k in tous]; ko = [f"{v} {k}" for k, v in DIRECT_CODES.items() if k not in tous]
    L.append(f"Codes du direct retrouvés : {len(ok)} sur {len(DIRECT_CODES)}" + (f" ; absents : {', '.join(ko)}" if ko else "") + ".")
    for k, v in DIRECT_CODES.items():
        if k in tous: L.append(f"- {v} {k} → arrêt(s) : " + ", ".join(sorted({STOPS.get(s, {}).get('stop_name', s) + (' (principal)' if cs[0] == k else '') for s, cs in VERS.items() if k in cs})))


# ---------- 6. passages par gare ----------
PASS = defaultdict(lambda: defaultdict(list))
TRAJ = {}                                              # trip_id → [(uic, arr, dep)] (arrêts reliés à un code)


def p_lignes():
    par_ligne, gares_ligne, bus = Counter(), defaultdict(set), Counter()
    for tid, t in TRIPS.items():
        nl, ag, ty = ligne_de(t)
        A = [(VERS[sid][0], a, d, VERS[sid]) for _, sid, a, d in ARRETS.get(tid, []) if sid in VERS]
        if len(A) < 2: continue
        TRAJ[tid] = [x[:3] for x in A]
        if ag == "TER": continue
        lib = ("Car " if ty == "3" else "") + (f"RER {nl}" if ag == "RER" else "TER" if ag == "TER" else f"Ligne {nl}")
        n = numero(t["num"]) or t["hs"]
        for d in t["ds"]:
            for i, (u, a, dep, cs) in enumerate(A):
                for c in cs: PASS[c][d].append(["" if i == 0 else a, "" if i == len(A) - 1 else dep, n, A[0][0], A[-1][0], lib])
        if J in t["ds"]:
            par_ligne[lib] += 1
            for u, _, _, _ in A: gares_ligne[lib].add(u)
    L.append(f"Trains du jour (TER du fichier Transilien exclus : ils sont déjà dans le fichier actuel) : {sum(par_ligne.values())}.")
    L.extend(f"- {k} : {v} trains, {len(gares_ligne[k])} gares" for k, v in par_ligne.most_common())
    for nl, temoins in (("RER A", ["Saint-Germain-en-Laye", "Cergy", "Poissy", "Boissy", "Chessy", "Vincennes", "Nation", "Auber", "Défense", "Nanterre"]),
                        ("RER B", ["Robinson", "Rémy", "Massy", "Denfert", "Luxembourg", "Châtelet", "Nord", "Aéroport", "Mitry", "Cité Universitaire"])):
        g = gares_ligne.get(nl, set())
        par_gare = Counter()
        for tid, t in TRIPS.items():
            if J in t["ds"] and tid in TRAJ:
                nl2, ag, ty = ligne_de(t)
                if ag == "RER" and f"RER {nl2}" == nl and ty != "3":
                    for u, _, _ in TRAJ[tid]: par_gare[u] += 1
        L.extend(["", f"**{nl}** : {len(g)} gares. Trains du jour par gare : " +
                  ", ".join(f"{NOM.get(u, u)} {n}" for u, n in sorted(par_gare.items(), key=lambda x: NOM.get(x[0], x[0])))])
        L.append("Gares témoins : " + ", ".join(f"{w} " + ("✓" if any(w.lower() in NOM.get(u, "").lower() for u in g) else "✗") for w in temoins))


def p_tailles():
    jour = sorted(((len(p.get(J, [])), u) for u, p in PASS.items()), reverse=True)
    L.append(f"{len(PASS)} gares avec des trains ; passages du jour dans toutes les gares : {sum(n for n, _ in jour)}.")
    L.extend(["", "| Gare | Code | Trains du jour | Fichier 9 jours, brut | compressé |", "|---|---|---|---|---|"])
    total_b, total_z, tailles = 0, 0, {}
    for n, u in jour:
        p = {d: sorted(v, key=lambda x: (x[1] or x[0], x[2])) for d, v in sorted(PASS[u].items())}
        bouts = sorted({x[k] for v in p.values() for x in v for k in (3, 4)})
        o = json.dumps({"v": 2, "maj": J, "p": p, "g": {b: NOM.get(b, b) for b in bouts}}, ensure_ascii=False, separators=(",", ":")).encode()
        zb = len(gzip.compress(o, 6)); total_b += len(o); total_z += zb; tailles[u] = zb
        if len(tailles) <= 15: L.append(f"| {NOM.get(u, u)} | {u} | {n} | {len(o) / 1e3:.0f} Ko | {zb / 1e3:.1f} Ko |")
    L.append(f"\nTous les fichiers de gares : {len(jour)} fichiers, {total_b / 1e6:.1f} Mo bruts, {total_z / 1e6:.1f} Mo compressés.")
    # fichiers des trains (toucher un train : gares desservies), groupés comme le fichier actuel
    grp = defaultdict(dict); nonnum = Counter()
    for tid, t in TRIPS.items():
        if tid not in TRAJ: continue
        if ligne_de(t)[1] == "TER": continue
        nums = [numero(x) for x in re.split(r"[-/ ]+", t["num"]) if x]
        for n in nums:
            if not re.fullmatch(r"[0-9A-Z]{3,9}", n): nonnum[forme(n)] += 1; continue
            for d in t["ds"]: grp[(d, cle_fichier(n))].setdefault(n, []).append([[u, a, dd] for u, a, dd in TRAJ[tid]])
    tb = tz = 0
    for (d, k), g in grp.items():
        us = sorted({a[0] for Ls in g.values() for arr in Ls for a in arr})
        o = json.dumps({"v": 2, "n": g, "g": {u: NOM.get(u, u) for u in us}}, ensure_ascii=False, separators=(",", ":")).encode()
        tb += len(o); tz += len(gzip.compress(o, 6))
    L.append(f"Fichiers des trains (9 jours) : {len(grp)} fichiers, {tb / 1e6:.1f} Mo bruts, {tz / 1e6:.1f} Mo compressés" +
             (f" ; numéros non numériques ignorés : {dict(nonnum.most_common(4))}" if nonnum else "") + ".")


# ---------- 7. trains et gares en commun avec le fichier actuel ----------
def p_commun():
    zp = ouvrir("VLD_GTFS_FICHIER", URL_GTFS)
    k = auj.strftime("%Y%m%d"); jsem = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"][auj.weekday()]
    serv = set()
    for r in lire("calendar.txt", zp):
        if r["start_date"] <= k <= r["end_date"] and r.get(jsem) == "1": serv.add(r["service_id"])
    for r in lire("calendar_dates.txt", zp):
        if r["date"].strip() == k:
            (serv.add if r["exception_type"].strip() == "1" else serv.discard)(r["service_id"])
    trips_p = {r["trip_id"]: numero(r.get("trip_short_name") or r.get("trip_headsign")) for r in lire("trips.txt", zp) if r["service_id"] in serv}
    nums_p = defaultdict(list)
    for tid, n in trips_p.items(): nums_p[n].append(tid)
    nums_t = defaultdict(list)
    for tid, t in TRIPS.items():
        if J in t["ds"] and tid in TRAJ:
            for x in re.split(r"[-/ ]+", t["num"]):
                if x: nums_t[numero(x)].append(tid)
    commun = set(nums_p) & set(nums_t)
    besoin = {tid for n in commun for tid in nums_p[n]}
    arrets_p, gares_p = defaultdict(set), Counter()
    for r in lire("stop_times.txt", zp):
        tid = r["trip_id"]
        if tid in trips_p:
            u = uic(r["stop_id"])
            if u:
                gares_p[u] += 1
                if tid in besoin: arrets_p[tid].add(u)
    meme, autre, par_ligne, ex_autre = 0, 0, Counter(), []
    for n in commun:
        A = set().union(*(arrets_p[t] for t in nums_p[n])); B = set().union(*({u for u, _, _ in TRAJ[t]} for t in nums_t[n]))
        r = len(A & B) / max(1, min(len(A), len(B)))
        nl, ag, ty = ligne_de(TRIPS[nums_t[n][0]])
        if r >= 0.5: meme += 1; par_ligne[f"{ag} {nl}"] += 1
        else:
            autre += 1
            if len(ex_autre) < 5: ex_autre.append(f"{n} ({ag} {nl})")
    L.append(f"Trains du jour dans le fichier actuel : {len(nums_p)} numéros ; dans le fichier Transilien : {len(nums_t)} numéros.")
    L.append(f"Numéros présents dans les deux : {len(commun)} — même train (mêmes gares) : {meme}" +
             (" (" + ", ".join(f"{k} × {v}" for k, v in par_ligne.most_common(8)) + ")" if par_ligne else "") +
             f" ; train différent sous le même numéro : {autre}" + (f" (ex. {', '.join(ex_autre)})" if ex_autre else "") + ".")
    gc = set(PASS) & set(gares_p)
    L.append(f"Gares présentes dans les deux fichiers : {len(gc)}. Les plus chargées (passages du jour, fichier actuel / Transilien) :")
    for u in sorted(gc, key=lambda u: -len(PASS[u].get(J, [])))[:12]:
        L.append(f"- {NOM.get(u, u)} ({u}) : {gares_p[u]} / {len(PASS[u].get(J, []))}")


# ---------- 8. numéros comparés au direct ----------
def p_direct():
    if SANS_RESEAU: L.append("(essai sans réseau : direct non interrogé)"); return
    for code in DIRECT:
        try:
            req = urllib.request.Request(TN + code + ".json", headers={"User-Agent": "voie-libre-donnees mesure", "Accept-Encoding": "gzip"})
            with urllib.request.urlopen(req, timeout=30) as r:
                b = r.read(); b = gzip.decompress(b) if r.headers.get("Content-Encoding") == "gzip" else b
            o = json.loads(b)
        except Exception as e:
            L.append(f"- {TEMOINS.get(code, code)} : direct illisible ({e})"); continue
        P = [p for p in (o.get("passages") or []) if isinstance(p, dict)]
        L.extend(["", f"**{TEMOINS.get(code, code)} ({code})** : clés de la réponse {sorted(o)} ; {len(P)} passages ; "
                  f"formes des numéros : " + ", ".join(f"`{a}` × {b}" for a, b in Counter(forme(str(p.get('n', ''))) for p in P).most_common(5))])
        L.extend(f"- exemple : `{court(json.dumps(p, ensure_ascii=False), 230)}`" for p in P[:3])
        for k in ("uics", "noms", "source", "source_url", "fenetre", "jour"):
            L.append(f"- {k} : `{court(json.dumps(o.get(k), ensure_ascii=False), 700)}`")
        prevus = []                                    # (seconde, numéro, destination affichée, ligne) des trains prévus ici aujourd'hui
        for tid, A in TRAJ.items():
            t = TRIPS[tid]
            if J not in t["ds"]: continue
            for i, (u, a, d) in enumerate(A):
                if u == code:
                    s = sec(d if i < len(A) - 1 else a)
                    if s is not None: prevus.append((s % 86400, t["num"], t["hs"], ligne_de(t)[0]))
        if not prevus: L.append("- aucun train prévu à ce code dans le fichier Transilien"); continue
        regles, exemples = Counter(), []
        for p in P:
            s = p.get("d") if p.get("d") not in (None, "") else p.get("a")
            try: s = int(float(s)) % 86400
            except (TypeError, ValueError): continue
            n = str(p.get("n", "")); proches = [x for x in prevus if abs(x[0] - s) <= 90]
            ok = set()
            for x in proches:
                nums = {numero(y) for y in re.split(r"[-/ ]+", x[1]) if y}
                if numero(n) in nums: ok.add("même numéro")
                if n and n == x[2]: ok.add("numéro du direct = destination affichée (mission)")
                if len(n) > 4 and n[:4] == x[2][:4]: ok.add("4 premières lettres = mission")
                if len(n) > 4 and any(y.endswith(n[4:]) for y in nums): ok.add("fin du numéro = fin du numéro de train")
            for r in ok or {"aucun rapprochement" if proches else "aucun train prévu à ±90 s"}: regles[r] += 1
            if len(exemples) < 8:
                exemples.append(f"`{n}` à {hm(s)} → " + (", ".join(f"{x[1]} / {x[2]} ({x[3]}) à {hm(x[0])}" for x in proches[:3]) or "rien"))
        L.append("- rapprochements (passage du direct ↔ train prévu à ±90 s) : " + ", ".join(f"{k} × {v}" for k, v in regles.most_common()))
        L.extend("    - " + e for e in exemples)


L.append(f"\nFichier : {sum(i.file_size for i in z.infolist()) / 1e6:.0f} Mo décompressés.")
for titre, f in (("1. Structure des fichiers", p_structure), ("2. Codes complémentaires (object_codes_extension.txt)", p_codes),
                 ("3. Arrêts (stops.txt)", p_stops), ("4. Horaires, numéros et missions", p_horaires),
                 ("5. Table de transcodification de la SNCF", p_trans),
                 ("6. Lien vers les codes UIC des gares", p_uic), ("7. Trains du jour par ligne, RER A et B", p_lignes),
                 ("8. Taille des fichiers (format actuel : une gare, 9 jours)", p_tailles),
                 ("9. Trains et gares en commun avec le fichier actuel (TER, Intercités, TGV)", p_commun),
                 ("10. Numéros comparés au direct (Train Nomade)", p_direct)):
    partie(titre, f)
    ecrire_sortie()
print("\n".join(L))
# liste des gares desservies (identifiant de la zone d'arrêt, nom, position, trains du jour, lignes, code UIC trouvé)
par_zone = defaultdict(lambda: [0, set(), set()])
for tid, t in TRIPS.items():
    if J not in t["ds"]: continue
    for _, sid, _, _ in ARRETS.get(tid, []):
        z_ = STOPS.get(sid, {}).get("parent_station") or sid
        e = par_zone[(z_, sid)]; e[0] += 1; e[1].add(ligne_de(t)[0])
for (z_, sid), (n, lg, _) in sorted(par_zone.items()):
    us = VERS.get(sid, [])
    s = STOPS.get(sid, {})
    print("GARE\t" + json.dumps([z_, sid, s.get("stop_name", ""), s.get("stop_lat", ""), s.get("stop_lon", ""), n, sorted(lg),
                                 us], ensure_ascii=False))
