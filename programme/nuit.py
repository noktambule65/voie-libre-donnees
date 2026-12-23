#!/usr/bin/env python3
"""Préparation de la nuit, puis publication sur GitHub (branche « pages »).

1. Résume les relevés de voies des jours passés en statistiques par gare et par train
   (depuis le dernier changement de service, 2e dimanche de décembre).
2. Lit les horaires prévus SNCF (GTFS, environ 5 Mo : trains et cars TER) et prépare, pour la veille (trains après
   minuit, trains de nuit), aujourd'hui et les 7 jours suivants (format 2, lu par Voie libre) :
     t/<date>/<numéro sans ses 2 derniers chiffres>.json :
        {"v":2, "n":{numéro:[[ [code UIC, arrivée, départ], … ], …]}, "c":[numéros des cars TER],
         "p":{numéro: type (« TER », « Car TER », « TGV INOUI », « Intercités »…)},
         "g":{code UIC: nom}, "r":[codes UIC des simples arrêts de car]}
     g/<date>/<code UIC>.json : passages prévus dans la gare ce jour-là (format 3, un fichier par gare et par jour,
        pour chaque gare et chaque date publiée, même sans train : un fichier absent = date pas publiée)
        {"v":3, "maj":date de publication, "j":date, "d":[première, dernière date publiée],
         "p":[[arrivée, départ, numéro, origine, terminus, type], …], "g":{code UIC: nom}}
        (date = date de circulation du train : ses heures passent 24:00 après minuit ; arrivée vide à l'origine,
         départ vide au terminus)
     g/<code UIC>.json : ancien format (toutes les dates dans un fichier, « v »:2), publié jusqu'au FIN_ANCIEN_FORMAT
        pour les versions de l'appli d'avant la 1.358, puis plus du tout
     gares.json : nom de chaque gare
     trafic.json : nombre moyen de trains et cars TER par jour à chaque gare
3. Publie le tout (et la page de contrôle) en remplaçant la branche « pages » du dépôt.

Options : --sans-publier (prépare seulement, dans le dossier d'état) ; --essai (résume aussi le jour même)
"""
import csv, io, json, os, shutil, subprocess, sys, zipfile
from collections import defaultdict
from datetime import date, timedelta
from commun import (DEPOT, ETAT, RACINE, URL_GTFS, JOURS_HORAIRES, JOURS_BRUTS, maintenant, journal,
                    telecharger, uic, numero, cle_fichier, debut_service, jeton, masquer)
from releve import ouvrir


def resumer(b, auj, essai=False):
    """Ajoute aux statistiques chaque jour passé pas encore résumé (voie finale de chaque train dans chaque gare).
    essai : résume aussi le jour même (essai d'un seul passage sur GitHub, sans historique)."""
    jours = [r[0] for r in b.execute(f"""SELECT DISTINCT jour FROM jour_voie WHERE jour {'<=' if essai else '<'} ?
                                         AND jour NOT IN (SELECT jour FROM jours_resumes) ORDER BY jour""", (auj,))]
    for j in jours:
        service = debut_service(date.fromisoformat(j)).isoformat()
        b.execute("""INSERT INTO stats (service, uic, num, voie, n)
                     SELECT ?, uic, num, voie, 1 FROM jour_voie WHERE jour = ?
                     ON CONFLICT(service, uic, num, voie) DO UPDATE SET n = n + 1""", (service, j))
        b.execute("INSERT INTO jours_resumes (jour) VALUES (?)", (j,))
    limite = (date.fromisoformat(auj) - timedelta(days=JOURS_BRUTS)).isoformat()
    b.execute("DELETE FROM jour_voie WHERE jour < ?", (limite,))
    b.execute("DELETE FROM annule WHERE jour < ?", (limite,))
    b.commit()
    return jours


# familles d'arrêts du GTFS SNCF (« StopPoint:OCE<famille>-<UIC> ») → nom affiché ; les autres sont gardées telles quelles
PRODUITS = {"Train TER": "TER", "Car TER": "Car TER", "INTERCITES": "Intercités", "INTERCITES de nuit": "Intercités de nuit",
            "TramTrain": "Tram-train"}


