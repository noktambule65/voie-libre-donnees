#!/usr/bin/env python3
"""Mesure ponctuelle, sans rien publier : peut-on ajouter aux horaires publiés les trains d'autres opérateurs qui
s'arrêtent en France ? ZOU ! Marseille–Toulon–Nice (Transdev Rail Sud Intermétropole), trains régionaux ZOU ! de la
Région Sud (pour vérifier qu'ils sont déjà dans le fichier SNCF), Rodalies de Catalunya (Renfe Cercanías) à
Latour-de-Carol, trains régionaux du Piémont (Trenitalia : Coni–Breil, Turin–Modane), European Sleeper (deux
sources), Trenitalia France.

Pour chaque source : catalogues (transport.data.gouv.fr, data.gouv.fr, data.renfe.com, Mobility Database : licence,
producteur, adresses), téléchargement (taille, durée), structure du fichier, où se trouve le numéro des trains, puis
une simulation de la nuit avec le programme lui-même (programme/etrangers.py : gares rattachées à celles du fichier
SNCF, heures locales, simples passages retirés, tronçons retirés, trains sans arrêt en France écartés, numéro déjà pris
le même jour par le fichier SNCF, Eurostar ou Renfe : train écarté) et ce qui en sortirait : trains par jour, gares
françaises desservies, rattachements à vérifier, arrêts en France sans gare rattachée, doublons probables (même gare,
même heure, autre numéro), heures qui reculent, temps d'arrêt nuls (arrêts techniques), exemples de passages dans des
gares témoins, temps réel publié par l'opérateur, et si le direct (Train Nomade) montre déjà ces trains.

Écrit mesures/faisabilite.md. Essai sans réseau : VLD_SANS_RESEAU=1, VLD_GTFS_FICHIER (fichier SNCF),
VLD_ETRANGERS_FICHIERS (Eurostar, Renfe : voir etrangers.py), VLD_FAIS_FICHIERS="clé=chemin;…" (pan, mdb : catalogues ;
clés des sources : fichiers des opérateurs)."""
import csv, gzip, io, json, os, re, sys, time, traceback, urllib.request, zipfile
from collections import Counter, defaultdict
from datetime import timedelta
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "programme"))
from commun import URL_GTFS, JOURS_HORAIRES, maintenant, numero, telecharger
import etrangers as E
from nuit import horaires

SANS_RESEAU = os.environ.get("VLD_SANS_RESEAU") == "1"
SORTIE = os.environ.get("VLD_SORTIE", "mesures/faisabilite.md")
LOCAUX = dict(x.split("=", 1) for x in os.environ.get("VLD_FAIS_FICHIERS", "").split(";") if "=" in x)
PAN = "https://transport.data.gouv.fr/api/datasets"
DGV = "https://www.data.gouv.fr/api/1/datasets/"
MDB_CSV = "https://files.mobilitydatabase.org/feeds_v2.csv"
TN = "https://api.trainnomade.fr/gare/"
UA = "voie-libre-donnees mesure (+https://github.com/noktambule65/voie-libre-donnees)"
UA_TN = "VoieLibre/mesure (voie-libre-donnees ; contact voielibreadc@gmail.com)"

maint = maintenant(); auj = maint.date(); J = auj.isoformat()
DATES = [auj + timedelta(days=i) for i in range(-1, JOURS_HORAIRES)]          # comme la nuit : veille → J+7
_d = auj + timedelta(days=14)
EXTRA = sorted({_d + timedelta(days=(1 - _d.weekday()) % 7), _d + timedelta(days=(5 - _d.weekday()) % 7)})  # mardi, samedi ordinaires
JT = [DATES[3].isoformat(), DATES[4].isoformat()]                                # jours des exemples
L = ["# Trains d'autres opérateurs : faisabilité de leur ajout aux horaires publiés", "",
     f"Mesuré le {maint:%Y-%m-%d %H:%M} (heure de Paris), sans rien publier. Jours de la nuit : {DATES[0]} → {DATES[-1]} ; "
     f"jours ordinaires comptés en plus : {', '.join(map(str, EXTRA))} ; exemples : {', '.join(JT)}.", ""]
RESUME = []
court = lambda v, n=90: (str(v) if len(str(v)) <= n else str(v)[:n] + "…")
forme = lambda s: re.sub(r"[A-Z]", "A", re.sub(r"[a-z]", "a", re.sub(r"\d", "9", s or "")))
mn = lambda h: (int(h.split(":")[0]) * 60 + int(h.split(":")[1])) if re.match(r"^\d+:\d\d", h or "") else None
cadre = lambda p: 42.2 <= p[0] <= 51.2 and -5.2 <= p[1] <= 8.4      # France et ses gares frontalières


def partie(titre, f, *a):
    L.extend(["", "## " + titre, ""]); t = time.time()
    try: f(*a)
    except Exception as e:
        L.append(f"**Erreur** : {e!r}"); L.extend("    " + x for x in traceback.format_exc().splitlines()[-8:])
    L.append(f"_(durée : {time.time() - t:.0f} s)_")


def charger(url, essais=1, delai=45, ua=UA):
    """Octets décompressés et durée du téléchargement (secondes)."""
    if url in LOCAUX: return open(LOCAUX[url], "rb").read(), 0.0
    if SANS_RESEAU: raise RuntimeError("essai sans réseau")
    t, der = time.time(), None
    for i in range(essais):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": ua, "Accept-Encoding": "gzip"})
            with urllib.request.urlopen(req, timeout=delai) as r:
                b = r.read()
                if r.headers.get("Content-Encoding") == "gzip": b = gzip.decompress(b)
            return b, time.time() - t
        except Exception as e:
            der = e; time.sleep(3 * (i + 1))
    raise RuntimeError(f"{type(der).__name__} : {court(der, 160)}")


