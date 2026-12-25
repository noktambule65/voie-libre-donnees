#!/usr/bin/env python3
"""Mesure ponctuelle, sans rien publier : horaires des trains internationaux absents du fichier SNCF
(Eurostar, Trenitalia France, Renfe AVE, European Sleeper ; Thalys pour mémoire), publiés en données ouvertes.

Pour chaque source : jeu de données sur transport.data.gouv.fr (titre, producteur, licence), ressources (GTFS,
temps réel), structure du fichier, dates de validité, trains par jour (veille, aujourd'hui et 7 jours, comme les
horaires publiés), forme des numéros, gares rapprochées des gares du fichier SNCF par leurs coordonnées (code UIC),
trains déjà présents dans les horaires publiés (même numéro, même gare, même jour), et si le direct (Train Nomade)
les montre déjà dans quelques grandes gares.

Écrit mesures/international.md. Essai sans réseau : VLD_SANS_RESEAU=1, VLD_PAN_FICHIER (liste des jeux de données),
VLD_GTFS_FICHIER (fichier SNCF), VLD_INT_FICHIERS="adresse=chemin;adresse=chemin" (fichiers des opérateurs)."""
import csv, gzip, io, json, math, os, re, sys, time, traceback, urllib.request, zipfile
from collections import Counter, defaultdict
from datetime import date, timedelta
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "programme"))
from commun import URL_GTFS, maintenant, numero, telecharger, uic

PAN = "https://transport.data.gouv.fr/api/datasets"
SITE = "https://noktambule65.github.io/voie-libre-donnees/"
TN = "https://api.trainnomade.fr/gare/"
UA_TN = "VoieLibre/mesure (voie-libre-donnees ; contact voielibreadc@gmail.com)"
# (clé, nom, mots cherchés dans le titre ou l'adresse du jeu de données)
SOURCES = [("eurostar", "Eurostar", ["eurostar"]),
           ("trenitalia", "Trenitalia France", ["trenitalia", "frecciarossa"]),
           ("renfe", "Renfe (AVE Espagne-France)", ["renfe", "ave espagne"]),
           ("sleeper", "European Sleeper", ["european sleeper", "european-sleeper", "europeansleeper"]),
           ("thalys", "Thalys (pour mémoire : fusionné avec Eurostar)", ["thalys"])]
# repli si un opérateur n'est pas sur transport.data.gouv.fr (catalogue Mobility Database)
REPLIS = {"sleeper": "https://files.mobilitydatabase.org/mdb-3107/latest.zip"}
# grandes gares où l'on regarde le direct (codes UIC sous lesquels l'appli le demande)
TEMOINS = {"87271007": "Paris-Nord", "87223263": "Lille Europe", "87686006": "Paris-Gare-de-Lyon",
           "87723197": "Lyon Part-Dieu", "87751008": "Marseille Saint-Charles", "87784009": "Perpignan"}
SANS_RESEAU = os.environ.get("VLD_SANS_RESEAU") == "1"
SORTIE = os.environ.get("VLD_SORTIE", "mesures/international.md")
LOCAUX = dict(x.split("=", 1) for x in os.environ.get("VLD_INT_FICHIERS", "").split(";") if "=" in x)

auj = maintenant().date(); J = auj.isoformat()
DATES = [auj + timedelta(days=i) for i in range(-1, 8)]
L = ["# Trains internationaux absents du fichier SNCF : mesure n° 2", "",
     f"Mesuré le {maintenant():%Y-%m-%d %H:%M} (heure de Paris), sans rien publier. Jour étudié : {J}."]
court = lambda v, n=90: (str(v) if len(str(v)) <= n else str(v)[:n] + "…")
forme = lambda s: re.sub(r"[A-Z]", "A", re.sub(r"[a-z]", "a", re.sub(r"\d", "9", s or "")))
sec = lambda h: (int(h.split(":")[0]) * 3600 + int(h.split(":")[1]) * 60) if re.match(r"\d+:\d\d", h or "") else None
hm = lambda s: f"{s // 3600:02d}:{s % 3600 // 60:02d}"


def partie(titre, f, *a):
    L.extend(["", "## " + titre, ""]); t = time.time()
    try: f(*a)
    except Exception as e:
        L.append(f"**Erreur** : {e!r}"); L.extend("    " + x for x in traceback.format_exc().splitlines()[-6:])
    L.append(f"_(durée : {time.time() - t:.0f} s)_")


def ecrire_sortie():
    os.makedirs(os.path.dirname(SORTIE) or ".", exist_ok=True)
    open(SORTIE, "w", encoding="utf-8").write("\n".join(L) + "\n")


