"""Trains d'autres opérateurs absents du fichier SNCF, ajoutés chaque nuit aux horaires publiés : Eurostar (Thalys
compris), Renfe (AVE France-Espagne) et ZOU ! de Transdev Rail Sud Intermétropole (Marseille–Toulon–Nice, depuis juin
2025 ; type « ZOU ! », comme dans l'appli SNCF ; le direct de ces trains vient de Train Nomade, comme pour la SNCF).
Horaires publiés par les opérateurs sur transport.data.gouv.fr, sous Licence Ouverte 2.0 (réutilisation libre en
citant la source et sa date de mise à jour, notées dans etat.json).

- Source prête mais pas encore activée (« actif »: False) : laissée de côté par les publications, lue seulement par
  les essais sans publier (pour la vérifier avec les vraies données avant de l'activer). ZOU ! : activée le 26/12/2026
  avec la version 1.369 de l'appli, la première qui cite Transdev comme source de ces trains (les versions d'avant
  les affichent aussi, avec « Horaires prévus SNCF (ODbL) », comme les Eurostar et les AVE).

- Une source injoignable, illisible ou sans train dans la période est laissée de côté (journal, etat.json) : elle
  n'empêche jamais la publication des horaires SNCF. Les garde-fous de la nuit comptent les trains SNCF seuls.
- Seuls les trains qui s'arrêtent dans au moins une gare française sont gardés.
- Pas de doublon : un numéro déjà présent le même jour (fichier SNCF, ou source précédente) n'est pas ajouté ce jour-là.
- Gares rattachées aux gares du fichier SNCF (leur code UIC et leur nom) : à moins de 400 m, ou de même nom à moins
  de 3 km. Les autres (Londres, Amsterdam, Madrid…) prennent un code propre à la source (« eurostar:… ») et gardent
  leur nom : elles figurent dans le parcours des trains, sans tableau à elles.
- Tronçons retirés : Renfe publie, en plus du trajet complet d'un train, ses tronçons (mêmes gares aux mêmes heures),
  qui le doubleraient dans les tableaux ; seul le parcours le plus long est gardé.
- Heures à l'heure locale de chaque gare (Londres : une heure de moins que Paris).
- Arrêt où l'on peut seulement monter : sans arrivée ; seulement descendre : sans départ ; ni l'un ni l'autre (simple
  passage) : retiré.

Essai sans réseau : VLD_ETRANGERS_FICHIERS="eurostar=chemin;renfe=chemin;zou=chemin" ; avec VLD_SANS_RESEAU=1, rien n'est
téléchargé (une source sans fichier local est alors laissée de côté)."""
import csv, email.utils, gzip, io, json, math, os, re, time, unicodedata, urllib.request, zipfile
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo
from commun import DEPOT, journal, numero, uic

PAN = "https://transport.data.gouv.fr/api/datasets"   # catalogue, seulement si l'adresse connue ne donne rien
SOURCES = [
    {"cle": "eurostar", "nom": "Eurostar", "type": "Eurostar", "jeu": "eurostar-gtfs-plan-de-transport-et-temps-reel",
     "url": "https://www.data.gouv.fr/api/1/datasets/r/bfd97acd-63f3-4ea4-bfe8-70e4c7fd8d13"},
    {"cle": "renfe", "nom": "Renfe", "type": "AVE", "jeu": "horaires-ave-espagne-france",
     "url": "https://www.data.gouv.fr/api/1/datasets/r/eae0fa46-087a-4018-ada9-d8add124e635"},
    # Marseille–Nice : numéros 174xx, 9 gares ; le reste de ZOU ! (trains SNCF) est déjà dans le fichier SNCF
    {"cle": "zou", "nom": "ZOU ! Transdev", "type": "ZOU !", "jeu": "zou",
     "url": "https://www.data.gouv.fr/api/1/datasets/r/764d6d5b-d04e-4aa7-94b7-f8b2274d2964"},
]
PROCHE, PAR_NOM = 400, 3000   # mètres : même gare par la position, ou par le nom
LOCAUX = dict(x.split("=", 1) for x in os.environ.get("VLD_ETRANGERS_FICHIERS", "").split(";") if "=" in x)
SANS_RESEAU = os.environ.get("VLD_SANS_RESEAU") == "1"


def telecharger_date(url, essais=3):
    """Octets décompressés et date de mise à jour annoncée par le serveur (Last-Modified : AAAA-MM-JJ, ou '')."""
    derniere = None
    for i in range(essais):
        try:
            req = urllib.request.Request(url, headers={"Accept-Encoding": "gzip",
                                                       "User-Agent": "voie-libre-donnees (+https://github.com/" + DEPOT + ")"})
            with urllib.request.urlopen(req, timeout=90) as r:
                b = r.read(); lm = r.headers.get("Last-Modified", "")
                if r.headers.get("Content-Encoding", "") == "gzip": b = gzip.decompress(b)
            try: lm = email.utils.parsedate_to_datetime(lm).date().isoformat() if lm else ""
            except (TypeError, ValueError): lm = ""
            return b, lm
        except Exception as e:
            derniere = e; time.sleep(5 * (i + 1))
    raise RuntimeError(f"téléchargement impossible : {derniere}")