def ecrire_sortie():
    os.makedirs(os.path.dirname(SORTIE) or ".", exist_ok=True)
    tete = L[:4] + ["## En bref", ""] + RESUME + [""]
    open(SORTIE, "w", encoding="utf-8").write("\n".join(tete + L[4:]) + "\n")


# ---------------- référence : fichier SNCF, avec Eurostar et Renfe ajoutés comme chaque nuit ----------------
B = {}


def p_base():
    f = os.environ.get("VLD_GTFS_FICHIER"); t = time.time()
    b = open(f, "rb").read() if f else telecharger(URL_GTFS)
    z = zipfile.ZipFile(io.BytesIO(b))
    par_date, noms, cars, car_seul, produits = horaires(DATES, z)
    sncf = {d.isoformat(): len(par_date.get(d.isoformat(), {})) for d in DATES}
    infos = E.ajouter(DATES, z, par_date, noms, produits)
    G = E.gares_sncf(z)
    B.update(par=par_date, noms=noms, prod=produits, G=G, S={u: E.simple(g[0]) for u, g in G.items()},
             fr={u: g for u, g in G.items() if u.startswith("87")})
    L.append(f"- fichier SNCF : {len(b) / 1e6:.1f} Mo, lu en {time.time() - t:.0f} s ; {len(G)} gares avec un code UIC "
             f"(dont {len(B['fr'])} en France)")
    L.append("- trains SNCF par jour : " + ", ".join(f"{k[5:]} {v}" for k, v in sncf.items()))
    for x in infos.values():
        L.append(f"- {x.get('nom')} : " + (f"absent ({court(x.get('erreur'), 200)})" if x.get("erreur") else
                 "trains ajoutés " + ", ".join(f"{d[5:]} {n}" for d, n in (x.get("par_date") or {}).items())))


nom = lambda u: B["noms"].get(u) or u
desc = lambda Lp: f"{nom(Lp[0][0])} → {nom(Lp[-1][0])}" if Lp else "?"


# ---------------- catalogues ----------------
CAT, MDB = [], []


def p_catalogues():
    try:
        o = json.loads(open(LOCAUX["pan"], encoding="utf-8").read() if "pan" in LOCAUX else charger(PAN, delai=90)[0])
        CAT.extend(o if isinstance(o, list) else o.get("data", []))
        L.append(f"- transport.data.gouv.fr : {len(CAT)} jeux de données")
    except Exception as e: L.append(f"- transport.data.gouv.fr illisible : {e}")
    try:
        t = open(LOCAUX["mdb"], encoding="utf-8").read() if "mdb" in LOCAUX else charger(MDB_CSV, delai=90)[0].decode("utf-8", "replace")
        MDB.extend(csv.DictReader(io.StringIO(t)))
        L.append(f"- Mobility Database : {len(MDB)} sources ; colonnes : `{court(', '.join(MDB[0].keys()) if MDB else '—', 400)}`")
    except Exception as e: L.append(f"- Mobility Database illisible : {e}")
    # jeux ferroviaires du catalogue français : opérateurs qui publient des horaires de trains
    mots = re.compile(r"train|ferr|rail|\bter\b|sncf|eurostar|thalys|renfe|trenitalia|sleeper|lyria|sncb|nmbs|\bcfl\b|sbb|cff|tchoo|tram-train", re.I)
    vus = []
    for d in CAT:
        modes = {str(m).lower() for r in d.get("resources") or [] for m in ((r.get("metadata") or {}).get("modes") or [])}
        if "rail" in modes or mots.search(f"{d.get('title')} {d.get('slug')}"): vus.append(d)
    L.append(f"- jeux de données ferroviaires (mode « rail » ou titre) : {len(vus)}")
    deja = {s.get("jeu") for s in E.SOURCES}
    for d in sorted(vus, key=lambda d: str(d.get("title")))[:80]:
        pub = d.get("publisher") or {}
        fm = sorted({str(r.get("format")) for r in d.get("resources") or [] if r.get("format")})
        L.append(f"  - {court(d.get('title'), 80)} · `{d.get('slug')}` · {court(pub.get('name') if isinstance(pub, dict) else pub, 40)} · "
                 f"licence {d.get('licence')} · {', '.join(fm)} · mis à jour {str(d.get('updated'))[:10]}" + (" · **déjà utilisé**" if d.get("slug") in deja else ""))


# ---------------- sources étudiées ----------------
MDB_ZIP = "https://files.mobilitydatabase.org/{0}/latest.zip"
TRSI = lambda d: "transdevrailsud" in E.simple(d.get("title")) or "trsi" in E.simple(d.get("slug"))
ZOU_REGION = lambda d: E.simple(d.get("title")) == "trainsregionauxzou"
TRENITALIA = lambda d: "trenitalia" in E.simple(f"{d.get('title')} {d.get('slug')}")
ES_DE = lambda t, r, a: "sleeper" in E.simple(a) or bool(re.match(r"^\s*ES\s*\d", (r.get("route_short_name") or "") + " ")) \
    or bool(re.match(r"^\s*ES\s*\d", t.get("trip_short_name") or ""))