def charger(url):
    if url in LOCAUX: return open(LOCAUX[url], "rb").read()
    if SANS_RESEAU: raise RuntimeError("essai sans réseau")
    return telecharger(url, essais=2)


def tableau(z, nom):
    if nom not in z.namelist(): return []
    return [{(k or "").strip(): (v or "").strip() for k, v in r.items()}
            for r in csv.DictReader(io.TextIOWrapper(z.open(nom), encoding="utf-8-sig"))]


def distance(a, b):
    (la1, lo1), (la2, lo2) = a, b
    x = math.radians(lo2 - lo1) * math.cos(math.radians((la1 + la2) / 2)); y = math.radians(la2 - la1)
    return 6371000 * math.hypot(x, y)


# ---------- gares et trains du fichier SNCF (pour rapprocher les gares et repérer les doublons) ----------
GARES = {}          # code UIC → (nom, (lat, lon))
NUMS_SNCF = defaultdict(set)   # date → numéros de train du fichier SNCF


def p_sncf():
    f = os.environ.get("VLD_GTFS_FICHIER")
    z = zipfile.ZipFile(io.BytesIO(open(f, "rb").read() if f else telecharger(URL_GTFS)))
    for s in tableau(z, "stops.txt"):
        u = uic(s.get("stop_id"))
        if not u: continue
        try: pos = (float(s["stop_lat"]), float(s["stop_lon"]))
        except (KeyError, ValueError): continue
        if u not in GARES or (s.get("location_type") or "0") == "1": GARES[u] = (s.get("stop_name", ""), pos)
    services = actifs(z)
    for t in tableau(z, "trips.txt"):
        n = numero(t.get("trip_short_name") or "")
        for d in services.get(t.get("service_id"), ()): NUMS_SNCF[d].add(n)
    L.append(f"Fichier SNCF : {len(GARES)} gares avec un code UIC et des coordonnées ; trains le {J} : {len(NUMS_SNCF.get(J, ()))}.")


def actifs(z):
    """service_id → dates actives parmi DATES (calendar.txt et calendar_dates.txt)."""
    jours = {d.isoformat(): d for d in DATES}; S = defaultdict(set)
    for c in tableau(z, "calendar.txt"):
        try: d0, d1 = date.fromisoformat(f"{c['start_date'][:4]}-{c['start_date'][4:6]}-{c['start_date'][6:]}"), date.fromisoformat(f"{c['end_date'][:4]}-{c['end_date'][4:6]}-{c['end_date'][6:]}")
        except (KeyError, ValueError): continue
        noms = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]
        for k, d in jours.items():
            if d0 <= d <= d1 and c.get(noms[d.weekday()]) == "1": S[c["service_id"]].add(k)
    for c in tableau(z, "calendar_dates.txt"):
        d = c.get("date", ""); k = f"{d[:4]}-{d[4:6]}-{d[6:]}"
        if k not in jours: continue
        if c.get("exception_type") == "1": S[c["service_id"]].add(k)
        elif c.get("exception_type") == "2": S[c["service_id"]].discard(k)
    return S


def bornes(z):
    """Première et dernière date de circulation du fichier."""
    ds = []
    for c in tableau(z, "calendar.txt"):
        ds += [c.get("start_date", ""), c.get("end_date", "")]
    ds += [c.get("date", "") for c in tableau(z, "calendar_dates.txt") if c.get("exception_type") == "1"]
    ds = sorted(d for d in ds if re.fullmatch(r"\d{8}", d or ""))
    f = lambda d: f"{d[:4]}-{d[4:6]}-{d[6:]}"
    return (f(ds[0]), f(ds[-1])) if ds else ("?", "?")


# ---------- catalogue transport.data.gouv.fr ----------
CATALOGUE = []


def p_catalogue():
    f = os.environ.get("VLD_PAN_FICHIER")
    o = json.loads(open(f, encoding="utf-8").read() if f else charger(PAN))
    CATALOGUE.extend(o if isinstance(o, list) else o.get("data", []))
    L.append(f"{len(CATALOGUE)} jeux de données dans le catalogue.")
    if CATALOGUE:
        L.append(f"- champs d'un jeu : `{court(sorted(CATALOGUE[0]), 400)}`")
        r = next((r for d in CATALOGUE for r in (d.get("resources") or [])), None)
        if r: L.append(f"- champs d'une ressource : `{court(sorted(r), 400)}`")


