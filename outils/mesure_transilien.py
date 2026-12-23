#!/usr/bin/env python3
"""Mesure ponctuelle, sans rien publier : fichier des horaires Transilien de la SNCF (RER et Transilien).
Répond aux questions posées avant de l'ajouter à Voie libre (dépôt séparé) :
 1. combien de trains par gare, et quelle taille auraient les fichiers de gares (format actuel, 9 jours) ;
 2. les RER A et B y sont-ils en entier ;
 3. comment les gares sont codées (code UIC à 8 chiffres comme le reste ?) ;
 4. quels trains sont aussi dans le fichier TER, Intercités et TGV (à ne pas compter deux fois) ;
 5. sous quel numéro les trains y figurent, comparé au direct (Train Nomade, codes de mission KANE18…).
Écrit mesures/transilien.md."""
import csv, gzip, io, json, os, re, sys, time, urllib.request, zipfile
from collections import Counter, defaultdict
from datetime import date, timedelta
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "programme"))
from commun import URL_GTFS, maintenant, numero, telecharger, uic

URL_TR = "https://eu.ftp.opendatasoft.com/sncf/gtfs/transilien-gtfs.zip"
TN = "https://api.trainnomade.fr/gare/"
auj = maintenant().date()
dates = [auj + timedelta(days=i) for i in range(-1, 8)]
J = auj.isoformat()
L = ["# Horaires Transilien (RER et Transilien) : mesure avant intégration", "",
     f"Mesuré le {maintenant():%Y-%m-%d %H:%M} (heure de Paris), sans rien publier. Jour étudié : {J}.", ""]
def sortie():
    os.makedirs("mesures", exist_ok=True)
    open("mesures/transilien.md", "w", encoding="utf-8").write("\n".join(L) + "\n"); print("\n".join(L))

t0 = time.time(); brut = telecharger(URL_TR)
z = zipfile.ZipFile(io.BytesIO(brut))
L += [f"- Fichier : {len(brut)/1e6:.1f} Mo, lu en {time.time()-t0:.0f} s ; contenu : " +
      ", ".join(f"{i.filename} ({i.file_size/1e6:.1f} Mo)" for i in z.infolist()), ""]
lire = lambda n: csv.DictReader(io.TextIOWrapper(z.open(n), encoding="utf-8-sig")) if n in z.namelist() else []

# --- réseaux et lignes ---
agences = {r.get("agency_id", ""): r.get("agency_name", "") for r in lire("agency.txt")}
routes = {r["route_id"]: r for r in lire("routes.txt")}
L += ["## Lignes", "", "Agences : " + ", ".join(f"{k or '—'} = {v}" for k, v in agences.items()), ""]

# --- calendrier ---
cles = {d.strftime("%Y%m%d"): d.isoformat() for d in dates}
services = defaultdict(set); bornes = []
if "calendar.txt" in z.namelist():
    jsem = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]
    for r in lire("calendar.txt"):
        bornes += [r["start_date"], r["end_date"]]
        for d in dates:
            k = d.strftime("%Y%m%d")
            if r["start_date"] <= k <= r["end_date"] and r.get(jsem[d.weekday()]) == "1": services[r["service_id"]].add(d.isoformat())
for r in lire("calendar_dates.txt"):
    k = r["date"].strip(); bornes.append(k)
    if k in cles:
        if r["exception_type"].strip() == "1": services[r["service_id"]].add(cles[k])
        else: services[r["service_id"]].discard(cles[k])
if bornes: L += [f"Période couverte par le fichier : du {min(bornes)} au {max(bornes)}.", ""]

# --- trajets ---
trajets = {}
exemples = []
for r in lire("trips.txt"):
    ds = services.get(r["service_id"])
    if not ds: continue
    trajets[r["trip_id"]] = (r.get("trip_short_name", "").strip(), r.get("trip_headsign", "").strip(), r["route_id"], ds)
    if len(exemples) < 12: exemples.append(r)
arrets = defaultdict(list)
codes = Counter(); ex_codes = []; sans_uic = Counter()
for r in lire("stop_times.txt"):
    tid = r["trip_id"]
    if tid not in trajets: continue
    sid = r["stop_id"]; u = uic(sid)
    if not u:
        sans_uic[sid] += 1; continue
    arrets[tid].append((int(r["stop_sequence"]), u, r["arrival_time"][:5], r["departure_time"][:5]))