SOURCES = [
    {"cle": "zou", "nom": "ZOU ! Marseille–Toulon–Nice (Transdev Rail Sud Intermétropole)", "type": "ZOU", "pan": TRSI,
     "datagouv": ["zou"], "mdb": ["tdg-83448"], "numero": "auto",
     "rt": ["https://www.data.gouv.fr/api/1/datasets/r/74db080b-3d7c-4f30-8811-b344e79f4092"],
     "temoins": ["87751008", "87755009", "87757625", "87756056"]},
    {"cle": "zou-region", "nom": "Trains régionaux ZOU ! de la Région Sud (déjà dans le fichier SNCF ?)", "type": "TER",
     "pan": ZOU_REGION, "mdb": ["tdg-83990", "tdg-83647"], "numero": "auto", "temoins": ["87756056", "87756833"]},
    {"cle": "rodalies", "nom": "Rodalies de Catalunya (Renfe Cercanías) : Latour-de-Carol, Cerbère", "type": "Rodalies",
     "ckan": "https://data.renfe.com/api/3/action/package_show?id=horarios-cercanias",
     "urls": ["https://ssl.renfe.com/ftransit/Fichero_CER_FOMENTO/fomento_transit.zip"], "mdb": ["mdb-2653"],
     "rt": ["https://gtfsrt.renfe.com/trip_updates.pb", "https://gtfsrt.renfe.com/vehicle_positions.pb"], "numero": "auto", "filtrer": True,
     "temoins": ["87611483", "87785006"]},
    {"cle": "piemonte", "nom": "Trains régionaux du Piémont (Trenitalia : Coni–Breil, Turin–Modane)", "type": "Regionale",
     "urls": ["https://api.smartdatanet.it/api/ServizioProgrammatoDelTrasportoPubblicoRegionePiemonteTreniRegionali_5188/attachment/5187/1/GTFS_RAIL_IT_PIE.zip",
              "http://www.dati.piemonte.it/allegati/tpl/GTFS_RAIL_IT_PIE.zip"],
     "mdb_mots": ["piemonte"], "numero": "auto", "filtrer": True, "temoins": ["87756833", "87756882", "87742007"]},
    {"cle": "sleeper", "nom": "European Sleeper (fichier de la Mobility Database)", "type": "European Sleeper",
     "urls": ["https://jbb.ghsq.de/gtfs/eu-es.gtfs.zip"], "mdb": ["mdb-3107"], "numero": "route_short_name",
     "temoins": ["87271007", "87296004", "87295600"]},
    {"cle": "sleeper-de", "nom": "European Sleeper dans le fichier allemand (gtfs.de, données DELFI)", "type": "European Sleeper",
     "urls": ["https://download.gtfs.de/germany/fv_free/latest.zip"], "numero": "auto", "filtrer": True, "trajet": ES_DE,
     "temoins": ["87271007", "87296004", "87295600"]},
    {"cle": "trenitalia", "nom": "Trenitalia France (Frecciarossa)", "type": "Frecciarossa", "pan": TRENITALIA,
     "urls": ["https://www.data.gouv.fr/api/1/datasets/r/bdecea2c-ebc9-4f22-812d-927e4a2e4bad"], "numero": "route_id",
     "fuseau": "Europe/Paris", "temoins": ["87686006", "87723197", "87751008", "87742007"]},
]


def adresses(c):
    """Fiches des catalogues (licence, producteur…) et adresses des fichiers à essayer, dans l'ordre."""
    gtfs, rt = [], list(c.get("rt", []))
    for slug in c.get("datagouv", []):
        try:
            o = json.loads(charger(DGV + slug + "/")[0]); org = o.get("organization") or {}
            L.append(f"- data.gouv.fr : **{o.get('title')}** · {org.get('name')} · licence **{o.get('license')}** · "
                     f"mis à jour {str(o.get('last_update'))[:10]} · fréquence {o.get('frequency')}")
            for r in o.get("resources") or []:
                fm = str(r.get("format") or "").lower(); u = r.get("url")
                L.append(f"  - « {court(r.get('title'), 60)} » · {fm} · {court(u, 100)} · {str(r.get('last_modified'))[:16]}"
                         + (f" · {int(r['filesize']) / 1e6:.2f} Mo" if r.get("filesize") else ""))
                if fm == "gtfs" and u and u not in gtfs: gtfs.append(u)
                if fm in ("gtfs-rt", "gtfsrt") and u and u not in rt: rt.append(u)
        except Exception as e: L.append(f"- data.gouv.fr « {slug} » illisible : {e}")
    for d in [d for d in CAT if c.get("pan") and c["pan"](d)]:
        pub = d.get("publisher") or {}
        L.append(f"- transport.data.gouv.fr : **{d.get('title')}** · `{d.get('slug')}` · producteur "
                 f"{pub.get('name') if isinstance(pub, dict) else pub} · licence **{d.get('licence')}** · mis à jour {d.get('updated')}")
        R = []
        for r in d.get("resources") or []:
            m = r.get("metadata") or {}; fm = str(r.get("format") or "").lower(); u = r.get("url") or r.get("original_url")
            L.append(f"  - « {court(r.get('title'), 60)} » · {fm} · {court(u, 100)}"
                     + (f" · validité {m.get('start_date')} → {m.get('end_date')}" if m.get("end_date") else "")
                     + (f" · mise à jour {str(r.get('updated'))[:16]}" if r.get("updated") else ""))
            if fm == "gtfs" and u: R.append((str(m.get("end_date") or ""), str(r.get("updated") or ""), u))
            elif fm == "gtfs-rt" and u: rt.append(u)
        gtfs += [u for *_, u in sorted(R, reverse=True)]
    if c.get("ckan"):
        try:
            o = json.loads(charger(c["ckan"])[0]).get("result") or {}
            L.append(f"- catalogue de l'opérateur : **{o.get('title')}** · licence **{o.get('license_title')}** "
                     f"({o.get('license_id')}, {o.get('license_url')}) · mis à jour {str(o.get('metadata_modified'))[:10]}")
            for r in o.get("resources") or []:
                u = r.get("url"); L.append(f"  - « {court(r.get('name'), 60)} » · {r.get('format')} · {court(u, 100)} · {str(r.get('last_modified'))[:16]}")
                if u and (str(r.get("format")).upper() == "GTFS" or u.lower().endswith(".zip")) and u not in gtfs: gtfs.append(u)
        except Exception as e: L.append(f"- catalogue de l'opérateur illisible : {e}")
    gtfs += [u for u in c.get("urls", []) if u not in gtfs]
    for r in MDB:
        texte = E.simple(f"{r.get('provider')} {r.get('name')}")
        if r.get("id") in c.get("mdb", []) or (r.get("data_type") == "gtfs" and c.get("mdb_mots")
                                                and all(m in texte for m in c["mdb_mots"]) and ("tren" in texte or "rail" in texte or "treni" in texte)):
            L.append(f"- Mobility Database `{r.get('id')}` · {court(r.get('provider'), 50)} · {court(r.get('name'), 50)} · état {r.get('status')} · "
                     f"source {court(r.get('urls.direct_download'), 90)} · licence {court(r.get('urls.license'), 90)}")
            for u in (r.get("urls.direct_download"), r.get("urls.latest")):
                if u and u not in gtfs: gtfs.append(u)
    gtfs += [MDB_ZIP.format(i) for i in c.get("mdb", []) if MDB_ZIP.format(i) not in gtfs]
    return gtfs, rt