def jeux(mots):
    tr = []
    for d in CATALOGUE:
        t = " ".join(str(d.get(k) or "") for k in ("title", "slug", "page_url")).lower()
        if any(m in t for m in mots): tr.append(d)
    return tr


# ---------- un opérateur ----------
def p_source(cle, nom, mots):
    J_ = jeux(mots)
    gtfs = []
    if not J_: L.append("Aucun jeu de données sur transport.data.gouv.fr.")
    for d in J_:
        pub = d.get("publisher") or {}
        L.append(f"**{d.get('title')}** · `{d.get('slug')}` · producteur : {pub.get('name') if isinstance(pub, dict) else pub} · "
                 f"licence : {d.get('licence')} · mis à jour : {d.get('updated')}")
        if d.get("page_url"): L.append(f"- page : {d.get('page_url')}")
        for r in d.get("resources") or []:
            m = r.get("metadata") or {}
            val = " → ".join(str(m.get(k)) for k in ("start_date", "end_date") if m.get(k))
            L.append(f"- ressource « {court(r.get('title'), 70)} » · format {r.get('format')} · {court(r.get('url') or r.get('original_url'), 110)}"
                     f"{' · validité ' + val if val else ''}{' · mise à jour ' + str(r.get('updated')) if r.get('updated') else ''}")
            fmt = str(r.get("format") or "").lower()
            if fmt == "gtfs": gtfs.append((r.get("url") or r.get("original_url"), r.get("title"), m.get("end_date") or "", r.get("updated") or ""))
            elif fmt in ("gtfs-rt", "siri", "siri lite", "siri-lite"): temps_reel(r.get("url") or r.get("original_url"))
    # le plus récent d'abord (fin de validité, puis date de mise à jour) : une ancienne adresse peut rester listée
    gtfs.sort(key=lambda x: (str(x[2]), str(x[3])), reverse=True)
    gtfs = [(u, t) for u, t, _, _ in gtfs]
    if not gtfs and cle in REPLIS:
        L.append(f"- repli : catalogue Mobility Database, {REPLIS[cle]}"); gtfs.append((REPLIS[cle], "Mobility Database"))
    vus = 0
    for url, titre in gtfs:
        if vus >= 2: break
        try: b = charger(url)
        except Exception as e: L.append(f"- « {court(titre, 60)} » : téléchargement impossible ({e})"); continue
        try: z = zipfile.ZipFile(io.BytesIO(b))
        except zipfile.BadZipFile: L.append(f"- « {court(titre, 60)} » : pas un fichier zip ({len(b)} octets)"); continue
        vus += 1; analyser(cle, nom, z, len(b), titre)


def temps_reel(url):
    if not url: return
    if SANS_RESEAU: L.append("  - temps réel : non interrogé (essai sans réseau)"); return
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "voie-libre-donnees mesure", "Accept-Encoding": "gzip"})
        with urllib.request.urlopen(req, timeout=40) as r:
            b = r.read(); ct = r.headers.get("Content-Type", "")
            if r.headers.get("Content-Encoding") == "gzip": b = gzip.decompress(b)
        L.append(f"  - temps réel lu : {len(b)} octets, type « {ct} », début `{court(b[:24].hex(), 60)}`")
    except Exception as e:
        L.append(f"  - temps réel illisible : {e}")