noms = {}
for r in lire("stops.txt"):
    u = uic(r["stop_id"]); f = re.sub(r"\d{6,}.*$", "…", r["stop_id"])
    codes[f] += 1
    if len(ex_codes) < 6: ex_codes.append(r["stop_id"])
    if u: noms.setdefault(u, r["stop_name"].strip())
L += ["## 3. Codes des gares", "",
      "Familles d'identifiants : " + ", ".join(f"`{k}` × {v}" for k, v in codes.most_common(8)),
      "Exemples : " + ", ".join(f"`{x}`" for x in ex_codes),
      f"Arrêts sans code UIC à 8 chiffres dans les horaires : {sum(sans_uic.values())} passages" +
      (" (ex. " + ", ".join(f"`{k}`" for k, _ in sans_uic.most_common(4)) + ")" if sans_uic else ""), ""]

# --- lignes : trajets du jour ---
par_ligne = Counter(); gares_ligne = defaultdict(set)
for tid, (num, hs, rid, ds) in trajets.items():
    if J in ds:
        rt = routes.get(rid, {}); nom = (rt.get("route_short_name") or rt.get("route_long_name") or rid).strip()
        cle = f"{nom} ({agences.get(rt.get('agency_id',''), rt.get('agency_id',''))}, type {rt.get('route_type','')})"
        par_ligne[cle] += 1
        for _, u, _, _ in arrets.get(tid, []): gares_ligne[cle].add(u)
L += ["Trains du jour par ligne :", ""] + [f"- {k} : {v} trains, {len(gares_ligne[k])} gares" for k, v in par_ligne.most_common()] + [""]

# --- 2. RER A et B ---
def gares_de(motif):
    s = set()
    for k in gares_ligne:
        if re.match(motif, k): s |= gares_ligne[k]
    return s
for nom_l, motif, temoins in (("RER A", r"^(RER )?A \(", ["Saint-Germain", "Cergy", "Poissy", "Boissy", "Marne-la-Vall", "Vincennes", "Nation", "Châtelet", "Défense", "Nanterre"]),
                              ("RER B", r"^(RER )?B \(", ["Robinson", "Saint-Rémy", "Massy", "Denfert", "Luxembourg", "Châtelet", "Gare du Nord", "Aéroport", "Mitry"])):
    g = gares_de(motif); ns = sorted(noms.get(u, u) for u in g)
    trouves = [t for t in temoins if any(t.lower() in n.lower() for n in ns)]
    L += [f"## 2. {nom_l}", "", f"{len(g)} gares desservies dans le fichier ; gares témoins trouvées : {', '.join(trouves) or 'aucune'} ; "
          f"absentes : {', '.join(t for t in temoins if t not in trouves) or 'aucune'}.", ""]

# --- 1. trains par gare et taille des fichiers (format actuel : une gare, 9 jours) ---
passages = defaultdict(lambda: defaultdict(list))
for tid, (num, hs, rid, ds) in trajets.items():
    A = sorted(arrets.get(tid, []))
    if not A: continue
    rt = routes.get(rid, {}); ty = (rt.get("route_short_name") or "Transilien").strip()
    n = numero(num) or hs
    for d in ds:
        for i, (_, u, a, dep) in enumerate(A):
            passages[u][d].append(["" if i == 0 else a, "" if i == len(A) - 1 else dep, n, A[0][1], A[-1][1], ty])
jour = sorted(((len(p.get(J, [])), u) for u, p in passages.items()), reverse=True)
L += ["## 1. Trains par gare et taille des fichiers", "",
      f"{len(passages)} gares avec des trains ; passages du jour dans toutes les gares : {sum(n for n, _ in jour)}.", "",
      "| Gare | Code | Trains du jour | Fichier 9 jours, brut | compressé |", "|---|---|---|---|---|"]