def normaliser(z):
    """Fichiers rangés dans un dossier du zip remis à la racine ; textes qui ne sont pas en UTF-8 (Windows-1252)
    convertis. None si le zip n'a pas de trips.txt."""
    noms = z.namelist()
    t = "trips.txt" if "trips.txt" in noms else next((n for n in noms if n.endswith("/trips.txt")), None)
    if not t: return None
    pre, conv = t[:-len("trips.txt")], []
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zo:
        for n in noms:
            if not n.startswith(pre) or n.endswith("/"): continue
            b = z.read(n)
            if n.endswith(".txt"):
                try: b.decode("utf-8")
                except UnicodeDecodeError: b = b.decode("cp1252", "replace").encode("utf-8"); conv.append(n[len(pre):])
            zo.writestr(n[len(pre):], b)
    if pre: L.append(f"- fichiers rangés dans le dossier « {pre} » du zip")
    if conv: L.append(f"- textes convertis de Windows-1252 : {', '.join(conv)}")
    return zipfile.ZipFile(io.BytesIO(out.getvalue()))


def premier_fichier(c, urls):
    if c["cle"] in LOCAUX:
        b = open(LOCAUX[c["cle"]], "rb").read(); return normaliser(zipfile.ZipFile(io.BytesIO(b))), len(b), 0.0, "fichier local"
    for u in urls:
        try: b, dt = charger(u, delai=60)
        except Exception as e: L.append(f"- essai {court(u, 100)} : {e}"); continue
        try:
            z = normaliser(zipfile.ZipFile(io.BytesIO(b)))
            if z is None: raise zipfile.BadZipFile("pas de trips.txt")
        except zipfile.BadZipFile as e: L.append(f"- essai {court(u, 100)} : {len(b)} octets illisibles ({e}) ; début `{court(b[:60], 80)}`"); continue
        L.append(f"- **fichier lu** : {court(u, 110)} · {len(b) / 1e6:.2f} Mo en {dt:.1f} s"); return z, len(b), dt, u
    return None, 0, 0, ""


# ---------------- étude d'une source ----------------
def entete(z, n):
    if n not in z.namelist(): return []
    with z.open(n) as f: return next(csv.reader(io.TextIOWrapper(f, encoding="utf-8-sig")), [])


def bornes(z):
    ds = [x for c in E.lire(z, "calendar.txt") for x in (c.get("start_date", ""), c.get("end_date", ""))]
    ds += [c.get("date", "") for c in E.lire(z, "calendar_dates.txt") if c.get("exception_type") == "1"]
    ds = sorted(d for d in ds if re.fullmatch(r"\d{8}", d or ""))
    f = lambda d: f"{d[:4]}-{d[4:6]}-{d[6:]}"
    return (f(ds[0]), f(ds[-1])) if ds else ("?", "?")


def rattacher_arrets(z, seulement=None):
    """stop_id → (gare, code UIC rattaché ou None, nom, position, distance, méthode), comme lire_source ; seulement :
    arrêts à traiter (tous sinon)."""
    stops = {s.get("stop_id"): s for s in E.lire(z, "stops.txt")}
    gare = lambda sid: (stops.get(sid) or {}).get("parent_station") if (stops.get(sid) or {}).get("parent_station") in stops else sid
    cache, R = {}, {}
    for sid in stops:
        if seulement is not None and sid not in seulement: continue
        g = gare(sid)
        if g not in cache:
            s, p = stops.get(g) or {}, stops.get(sid) or {}
            n = E.nom_propre(s.get("stop_name") or p.get("stop_name") or g); pos = None
            for x in (s, p):
                try: pos = (float(x["stop_lat"]), float(x["stop_lon"])); break
                except (KeyError, ValueError, TypeError): pass
            if not pos or not cadre(pos): cache[g] = (None, n, pos, None, "")
            else:
                u = E.rattacher(n, pos, B["G"], B["S"]); dm = round(E.distance(pos, B["G"][u][1])) if u else None
                cache[g] = (u, n, pos, dm, ("position" if dm <= E.PROCHE else "nom") if u else "")
        R[sid] = (g,) + cache[g]
    return R, stops


def numeros(t, r):
    """Valeurs qui peuvent porter le numéro du train : {champ: numéro}."""
    out = {}
    for ch in ("trip_short_name", "trip_headsign", "route_short_name", "route_id", "trip_id", "block_id"):
        v = ((r if ch.startswith("route_") else t).get(ch) or "").strip()
        if not v: continue
        if v.isdigit(): out[ch] = numero(v)
        else:
            g = re.findall(r"(?<!\d)(\d{3,6})(?!\d)", v)
            if len(g) == 1: out[ch + " (chiffres)"] = numero(g[0])
            elif len(g) > 1: out.update({f"{ch} (groupe {i + 1})": numero(x) for i, x in enumerate(g[:3])})
    return out