def analyser(cle, nom, z, taille, titre):
    L.extend(["", f"### Fichier « {court(titre, 70)} » ({taille / 1e6:.1f} Mo)", ""])
    for n in sorted(z.namelist()):
        i = z.getinfo(n); L.append(f"- {n} : {i.file_size / 1e6:.2f} Mo décompressés")
    for n in ("agency.txt", "feed_info.txt"):
        for x in tableau(z, n)[:3]: L.append(f"- {n} : `{court(json.dumps(x, ensure_ascii=False), 300)}`")
    d0, d1 = bornes(z); L.append(f"- circulations du {d0} au {d1}")
    routes = {r.get("route_id"): r for r in tableau(z, "routes.txt")}
    L.append(f"- lignes : {len(routes)} · " + "; ".join(court(f"{r.get('route_short_name') or ''} {r.get('route_long_name') or ''}".strip(), 50)
                                                       for r in list(routes.values())[:8]))
    trips = tableau(z, "trips.txt"); S = actifs(z)
    L.append(f"- colonnes de trips.txt : `{', '.join(trips[0].keys()) if trips else '—'}` ; premier trajet : `{court(json.dumps(trips[0], ensure_ascii=False), 300) if trips else '—'}`")
    if routes: L.append(f"- première ligne : `{court(json.dumps(next(iter(routes.values())), ensure_ascii=False), 300)}`")
    ORIGINE = Counter()
    for t in trips:
        n = numero(t.get("trip_short_name") or ""); o = "trip_short_name"
        if not n:
            r = routes.get(t.get("route_id")) or {}
            m = re.search(r"\d{3,6}", r.get("route_short_name") or "") ; o = "route_short_name"
            if not m: m = re.search(r"(?<!\d)\d{3,6}(?!\d)", t.get("trip_headsign") or ""); o = "trip_headsign"
            n = numero(m.group(0)) if m else ""
            if not n: o = "aucun"
        t["_num"] = n; ORIGINE[o] += 1
    L.append("- numéro de train pris dans : " + ", ".join(f"{k} × {v}" for k, v in ORIGINE.most_common()))
    L.append(f"- trajets : {len(trips)} ; forme des numéros : " +
             ", ".join(f"`{a}` × {b}" for a, b in Counter(forme(t["_num"]) for t in trips).most_common(6)))
    L.append(f"- exemples : " + "; ".join(f"`{t['_num']}` → {court(t.get('trip_headsign'), 30)} (id `{court(t.get('trip_id'), 40)}`)" for t in trips[:4]))
    par_jour = Counter(d for t in trips for d in S.get(t.get("service_id"), ()))
    L.append("- trains par jour : " + ", ".join(f"{d.isoformat()[5:]} {par_jour.get(d.isoformat(), 0)}" for d in DATES))
    # gares : rapprochées des gares du fichier SNCF par leurs coordonnées
    stops = {s.get("stop_id"): s for s in tableau(z, "stops.txt")}
    champs = sorted({k for s in stops.values() for k, v in s.items() if v})
    L.append(f"- arrêts : {len(stops)} ; champs remplis : `{', '.join(champs)}`")
    corres, sans = {}, []
    for sid, s in stops.items():
        try: pos = (float(s["stop_lat"]), float(s["stop_lon"]))
        except (KeyError, ValueError, TypeError): continue
        code8 = next((m for v in s.values() for m in re.findall(r"(?<!\d)(\d{8})(?!\d)", str(v or ""))), "")
        best = min(((distance(pos, g[1]), u) for u, g in GARES.items()), default=(1e9, ""))
        if best[0] <= 400: corres[sid] = (best[1], round(best[0]), code8); continue
        nn = simple(s.get("stop_name"))
        if not SIMPLES: SIMPLES.update({u: simple(g[0]) for u, g in GARES.items()})
        proche = min(((distance(pos, GARES[u][1]), u) for u, sg in SIMPLES.items()
                      if len(nn) >= 4 and len(sg) >= 4 and (nn in sg or sg in nn)), default=(1e9, ""))
        if proche[0] <= 3000: corres[sid] = (proche[1], round(proche[0]), code8); PAR_NOM.append((s.get("stop_name"), GARES[proche[1]][0], round(proche[0])))
        else: sans.append((s.get("stop_name"), sid, code8, pos))
    if PAR_NOM: L.append("- rapprochés par le nom (à moins de 3 km) : " + ", ".join(f"{a} → {b} ({d} m)" for a, b, d in sorted(set(PAR_NOM))[:20]))
    PAR_NOM.clear()
    fr = sorted({u for u, _, _ in corres.values()})
    L.append(f"- arrêts rapprochés d'une gare du fichier SNCF (moins de 400 m) : {len(corres)}, soit {len(fr)} gares : " +
             ", ".join(f"{GARES[u][0]} ({u})" for u in fr[:40]))
    for sid, (u, dm, c8) in list(corres.items())[:12]:
        L.append(f"  - `{court(sid, 40)}` « {stops[sid].get('stop_name')} » → {GARES[u][0]} {u} à {dm} m{(' · code à 8 chiffres dans l’arrêt : ' + c8) if c8 else ''}")
    L.append(f"- arrêts sans gare SNCF proche (hors de France le plus souvent) : {len(sans)} : " +
             ", ".join(f"{n} (`{court(i, 30)}`{', ' + c if c else ''})" for n, i, c, _ in sans[:30]))
    # passages par gare française, doublons avec les horaires publiés, numéros déjà pris
    st = defaultdict(list)
    for x in tableau(z, "stop_times.txt"): st[x.get("trip_id")].append(x)
    passages = defaultdict(list)     # (UIC, date) → [(heure, numéro)]
    for t in trips:
        n = t["_num"]
        for d in S.get(t.get("service_id"), ()):
            for x in st.get(t.get("trip_id"), ()):
                c = corres.get(x.get("stop_id"))
                if not c: continue
                h = sec(x.get("departure_time") or x.get("arrival_time"))
                if h is not None: passages[(c[0], d)].append((h, n))
    tot = Counter(); par_gare = Counter()
    for (u, d), P in passages.items():
        tot[d] += len(P)
        if d == J or d == DATES[4].isoformat(): par_gare[(u, d)] += len(P)
    L.append("- passages dans les gares du fichier SNCF : " + ", ".join(f"{d.isoformat()[5:]} {tot.get(d.isoformat(), 0)}" for d in DATES))
    jour_type = DATES[4].isoformat()
    L.append(f"- par gare le {jour_type} : " + ", ".join(f"{GARES[u][0]} {c}" for (u, d), c in sorted(par_gare.items(), key=lambda x: -x[1]) if d == jour_type))
    meme = Counter(); num_pris = Counter()
    for d in DATES:
        k = d.isoformat()
        for t in trips:
            if t["_num"] and k in S.get(t.get("service_id"), ()) and t["_num"] in NUMS_SNCF.get(k, ()): num_pris[k] += 1
    if not SANS_RESEAU:
        for u in fr[:25]:
            try: o = json.loads(telecharger(SITE + f"g/{u}.json", essais=1))
            except Exception: continue
            for d in DATES:
                k = d.isoformat(); pub = {(numero(p[2]), sec(p[1] or p[0])) for p in (o.get("p") or {}).get(k, [])}
                for h, n in passages.get((u, k), ()):
                    if any(n == pn and ph is not None and min((ph - h) % 86400, (h - ph) % 86400) <= 300 for pn, ph in pub): meme[k] += 1
    L.append("- passages déjà dans les horaires publiés (même numéro, même gare, à 5 min près) : " +
             (", ".join(f"{d.isoformat()[5:]} {meme.get(d.isoformat(), 0)}" for d in DATES) if not SANS_RESEAU else "non vérifié (essai sans réseau)"))
    L.append("- trains dont le numéro existe aussi dans le fichier SNCF le même jour : " + ", ".join(f"{d.isoformat()[5:]} {num_pris.get(d.isoformat(), 0)}" for d in DATES))
    PASSAGES[cle] = passages