for n, u in jour[:15]:
    p = {d: sorted(v, key=lambda x: (x[1] or x[0], x[2])) for d, v in sorted(passages[u].items())}
    bouts = sorted({x[k] for v in p.values() for x in v for k in (3, 4)})
    o = json.dumps({"v": 2, "maj": J, "p": p, "g": {b: noms.get(b, b) for b in bouts}}, ensure_ascii=False, separators=(",", ":")).encode()
    L.append(f"| {noms.get(u, u)} | {u} | {n} | {len(o)/1e3:.0f} Ko | {len(gzip.compress(o, 9))/1e3:.1f} Ko |")
L.append("")

# --- 4. trains aussi dans le fichier TER, Intercités, TGV ---
try:
    zp = zipfile.ZipFile(io.BytesIO(telecharger(URL_GTFS)))
    lp = lambda n: csv.DictReader(io.TextIOWrapper(zp.open(n), encoding="utf-8-sig"))
    sp = defaultdict(set)
    for r in lp("calendar_dates.txt"):
        if r["date"].strip() == auj.strftime("%Y%m%d") and r["exception_type"].strip() == "1": sp[r["service_id"]].add(J)
    nums_p = {numero(r.get("trip_short_name", "")) for r in lp("trips.txt") if J in sp.get(r["service_id"], set())}
    nums_t = {numero(v[0]) for v in trajets.values() if J in v[3] and v[0]}
    commun_ = sorted(nums_p & nums_t)
    lig = Counter()
    for tid, (num, hs, rid, ds) in trajets.items():
        if J in ds and numero(num) in nums_p:
            rt = routes.get(rid, {}); lig[(rt.get("route_short_name") or rid)] += 1
    gares_p = set()
    for r in lp("stop_times.txt"):
        u = uic(r["stop_id"])
        if u: gares_p.add(u)
    gc = set(passages) & gares_p
    L += ["## 4. Trains et gares en commun avec le fichier actuel (TER, Intercités, TGV)", "",
          f"Trains du jour dans les deux fichiers : {len(commun_)} sur {len(nums_t)} du fichier Transilien" +
          (" ; lignes concernées : " + ", ".join(f"{k} × {v}" for k, v in lig.most_common(8)) if lig else "") +
          (f" ; exemples : {', '.join(commun_[:10])}" if commun_ else "") + ".",
          f"Gares présentes dans les deux : {len(gc)} (ex. {', '.join(sorted(noms.get(u, u) for u in gc)[:8])}).", ""]
except Exception as e:
    L += ["## 4. Trains en commun", "", f"Comparaison impossible : {e}", ""]

# --- 5. numéros des trains et direct ---
L += ["## 5. Numéros des trains et direct", "", "Exemples de trajets du fichier (numéro, destination affichée, ligne) :", ""]
for r in exemples:
    rt = routes.get(r["route_id"], {})
    L.append(f"- numéro `{r.get('trip_short_name','')}` · destination `{r.get('trip_headsign','')}` · ligne `{rt.get('route_short_name','')}`")
L.append("")
for cible in ("Châtelet", "Paris Nord"):
    us = [u for u in passages if cible.lower() in noms.get(u, "").lower()]
    if not us: L += [f"{cible} : gare introuvable dans le fichier.", ""]; continue
    u = max(us, key=lambda x: len(passages[x].get(J, [])))
    try:
        req = urllib.request.Request(TN + u + ".json", headers={"User-Agent": "voie-libre-donnees mesure", "Accept-Encoding": "gzip"})
        with urllib.request.urlopen(req, timeout=30) as r:
            b = r.read(); b = gzip.decompress(b) if r.headers.get("Content-Encoding") == "gzip" else b
        o = json.loads(b); P = o.get("passages", [])
        nums = {numero(x[2]) for x in passages[u].get(J, [])}; mis = {x for x in nums}
        hs = {v[1] for v in trajets.values() if J in v[3]}
        par_num = sum(1 for x in P if numero(str(x.get("n", ""))) in nums)
        par_hs = sum(1 for x in P if str(x.get("n", "")) in hs)
        L += [f"{noms.get(u, u)} ({u}) : {len(P)} trains dans le direct ; reconnus par leur numéro : {par_num} ; "
              f"par leur code de mission : {par_hs}. Exemples du direct : " +
              ", ".join(f"`{x.get('n')}` ({x.get('pr','')})" for x in P[:8]) + ".", ""]
    except Exception as e:
        L += [f"{cible} : direct illisible ({e}).", ""]
sortie()