def regle(c, t, r):
    n = numeros(t, r)
    if c["numero"] == "auto":
        for ch in ("trip_short_name", "trip_headsign", "route_short_name", "route_short_name (chiffres)", "trip_short_name (chiffres)"):
            if n.get(ch): return n[ch], ch
        return "", "aucun"
    for ch in (c["numero"], c["numero"] + " (chiffres)"):
        if n.get(ch): return n[ch], ch
    return "", "aucun"


def ecrire_csv(lignes, champs):
    s = io.StringIO(); w = csv.DictWriter(s, fieldnames=champs, extrasaction="ignore", lineterminator="\n")
    w.writeheader(); w.writerows(lignes); return s.getvalue()


def adapter(z, c, garder):
    """Copie en mémoire, comme le ferait l'intégration : numéro du train écrit dans trip_short_name (règle de la
    source), trajets limités à garder (gros fichiers), fuseau des gares imposé (fichier aux heures UTC)."""
    routes = {r.get("route_id"): r for r in E.lire(z, "routes.txt")}
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zo:
        for n in z.namelist():
            if n == "shapes.txt": continue
            if n == "trips.txt":
                rows = []
                for t in E.lire(z, n):
                    if garder is not None and t.get("trip_id") not in garder: continue
                    t["trip_short_name"] = regle(c, t, routes.get(t.get("route_id")) or {})[0]; rows.append(t)
                ch = entete(z, n); ch = [x.strip() for x in ch] + ([] if "trip_short_name" in [x.strip() for x in ch] else ["trip_short_name"])
                zo.writestr(n, ecrire_csv(rows, ch))
            elif n == "stop_times.txt" and garder is not None:
                s = io.StringIO(); w = csv.writer(s, lineterminator="\n")
                with z.open(n) as f:
                    rd = csv.reader(io.TextIOWrapper(f, encoding="utf-8-sig")); h = [x.strip() for x in next(rd)]; i = h.index("trip_id")
                    w.writerow(h)
                    for row in rd:
                        if len(row) > i and row[i].strip() in garder: w.writerow(row)
                zo.writestr(n, s.getvalue())
            elif n == "stops.txt" and c.get("fuseau"):
                rows = E.lire(z, n)
                for s in rows: s["stop_timezone"] = c["fuseau"]
                ch = [x.strip() for x in entete(z, n)]; ch += [] if "stop_timezone" in ch else ["stop_timezone"]
                zo.writestr(n, ecrire_csv(rows, ch))
            else: zo.writestr(n, z.read(n))
    return zipfile.ZipFile(io.BytesIO(out.getvalue()))


def arrets_de(z, garder):
    """stop_id utilisés par les trajets garder."""
    A = set()
    with z.open("stop_times.txt") as f:
        rd = csv.reader(io.TextIOWrapper(f, encoding="utf-8-sig")); h = [x.strip() for x in next(rd)]
        it, isid = h.index("trip_id"), h.index("stop_id")
        for row in rd:
            if len(row) > max(it, isid) and row[it].strip() in garder: A.add(row[isid].strip())
    return A


def trajets_en_france(z, R):
    """trip_id des trajets qui ont au moins un arrêt rattaché à une gare française (code 87…)."""
    fr, n = set(), 0
    with z.open("stop_times.txt") as f:
        rd = csv.reader(io.TextIOWrapper(f, encoding="utf-8-sig")); h = [x.strip() for x in next(rd)]
        it, isid = h.index("trip_id"), h.index("stop_id")
        for row in rd:
            n += 1
            if len(row) > max(it, isid):
                x = R.get(row[isid].strip())
                if x and x[1] and x[1].startswith("87"): fr.add(row[it].strip())
    return fr, n