def lire(z, nom):
    """Lignes d'un fichier du GTFS, champs et valeurs sans espaces autour ([] si le fichier manque)."""
    if nom not in z.namelist(): return []
    return [{(k or "").strip(): (v or "").strip() for k, v in r.items() if isinstance(k, str) and isinstance(v, str)}
            for r in csv.DictReader(io.TextIOWrapper(z.open(nom), encoding="utf-8-sig"))]


def minutes(h):
    """« 7:01:00 », « 25:10:00 » ou « 08:05 » → minutes depuis le début du jour de service ; None sinon."""
    m = re.fullmatch(r"(\d{1,3}):(\d\d)(?::\d\d)?", h or "")
    return int(m.group(1)) * 60 + int(m.group(2)) if m else None


hm = lambda m: f"{m // 60:02d}:{m % 60:02d}"
simple = lambda t: re.sub(r"[^a-z]", "", unicodedata.normalize("NFKD", str(t or "").lower()).encode("ascii", "ignore").decode())


def distance(a, b):
    (la1, lo1), (la2, lo2) = a, b
    x = math.radians(lo2 - lo1) * math.cos(math.radians((la1 + la2) / 2)); y = math.radians(la2 - la1)
    return 6371000 * math.hypot(x, y)


def gares_sncf(z):
    """Gares du fichier SNCF : {code UIC: (nom, (lat, lon))}, position de la zone d'arrêt de préférence."""
    G = {}
    for s in lire(z, "stops.txt"):
        u = uic(s.get("stop_id"))
        if not u: continue
        try: pos = (float(s["stop_lat"]), float(s["stop_lon"]))
        except (KeyError, ValueError): continue
        if u not in G or s.get("stop_id", "").startswith("StopArea") or s.get("location_type") == "1": G[u] = (s.get("stop_name", ""), pos)
    return G


def nom_propre(n):
    """Nom affiché d'une gare étrangère : sans « Estación de tren » ; Londres en français."""
    n = re.sub(r"^\s*estaci[oó]n de tren\s+", "", n or "", flags=re.I).strip()
    return "Londres St-Pancras" if "pancras" in simple(n) else n


def rattacher(nom, pos, G, S):
    """Code UIC de la même gare du fichier SNCF (à moins de 400 m, ou de même nom à moins de 3 km), ou None."""
    if not pos: return None
    d, u = min(((distance(pos, g[1]), u) for u, g in G.items()), default=(1e9, None))
    if d <= PROCHE: return u
    nn = simple(nom)
    if len(nn) < 4: return None
    c = min(((distance(pos, G[u][1]), u) for u, sg in S.items() if len(sg) >= 4 and (nn in sg or sg in nn)), default=(1e9, None))
    return c[1] if c[0] <= PAR_NOM else None


def services(z, dates):
    """service_id → dates actives (AAAA-MM-JJ) parmi dates (calendar.txt, puis les exceptions de calendar_dates.txt)."""
    J = {d.strftime("%Y%m%d"): d for d in dates}; S = defaultdict(set)
    jsem = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]
    for c in lire(z, "calendar.txt"):
        for k, d in J.items():
            if c.get("start_date", "") <= k <= c.get("end_date", "") and c.get(jsem[d.weekday()]) == "1":
                S[c.get("service_id")].add(d.isoformat())
    for c in lire(z, "calendar_dates.txt"):
        d = J.get(c.get("date"))
        if not d: continue
        if c.get("exception_type") == "1": S[c.get("service_id")].add(d.isoformat())
        elif c.get("exception_type") == "2": S[c.get("service_id")].discard(d.isoformat())
    return S