PASSAGES = {}
PAR_NOM = []
SIMPLES = {}
simple = lambda t: re.sub(r"[^a-z]", "", __import__("unicodedata").normalize("NFKD", str(t or "").lower()).encode("ascii", "ignore").decode())


def p_direct():
    if SANS_RESEAU: L.append("(essai sans réseau : direct non interrogé)"); return
    for code, nom in TEMOINS.items():
        try:
            req = urllib.request.Request(TN + code + ".json", headers={"User-Agent": UA_TN, "Accept-Encoding": "gzip"})
            with urllib.request.urlopen(req, timeout=30) as r:
                b = r.read(); b = gzip.decompress(b) if r.headers.get("Content-Encoding") == "gzip" else b
            P = [p for p in (json.loads(b).get("passages") or []) if isinstance(p, dict)]
        except Exception as e:
            L.append(f"- {nom} : direct illisible ({e})"); continue
        vus = Counter(); attendus = Counter()
        for cle, passages in PASSAGES.items():
            prevus = [(h, n) for h, n in passages.get((code, J), []) if n]
            for h, n in prevus:
                ecart = [p for p in P if numero(str(p.get("n", ""))) == n]
                if ecart: vus[cle] += 1
            # trains de l'opérateur dans la fenêtre du direct (de 30 min avant à 3 h après maintenant)
            m = maintenant(); s = m.hour * 3600 + m.minute * 60
            attendus[cle] = sum(1 for h, n in prevus if -1800 <= h - s <= 3 * 3600)
        time.sleep(2)
        L.append(f"- {nom} ({code}) : {len(P)} passages dans le direct ; trains des opérateurs attendus dans la fenêtre : " +
                 (", ".join(f"{k} {v}" for k, v in attendus.items() if v) or "aucun") + " ; retrouvés dans le direct (même numéro) : " +
                 (", ".join(f"{k} {v}" for k, v in vus.items() if v) or "aucun"))


partie("Gares et trains du fichier SNCF", p_sncf)
partie("Catalogue transport.data.gouv.fr", p_catalogue)
for cle, nom, mots in SOURCES:
    partie(nom, p_source, cle, nom, mots)
partie("Le direct (Train Nomade) montre-t-il déjà ces trains ?", p_direct)
ecrire_sortie()
print("\n".join(L))