def p_source(c):
    urls, rt = adresses(c)
    z, taille, dt, url = premier_fichier(c, urls)
    if not z:
        L.append("**Aucun fichier lisible.**"); RESUME.append(f"- **{c['nom']}** : aucun fichier lisible."); return
    t0 = time.time()
    L.extend(["", "### Fichier", ""])
    L.append("- contenu : " + ", ".join(f"{n} {z.getinfo(n).file_size / 1e6:.2f} Mo" for n in sorted(z.namelist())))
    for n in ("trips.txt", "routes.txt", "stops.txt", "stop_times.txt"): L.append(f"- colonnes de {n} : `{', '.join(entete(z, n))}`")
    for n, k in (("agency.txt", 4), ("feed_info.txt", 2), ("attributions.txt", 6)):
        for x in E.lire(z, n)[:k]: L.append(f"- {n} : `{court(json.dumps(x, ensure_ascii=False), 320)}`")
    d0, d1 = bornes(z); L.append(f"- circulations du {d0} au {d1}")
    routes = {r.get("route_id"): r for r in E.lire(z, "routes.txt")}
    agences = {a.get("agency_id"): a.get("agency_name", "") for a in E.lire(z, "agency.txt")}
    seule = next(iter(agences.values()), "") if len(agences) == 1 else ""
    trips = E.lire(z, "trips.txt")
    garder = None
    if c.get("trajet"):   # fichier d'un autre pays : seulement les trains de l'opérateur, et leurs arrêts
        garder = {t.get("trip_id") for t in trips
                  if c["trajet"](t, routes.get(t.get("route_id")) or {}, agences.get((routes.get(t.get("route_id")) or {}).get("agency_id") or "", "")
                                 if (routes.get(t.get("route_id")) or {}).get("agency_id") else seule)}
    R, stops = rattacher_arrets(z, arrets_de(z, garder) if garder is not None else None)
    fr, nst = trajets_en_france(z, R)
    if garder is None and c.get("filtrer"): garder = fr
    vus = [t for t in trips if (garder is None or t.get("trip_id") in garder)]
    L.append(f"- trajets : {len(trips)} ; lignes d'horaires : {nst} ; trajets avec un arrêt en France : {len(fr)}"
             + (f" ; trajets retenus pour l'étude : {len(vus)}" if garder is not None else ""))
    rr = Counter((routes.get(t.get("route_id")) or {}).get("route_id") for t in vus)
    L.append("- lignes concernées : " + "; ".join(
        f"`{court(k, 30)}` {court((routes.get(k) or {}).get('route_short_name'), 25)} « {court((routes.get(k) or {}).get('route_long_name'), 50)} » "
        f"type {(routes.get(k) or {}).get('route_type')} ×{v}" for k, v in rr.most_common(12)))
    # ----- numéros des trains -----
    SV = E.services(z, DATES + EXTRA)
    L.extend(["", "### Numéros des trains", ""])
    for t in vus[:6]: L.append(f"- trajet : `{court(json.dumps(t, ensure_ascii=False), 300)}`")
    champs, exemples = Counter(), defaultdict(list)
    par_h = defaultdict(lambda: defaultdict(lambda: defaultdict(set)))   # champ → date → numéro → trajets
    for t in vus:
        r = routes.get(t.get("route_id")) or {}; ns = numeros(t, r); ds = SV.get(t.get("service_id"), ())
        for ch, n in ns.items():
            champs[ch] += 1
            if len(exemples[ch]) < 5: exemples[ch].append(n)
            for d in ds: par_h[ch][d][n].add(t.get("trip_id"))
    for ch, k in champs.most_common():
        jr = [d.isoformat() for d in DATES if d.isoformat() in par_h[ch]]
        dbl = sum(1 for d in jr for n, ts in par_h[ch][d].items() if len(ts) > 1)
        pris = sum(1 for d in jr for n in par_h[ch][d] if n in B["par"].get(d, {}))
        tot = sum(len(par_h[ch][d]) for d in jr)
        L.append(f"- `{ch}` : {k} trajets sur {len(vus)} ; ex. {', '.join(exemples[ch])} ; sur les jours de la nuit : {tot} numéros-jours, "
                 f"{dbl} portés par plusieurs trajets le même jour, **{pris} déjà pris** (SNCF, Eurostar, Renfe)")
    regles = Counter(regle(c, t, routes.get(t.get("route_id")) or {})[1] for t in vus)
    L.append(f"- règle retenue « {c['numero']} » : " + ", ".join(f"{k} × {v}" for k, v in regles.most_common()))
    if vus and regles.get("aucun", 0) > len(vus) / 2:   # la règle ne trouve pas le numéro : meilleure autre hypothèse
        def note(ch):
            jr = [d.isoformat() for d in DATES if d.isoformat() in par_h[ch]]
            return (sum(1 for d in jr for ts in par_h[ch][d].values() if len(ts) > 1),
                    sum(1 for d in jr for n in par_h[ch][d] if n in B["par"].get(d, {})), -champs[ch])
        hyp = sorted((ch for ch in champs if champs[ch] >= 0.8 * len(vus)), key=note)
        if hyp:
            c = dict(c, numero=hyp[0])
            regles = Counter(regle(c, t, routes.get(t.get("route_id")) or {})[1] for t in vus)
            L.append(f"- **règle de repli pour la simulation : « {hyp[0]} »** (meilleure hypothèse : moins de numéros portés par "
                     f"plusieurs trajets, puis moins de numéros déjà pris) ; autres : {', '.join(hyp[1:4]) or '—'}")
    # ----- simulation de la nuit -----
    z2 = adapter(z, c, garder)
    P, N, det = E.lire_source({"cle": c["cle"], "nom": c["nom"], "type": c["type"]}, z2, DATES + EXTRA, B["G"], B["S"])
    L.extend(["", "### Simulation de la nuit (programme/etrangers.py)", ""])
    L.append(f"- lecture et simulation : {time.time() - t0:.0f} s (téléchargement : {dt:.0f} s)")
    L.append(f"- gares françaises desservies : {det['gares_fr']} ; arrêts hors du fichier SNCF : {len(det['gares_etrangeres'])} "
             f"({court(', '.join(det['gares_etrangeres']), 300)}) ; trajets sans arrêt en France écartés : {det['hors_france']} ; "
             f"simples passages retirés : {det['passages_retires']} ; heures mises à l'heure locale : {det['heures_locales']}")
    nm = lambda u: nom(u) if u.isdigit() else N.get(u, u)
    dsc = lambda Lp: f"{nm(Lp[0][0])} → {nm(Lp[-1][0])}" if Lp else "?"
    base = B["par"]; ajout, pris, tronc, G2 = Counter(), defaultdict(list), 0, defaultdict(dict)
    for d in DATES:
        k = d.isoformat()
        for n, Ls in (P.get(k) or {}).items():
            if n in base.get(k, {}): pris[k].append(n); continue
            g = E.sans_troncons(Ls); tronc += len(Ls) - len(g); G2[k][n] = g; ajout[k] += 1
    L.append("- trains qui s'arrêtent en France, par jour : " + ", ".join(f"{d.isoformat()[5:]} {len(P.get(d.isoformat()) or {})}" for d in DATES + EXTRA))
    L.append("- trains ajoutés : " + ", ".join(f"{d.isoformat()[5:]} {ajout.get(d.isoformat(), 0)}" for d in DATES)
             + f" ; tronçons retirés : {tronc}")
    npris = sum(len(v) for v in pris.values())
    ex_pris = [f"{k[5:]} n° {n} : ici {dsc(P[k][n][0])}, déjà {B['prod'].get(k, {}).get(n, '?')} {desc(base[k][n][0])}"
               for k, ns in sorted(pris.items()) for n in ns[:3]][:10]
    L.append(f"- **numéros déjà pris le même jour (train écarté) : {npris}**" + (" ; exemples : " + "; ".join(ex_pris) if npris else ""))
    # gares, arrêts nuls, heures qui reculent
    gares, nuls, arrets, recul, ex_recul = Counter(), Counter(), Counter(), 0, []
    for k in JT:
        for n, Ls in G2.get(k, {}).items():
            for Lp in Ls:
                prev = None
                for i, (u, a, dp) in enumerate(Lp):
                    h = mn(dp or a)
                    if prev is not None and h is not None and h < prev: recul += 1; ex_recul.append(f"{n} à {nom(u)}")
                    prev = h if h is not None else prev
                    if u.isdigit() and k == JT[0]:
                        gares[u] += 1
                        if 0 < i < len(Lp) - 1: arrets[u] += 1; nuls[u] += (a == dp and bool(a))
    L.append(f"- gares du fichier SNCF desservies le {JT[0]} (passages ; arrêts intermédiaires à 0 min) : " + ", ".join(
        f"{nom(u)} {v}{f' ({nuls[u]}/{arrets[u]} à 0 min)' if nuls[u] else ''}" for u, v in gares.most_common(40)))
    L.append(f"- heures qui reculent le long d'un parcours (jours témoins) : {recul}" + (f" ({', '.join(ex_recul[:6])})" if recul else ""))
    # rattachements
    util = {}
    for k in JT:
        for Ls in G2.get(k, {}).values():
            for Lp in Ls:
                for u, *_ in Lp: util[u] = 1
    lignes, douteux, perdus = [], [], []
    vus_g = set()
    for sid, (g, u, n, pos, dm, meth) in R.items():
        if g in vus_g: continue
        vus_g.add(g)
        if u and u in util:
            sg = B["S"].get(u, ""); sn = E.simple(n)
            ok = meth == "position" and (dm <= 150 or (len(sn) >= 4 and (sn[:5] in sg or sg[:5] in sn)))
            lignes.append(f"{n} → {B['G'][u][0]} ({u}) à {dm} m par {meth}" + ("" if ok else " **à vérifier**"))
            if not ok: douteux.append(n)
        elif not u and pos and cadre(pos):
            dmin, um = min(((E.distance(pos, g2[1]), u2) for u2, g2 in B["fr"].items()), default=(1e9, None))
            if dmin <= 5000: perdus.append(f"{n} (`{court(g, 30)}`, à {round(dmin)} m de {B['G'][um][0]})")
    L.append(f"- arrêts rattachés à une gare du fichier SNCF ({len(lignes)}) : " + "; ".join(sorted(lignes)[:60]))
    L.append(f"- **arrêts proches d'une gare française mais non rattachés ({len(perdus)})** : " + ("; ".join(perdus[:30]) or "aucun"))
    # doublons probables : même gare, même heure, autre numéro, au moins 2 arrêts communs (ou tous)
    us = {u for k in JT for Ls in G2.get(k, {}).values() for Lp in Ls for u, *_ in Lp if u.isdigit()}
    idx = defaultdict(list)
    for k in JT:
        for num, Ls in base.get(k, {}).items():
            for Lp in Ls:
                for u, a, dp in Lp:
                    if u in us: idx[(u, k)].append((a, dp, num))
    dbl = []
    for k in JT:
        for n, Ls in G2.get(k, {}).items():
            for Lp in Ls:
                m = Counter()
                for u, a, dp in Lp:
                    for a2, d2, n2 in idx.get((u, k), ()):
                        if n2 != n and ((dp and dp == d2) or (a and a == a2)): m[n2] += 1
                nfr = sum(1 for u, *_ in Lp if u.isdigit())
                for n2, v in m.items():
                    if v >= min(2, nfr): dbl.append(f"{k[5:]} n° {n} ({dsc(Lp)}) ≈ {B['prod'].get(k, {}).get(n2, '?')} {n2} ({v} arrêts)")
    L.append(f"- **doublons probables avec les horaires publiés (jours témoins) : {len(dbl)}**" + (" ; " + "; ".join(dbl[:10]) if dbl else ""))
    # exemples dans les gares témoins
    L.extend(["", "### Passages dans les gares témoins (après simulation)", ""])
    for u in c["temoins"]:
        for k in JT:
            E2 = []
            for n, Ls in (P.get(k) or {}).items():
                for Lp in (G2.get(k, {}).get(n) or (Ls if n in pris.get(k, []) else [])):
                    for i, (u2, a, dp) in enumerate(Lp):
                        if u2 == u:
                            E2.append((dp or a, f"{a or '  -  '} {dp or '  -  '} {n} {dsc(Lp)}" + (" **(numéro déjà pris : écarté)**" if n in pris.get(k, []) else "")))
            E2.sort(key=lambda x: mn(x[0]) or 0)
            L.append(f"- {nom(u)} ({u}) le {k} : {len(E2)} passages" + (" : " + " · ".join(x for _, x in E2[:40]) if E2 else ""))
    # temps réel de l'opérateur
    if rt:
        L.extend(["", "### Temps réel publié par l'opérateur", ""])
        ids = {t.get("trip_id") for t in trips}; ids_fr = fr
        for u in list(dict.fromkeys(rt))[:3]: temps_reel(u, ids, ids_fr, routes)
    # pour le résumé et le direct
    j1 = JT[0]
    TEMOINS_TN.update({u: c for u in c["temoins"]})
    PASSAGES_J[c["cle"]] = [(u, a, dp, n) for n, Ls in G2.get(J, {}).items() for Lp in Ls for u, a, dp in Lp if u.isdigit()]
    RESUME.append(f"- **{c['nom']}** : fichier {taille / 1e6:.1f} Mo ; trains en France le {j1[5:]} : {len(P.get(j1) or {})}, "
                  f"jours ordinaires {', '.join(str(len(P.get(d.isoformat()) or {})) for d in EXTRA)} ; ajoutés sur 9 jours : {sum(ajout.values())} ; "
                  f"numéros déjà pris : {npris} ; gares françaises : {det['gares_fr']} ; arrêts français non rattachés : {len(perdus)} ; "
                  f"rattachements à vérifier : {len(douteux)} ; doublons probables : {len(dbl)} ; règle du numéro : {regles.most_common(1)[0][0] if regles else '—'}")