def horaires(dates):
    """Arrêts prévus des trains et cars TER pour chaque date : {date: {num: [[ [uic, arr, dep], … ], …]}},
    noms des gares, numéros des cars TER par date, et codes des simples arrêts de car (sans train)."""
    f = os.environ.get("VLD_GTFS_FICHIER")          # essai sans réseau
    z = zipfile.ZipFile(io.BytesIO(open(f, "rb").read() if f else telecharger(URL_GTFS)))
    lire = lambda n: csv.DictReader(io.TextIOWrapper(z.open(n), encoding="utf-8-sig"))
    noms, noms_zone, ferre, routier = {}, {}, set(), set()
    for r in lire("stops.txt"):
        u = uic(r["stop_id"])
        if not u: continue
        sid = r["stop_id"]
        (noms if sid.startswith("StopPoint") else noms_zone).setdefault(u, r["stop_name"].strip())
        if sid.startswith("StopPoint"):   # « StopPoint:OCECar TER-… » : arrêt de car ; les autres familles : trains
            (routier if sid.split("-")[0] == "StopPoint:OCECar TER" else ferre).add(u)
    for u, n in noms_zone.items(): noms.setdefault(u, n.title())
    car_seul = routier - ferre
    type_ligne = {r["route_id"]: (r.get("route_type") or "").strip() for r in lire("routes.txt")}
    cles = {d.strftime("%Y%m%d"): d.isoformat() for d in dates}
    services = defaultdict(set)                      # service_id → dates (AAAA-MM-JJ)
    if "calendar.txt" in z.namelist():
        jsem = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]
        for r in lire("calendar.txt"):
            for d in dates:
                k = d.strftime("%Y%m%d")
                if r["start_date"] <= k <= r["end_date"] and r.get(jsem[d.weekday()]) == "1": services[r["service_id"]].add(d.isoformat())
    for r in lire("calendar_dates.txt"):
        k = r["date"].strip()
        if k in cles:
            if r["exception_type"].strip() == "1": services[r["service_id"]].add(cles[k])
            else: services[r["service_id"]].discard(cles[k])
    trajets = {}                                      # trip_id → (num, dates, car TER ?)
    for r in lire("trips.txt"):
        ds = services.get(r["service_id"])
        if ds: trajets[r["trip_id"]] = (numero(r.get("trip_short_name") or r.get("trip_headsign")), ds,
                                        type_ligne.get(r["route_id"]) == "3")
    arrets = defaultdict(list)                        # trip_id → [(ordre, uic, arr, dep)]
    famille = {}                                      # trip_id → famille de ses arrêts (« Train TER », « TGV INOUI »…)
    for r in lire("stop_times.txt"):
        if r["trip_id"] in trajets:
            arrets[r["trip_id"]].append((int(r["stop_sequence"]), uic(r["stop_id"]), r["arrival_time"][:5], r["departure_time"][:5]))
            famille.setdefault(r["trip_id"], r["stop_id"].split("-")[0].replace("StopPoint:OCE", ""))
    par_date = defaultdict(lambda: defaultdict(list))
    cars = defaultdict(set)                           # date → numéros des cars TER
    produits = defaultdict(dict)                      # date → {numéro : « TER », « Car TER », « TGV INOUI »…}
    for tid, (num, ds, car) in trajets.items():
        L = [[u, a, d] for _, u, a, d in sorted(arrets.get(tid, []))]
        if not num or not L: continue
        pr = "Car TER" if car else PRODUITS.get(famille.get(tid, ""), famille.get(tid, "") or "Train")
        for d in ds:
            par_date[d][num].append(L)
            if car: cars[d].add(num)
            produits[d].setdefault(num, pr)
    for d in par_date:
        for num in par_date[d]: par_date[d][num].sort(key=lambda L: L[0][2])
    return par_date, noms, cars, car_seul, produits


# l'ancien format des fichiers de gares (g/<code UIC>.json) n'est plus publié après cette date
FIN_ANCIEN_FORMAT = "2027-01-10"


def ecrire(chemin, obj):
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    with open(chemin, "w", encoding="utf-8") as f: json.dump(obj, f, ensure_ascii=False, separators=(",", ":"))