def heure_locale(m, jour, A, Z):
    """Heure m (minutes, fuseau de l'opérateur A, jour de service jour) dans le fuseau Z de la gare."""
    j = datetime.fromisoformat(jour)   # heures du GTFS : comptées depuis « midi moins 12 h » du jour de service
    t = datetime(j.year, j.month, j.day, 12, tzinfo=A).astimezone(timezone.utc) - timedelta(hours=12) + timedelta(minutes=m)
    ecart = int((t.astimezone(A).utcoffset() - t.astimezone(Z).utcoffset()).total_seconds() // 60)
    return m - ecart if m - ecart >= 0 else m


def lire_source(src, z, dates, G, S):
    """Trains de la source qui s'arrêtent en France : ({date: {numéro: [parcours…]}}, {code: nom}, détails)."""
    ag = lire(z, "agency.txt")
    tzA = (ag[0].get("agency_timezone") if ag else "") or "Europe/Paris"
    A = ZoneInfo(tzA)
    stops = {s.get("stop_id"): s for s in lire(z, "stops.txt")}
    gare = lambda sid: (stops.get(sid) or {}).get("parent_station") if (stops.get(sid) or {}).get("parent_station") in stops else sid
    codes, noms, zones = {}, {}, {}

    def code(sid):
        g = gare(sid)
        if g not in codes:
            s, p = stops.get(g) or {}, stops.get(sid) or {}
            nom = nom_propre(s.get("stop_name") or p.get("stop_name") or g)
            pos = None
            for x in (s, p):
                try: pos = (float(x["stop_lat"]), float(x["stop_lon"])); break
                except (KeyError, ValueError): pass
            u = rattacher(nom, pos, G, S)
            codes[g] = u or f"{src['cle']}:{g}"
            if not u: noms[codes[g]] = nom
        return codes[g]

    def zone(sid):
        if sid not in zones:
            n = (stops.get(sid) or {}).get("stop_timezone") or (stops.get(gare(sid)) or {}).get("stop_timezone") or tzA
            try: zones[sid] = ZoneInfo(n) if n != tzA else A
            except Exception: zones[sid] = A
        return zones[sid]

    SV = services(z, dates)
    trajets = {}
    for t in lire(z, "trips.txt"):
        ds, n = SV.get(t.get("service_id")), numero(t.get("trip_short_name"))
        if ds and n.isdigit(): trajets[t.get("trip_id")] = (n, ds)
    arrets, passages = defaultdict(list), 0
    for r in lire(z, "stop_times.txt"):
        tid = r.get("trip_id")
        if tid not in trajets: continue
        a, d = minutes(r.get("arrival_time")), minutes(r.get("departure_time"))
        if a is None and d is None: continue
        monte, descend = r.get("pickup_type") != "1", r.get("drop_off_type") != "1"
        if not monte and not descend: passages += 1; continue   # simple passage
        try: seq = float(r.get("stop_sequence") or 0)
        except ValueError: seq = 0
        arrets[tid].append((seq, r.get("stop_id"), a if a is not None else d, d if d is not None else a, monte, descend))
    P = defaultdict(lambda: defaultdict(list)); hors_france = 0; locales = 0; fr = set()
    for tid, (n, ds) in trajets.items():
        base = []
        for _, sid, a, d, mo, de in sorted(arrets.get(tid, []), key=lambda x: x[0]):
            c = code(sid)
            if base and base[-1][0] == c:   # deux quais de la même gare à la suite : un seul arrêt
                p = base[-1]; base[-1] = (c, p[1], d, p[3] or mo, p[4] or de, p[5]); continue
            base.append((c, a, d, mo, de, zone(sid)))
        if len(base) < 2: continue
        ici = {c for c, *_ in base if c.isdigit() and c.startswith("87")}
        if not ici: hors_france += 1; continue
        fr |= ici
        for jour in ds:
            L = []
            for c, a, d, mo, de, Z in base:
                if Z is not A:
                    a2, d2 = heure_locale(a, jour, A, Z), heure_locale(d, jour, A, Z)
                    if (a2, d2) != (a, d): a, d = a2, d2; locales += 1
                L.append([c, hm(a) if de else "", hm(d) if mo else ""])
            P[jour][n].append(L)
    det = {"gares_fr": len(fr), "gares_etrangeres": sorted(set(noms.values())), "hors_france": hors_france,
           "passages_retires": passages, "heures_locales": locales}
    return P, noms, det


def meme_arret(x, y):
    """Même arrêt dans deux parcours : même gare, et mêmes heures là où les deux en ont une (au moins une)."""
    eg = [(a, b) for a, b in ((x[1], y[1]), (x[2], y[2])) if a and b]
    return x[0] == y[0] and bool(eg) and all(a == b for a, b in eg)


def sans_troncons(parcours):
    """Parcours d'un numéro le même jour, sans ceux dont chaque arrêt est déjà dans un autre : Renfe publie, en plus
    du trajet complet (Madrid → Marseille), ses tronçons (Figueres → Marseille), qui doubleraient le train dans les
    tableaux. Le plus long d'abord ; deux parcours qui ne se recouvrent pas (autre train du même numéro) restent."""
    garde = []
    for r in sorted(parcours, key=len, reverse=True):
        if not any(all(any(meme_arret(x, y) for y in k) for x in r) for k in garde): garde.append(r)
    return garde


def catalogue(src):
    """Adresses des fichiers GTFS du jeu de données d'après le catalogue de transport.data.gouv.fr (le plus récent
    d'abord : fin de validité, puis mise à jour)."""
    o = json.loads(telecharger_date(PAN, essais=2)[0])
    jeu = next((x for x in (o if isinstance(o, list) else o.get("data", [])) if x.get("slug") == src["jeu"]), None)
    R = [(str((r.get("metadata") or {}).get("end_date") or ""), str(r.get("updated") or ""), r.get("url") or r.get("original_url") or "")
         for r in (jeu or {}).get("resources") or [] if str(r.get("format") or "").lower() == "gtfs"]
    return [u for _, _, u in sorted(R, reverse=True) if u]


def une_source(src, dates, G, S, par_date, noms, produits):
    """Lit une source (adresse connue, sinon le catalogue) et ajoute ses trains ; détails pour etat.json."""
    raisons = []

    def fichiers():
        if src["cle"] in LOCAUX:
            with open(LOCAUX[src["cle"]], "rb") as f: yield f.read(), "", "fichier local"
            return
        if SANS_RESEAU: raisons.append("essai sans réseau, pas de fichier local"); return
        try: b, maj = telecharger_date(src["url"]); yield b, maj, src["url"]
        except Exception as e: raisons.append(str(e))
        try: autres = [u for u in catalogue(src) if u != src["url"]]
        except Exception as e: raisons.append(f"catalogue illisible : {e}"); autres = []
        for u in autres[:2]:
            try: b, maj = telecharger_date(u, essais=2); yield b, maj, u
            except Exception as e: raisons.append(str(e))

    for b, maj, url in fichiers():
        try: P, N, det = lire_source(src, zipfile.ZipFile(io.BytesIO(b)), dates, G, S)
        except Exception as e: raisons.append(f"fichier illisible ({e})"); continue
        if P: break
        raisons.append("aucun train dans la période")
    else:
        raise RuntimeError("; ".join(raisons) or "aucun fichier")
    ajoutes, pris, troncons = defaultdict(int), 0, 0
    for d in sorted(P):
        for n, Ls in P[d].items():
            if n in par_date[d]: pris += 1; continue   # numéro déjà pris ce jour-là : le fichier SNCF fait foi
            garde = sans_troncons(Ls); troncons += len(Ls) - len(garde)
            garde.sort(key=lambda L: L[0][2] or L[0][1]); par_date[d][n] = garde; produits[d][n] = src["type"]; ajoutes[d] += 1
    for c, nm in N.items(): noms.setdefault(c, nm)
    et = det["gares_etrangeres"]
    journal(f"nuit : {src['nom']} : {sum(ajoutes.values())} trains ajoutés ("
            + ", ".join(f"{d[5:]} {ajoutes.get(d, 0)}" for d in sorted(P)) + f"), {det['gares_fr']} gares en France, "
            + f"{len(et)} gares hors du fichier SNCF ({', '.join(et[:8])}{'…' if len(et) > 8 else ''}), "
            + f"{det['hors_france']} trains sans arrêt en France écartés, {pris} numéros déjà pris (non ajoutés), "
            + f"{troncons} tronçons d'un trajet déjà compté retirés, "
            + f"{det['passages_retires']} simples passages retirés, {det['heures_locales']} heures à l'heure locale"
            + (f" ; fichier du {maj}" if maj else "") + (f" ; {url}" if url != src["url"] else ""))
    return {"nom": src["nom"], "type": src["type"], "par_date": dict(sorted(ajoutes.items())), "maj": maj,
            "numeros_pris": pris, "source": "transport.data.gouv.fr", "licence": "Licence Ouverte 2.0"}


def ajouter(dates, z, par_date, noms, produits, toutes=False):
    """Ajoute aux horaires les trains des autres opérateurs ; renvoie {clé: détails} pour etat.json. Ne lève jamais
    d'erreur : une source qui échoue est seulement notée (journal, etat.json). toutes : avec les sources pas encore
    activées (essai sans publier)."""
    infos = {}
    try:
        G = gares_sncf(z); S = {u: simple(g[0]) for u, g in G.items()}
    except Exception as e:
        journal(f"nuit : trains des autres opérateurs laissés de côté (gares du fichier SNCF illisibles : {e})"); return {}
    for src in SOURCES:
        if not src.get("actif", True) and not toutes:
            journal(f"nuit : {src['nom']} : source prête, pas encore activée"); continue
        try:
            infos[src["cle"]] = une_source(src, dates, G, S, par_date, noms, produits)
        except Exception as e:
            infos[src["cle"]] = {"nom": src["nom"], "type": src["type"], "par_date": {}, "erreur": str(e)[:300]}
            journal(f"nuit : {src['nom']} laissé de côté ({str(e)[:300]}) : horaires SNCF publiés sans lui")
    return infos