# ---------------- temps réel (GTFS-RT, protobuf lu sans bibliothèque) ----------------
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
        elif t == 1: v = b[i:i + 8]; i += 8
        elif t == 2: l, i = varint(b, i); v = b[i:i + l]; i += l
        elif t == 5: v = b[i:i + 4]; i += 4
        else: raise ValueError(f"type {t}")
        if i > n: raise ValueError("dépassement")
        out.append((f, t, v))
    return out


def txt(v):
    try: return v.decode("utf-8")
    except Exception: return ""


def signe(v): return v - (1 << 64) if v >= 1 << 63 else v


def entites(b):
    """[{id, trip_id, route_id, start_date, vehicule, arrets, retards}] d'un flux GTFS-RT."""
    out = []
    for f, t, v in champs(b):
        if f != 2 or t != 2: continue
        e = {"arrets": 0, "retards": []}
        for f2, t2, v2 in champs(v):
            if f2 == 1 and t2 == 2: e["id"] = txt(v2)
            elif f2 in (3, 4) and t2 == 2:
                e["sorte"] = "trajet" if f2 == 3 else "position"
                for f3, t3, v3 in champs(v2):
                    if f3 == 1 and t3 == 2:
                        for f4, t4, v4 in champs(v3):
                            if t4 == 2: e[{1: "trip_id", 2: "start_time", 3: "start_date", 5: "route_id"}.get(f4, f"t{f4}")] = txt(v4)
                    elif t3 == 2 and ((f2 == 3 and f3 == 3) or (f2 == 4 and f3 == 8)):
                        e["vehicule"] = " ".join(txt(v4) for f4, t4, v4 in champs(v3) if t4 == 2 and f4 in (1, 2))
                    elif f2 == 3 and f3 == 2 and t3 == 2:
                        e["arrets"] += 1
                        for f4, t4, v4 in champs(v3):
                            if f4 in (2, 3) and t4 == 2:
                                for f5, t5, v5 in champs(v4):
                                    if f5 == 1 and t5 == 0 and signe(v5): e["retards"].append(signe(v5))
            elif f2 == 5: e["sorte"] = "alerte"
        out.append(e)
    return out