def preparer(b, auj, site):
    # la veille aussi : ses trains après minuit (heures au-delà de 24:00) et ses trains de nuit roulent aujourd'hui
    dates = [date.fromisoformat(auj) + timedelta(days=i) for i in range(-1, JOURS_HORAIRES)]
    par_date, noms, cars, car_seul, produits = horaires(dates)
    nom = lambda u: noms.get(u, u)
    shutil.rmtree(site, ignore_errors=True); os.makedirs(site)
    shutil.copy(os.path.join(RACINE, "site", "index.html"), site)
    open(os.path.join(site, ".nojekyll"), "w").close()
    # arrêts des trains et cars TER, avec les noms des gares du fichier (rien d'autre à télécharger pour les afficher)
    ntrains = 0
    for d, trains in par_date.items():
        groupes = defaultdict(dict)
        for num, L in trains.items(): groupes[cle_fichier(num)][num] = L; ntrains += 1
        for k, g in groupes.items():
            us = sorted({a[0] for L in g.values() for arr in L for a in arr})
            ecrire(os.path.join(site, "t", d, k + ".json"),
                   {"v": 2, "n": g, "c": sorted(n for n in g if n in cars[d]), "p": {n: produits[d].get(n, "Train") for n in g},
                    "g": {u: nom(u) for u in us}, "r": [u for u in us if u in car_seul]})
    # passages prévus par gare : arrivée et départ à chaque arrêt (arrivée vide à l'origine, départ vide au terminus)
    passages = defaultdict(lambda: defaultdict(list))
    for d, trains in par_date.items():
        for num, L in trains.items():
            pr = produits[d].get(num, "Train")
            for arr in L:
                orig, term = arr[0][0], arr[-1][0]
                for i, (u, a, dep) in enumerate(arr):
                    passages[u][d].append(["" if i == 0 else a, "" if i == len(arr) - 1 else dep, num, orig, term, pr])
    # voies relevées depuis le début du service (relevé facultatif : vide quand il ne tourne pas)
    service = debut_service(date.fromisoformat(auj)).isoformat()
    voies = defaultdict(lambda: defaultdict(dict))
    for u, num, v, n in b.execute("SELECT uic, num, voie, n FROM stats WHERE service = ?", (service,)):
        voies[u][num][v] = n
    njours = b.execute("SELECT COUNT(*) FROM jours_resumes WHERE jour >= ?", (service,)).fetchone()[0]
    gares_utiles = set(passages) | set(voies)
    toutes = sorted(par_date)
    for u in gares_utiles:
        p = {d: sorted(L, key=lambda x: (x[1] or x[0], x[2])) for d, L in sorted(passages.get(u, {}).items())}
        vs = {"depuis": service, "jours": njours, "voies": voies[u]} if voies.get(u) else {}
        # un fichier par jour publié (même vide) : l'appli ne lit que les jours qu'elle affiche
        for d in toutes:
            L = p.get(d, [])
            bouts = sorted({x[k] for x in L for k in (3, 4)})
            o = {"v": 3, "maj": auj, "j": d, "d": [toutes[0], toutes[-1]], "p": L, "g": {x: nom(x) for x in bouts}}
            o.update(vs)
            ecrire(os.path.join(site, "g", d, u + ".json"), o)
        if auj <= FIN_ANCIEN_FORMAT:
            bouts = sorted({x[k] for L in p.values() for x in L for k in (3, 4)})
            o = {"v": 2, "maj": auj, "p": p, "g": {x: nom(x) for x in bouts}}
            o.update(vs)
            ecrire(os.path.join(site, "g", u + ".json"), o)
    ecrire(os.path.join(site, "gares.json"), {u: noms.get(u, u) for u in sorted(gares_utiles)})
    # trafic de chaque gare : nombre moyen de trains et cars TER qui s'y arrêtent par jour (aujourd'hui et les jours
    # suivants publiés, sans la veille) ; sert à l'appli pour mettre en tête les gares les plus desservies autour de toi
    jours_t = sorted(par_date)[1:] or sorted(par_date)
    ecrire(os.path.join(site, "trafic.json"), {"v": 1, "maj": auj, "t": {
        u: round(sum(len(passages[u].get(d, [])) for d in jours_t) / len(jours_t)) for u in sorted(passages)}})
    dernier = {}
    try:
        with open(os.path.join(ETAT, "dernier_releve.json")) as f: dernier = json.load(f)
    except OSError: pass
    ecrire(os.path.join(site, "etat.json"), {"publie": maintenant().strftime("%Y-%m-%d %H:%M"), "depuis": service,
                                             "jours_releves": njours, "dernier_releve": dernier,
                                             "trains": ntrains, "gares": len(gares_utiles),
                                             "dates": sorted(par_date)})
    return ntrains, len(gares_utiles), njours


def publier(site):
    j = jeton()
    if not j: raise RuntimeError("pas de clé d'accès GitHub : rien n'est publié")
    url = f"https://x-access-token:{j}@github.com/{DEPOT}.git"
    g = lambda *a: subprocess.run(["git", "-C", site, *a], check=True, capture_output=True, text=True)
    try:
        g("init", "-q"); g("checkout", "-q", "-b", "pages")
        g("-c", "user.name=voie-libre-donnees", "-c", "user.email=voie-libre-donnees@users.noreply.github.com", "add", "-A")
        g("-c", "user.name=voie-libre-donnees", "-c", "user.email=voie-libre-donnees@users.noreply.github.com",
          "commit", "-q", "-m", f"Données du {maintenant():%d/%m/%Y %H:%M}")
        g("push", "-q", "--force", url, "pages")
    except subprocess.CalledProcessError as e:
        raise RuntimeError(masquer(f"publication impossible : {e.stderr or e}")) from None


def main():
    auj = maintenant().date().isoformat()
    b = ouvrir()
    jours = resumer(b, auj, "--essai" in sys.argv)
    site = os.path.join(ETAT, "site")
    try:
        nt, ng, nj = preparer(b, auj, site)
    except Exception as e:
        journal(f"nuit : préparation impossible : {e}"); return 1
    finally:
        b.close()
    journal(f"nuit : {len(jours)} jour(s) résumé(s), {nt} trains, {ng} gares, {nj} jours de relevés depuis le service")
    if "--sans-publier" in sys.argv: return 0
    try:
        publier(site); journal("nuit : publié")
    except Exception as e:
        journal(f"nuit : {e}"); return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