def temps_reel(url, ids, ids_fr, routes):
    try: b, dt = charger(url, delai=40)
    except Exception as e: L.append(f"- {court(url, 100)} : illisible ({e})"); return
    try: E2 = entites(b)
    except Exception as e: L.append(f"- {court(url, 100)} : {len(b)} octets, non décodés ({e}) ; début `{court(b[:40], 80)}`"); return
    tr = [e for e in E2 if e.get("trip_id")]
    connus = sum(1 for e in tr if e["trip_id"] in ids); en_fr = [e for e in tr if e["trip_id"] in ids_fr]
    L.append(f"- {court(url, 100)} : {len(b)} octets en {dt:.1f} s ; {len(E2)} entités ({', '.join(f'{k} {v}' for k, v in Counter(e.get('sorte', '?') for e in E2).items())}) ; "
             f"trajets reconnus dans le fichier d'horaires : {connus}/{len(tr)} ; dont trajets qui s'arrêtent en France : {len(en_fr)} ; "
             f"retards non nuls : {sum(len(e['retards']) for e in E2)}")
    for e in (en_fr or tr)[:4]:
        L.append(f"  - `{court(json.dumps({k: v for k, v in e.items() if k != 'retards'} | {'retards': e['retards'][:6]}, ensure_ascii=False), 260)}`")


# ---------------- le direct (Train Nomade) ----------------
TEMOINS_TN, PASSAGES_J = {}, {}


def p_direct():
    if SANS_RESEAU: L.append("(essai sans réseau)"); return
    m = maintenant(); s = m.hour * 60 + m.minute; demandes = 0
    for u in TEMOINS_TN:
        att = {k: [(dp or a, n) for u2, a, dp, n in P_ if u2 == u and mn(dp or a) is not None and -30 <= mn(dp or a) - s <= 180]
               for k, P_ in PASSAGES_J.items()}
        att = {k: v for k, v in att.items() if v}
        if not att: L.append(f"- {nom(u)} ({u}) : aucun train de ces opérateurs dans la fenêtre du direct (de 30 min avant à 3 h après)"); continue
        if demandes >= 8: L.append(f"- {nom(u)} : non interrogé (8 gares déjà)"); continue
        demandes += 1
        try:
            b, _ = charger(TN + u + ".json", ua=UA_TN, delai=30)
            T = [p for p in (json.loads(b).get("passages") or []) if isinstance(p, dict)]
        except Exception as e: L.append(f"- {nom(u)} : direct illisible ({e})"); continue
        nums = {numero(str(p.get("n", ""))) for p in T}
        L.append(f"- {nom(u)} ({u}) : {len(T)} passages dans le direct ; " + " ; ".join(
            f"{k} : {len(v)} attendus ({', '.join(f'{h} {n}' for h, n in v[:6])}), retrouvés {sum(1 for _, n in v if n in nums)}" for k, v in att.items()))
        time.sleep(2)


partie("Référence : fichier SNCF, avec Eurostar et Renfe ajoutés comme chaque nuit", p_base)
partie("Catalogues", p_catalogues)
for c in SOURCES:
    if B: partie(c["nom"], p_source, c)
partie("Le direct (Train Nomade) montre-t-il déjà ces trains ?", p_direct)
ecrire_sortie()
print("\n".join(L))
