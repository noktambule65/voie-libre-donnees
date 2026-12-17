#!/usr/bin/env python3
"""Préparation de la nuit, puis publication sur GitHub (branche « pages »).

1. Résume les relevés de voies des jours passés en statistiques par gare et par train
   (depuis le dernier changement de service, 2e dimanche de décembre).
2. Lit les horaires prévus SNCF (GTFS, environ 5 Mo) et prépare, pour aujourd'hui et les 2 jours suivants :
     t/<date>/<numéro sans ses 2 derniers chiffres>.json : arrêts de chaque train [code UIC, arrivée, départ]
     g/<code UIC>.json : passages prévus dans la gare et voies relevées pour chaque train
     gares.json : nom de chaque gare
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


def horaires(dates):
    """Arrêts prévus des trains pour chaque date : {date: {num: [[ [uic, arr, dep], … ], …]}} et noms des gares."""
    f = os.environ.get("VLD_GTFS_FICHIER")          # essai sans réseau
    z = zipfile.ZipFile(io.BytesIO(open(f, "rb").read() if f else telecharger(URL_GTFS)))
    lire = lambda n: csv.DictReader(io.TextIOWrapper(z.open(n), encoding="utf-8-sig"))
    noms, noms_zone = {}, {}
    for r in lire("stops.txt"):
        u = uic(r["stop_id"])
        if not u: continue
        (noms if r["stop_id"].startswith("StopPoint") else noms_zone).setdefault(u, r["stop_name"].strip())
    for u, n in noms_zone.items(): noms.setdefault(u, n.title())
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
    trajets = {}                                      # trip_id → (num, dates)
    for r in lire("trips.txt"):
        ds = services.get(r["service_id"])
        if ds: trajets[r["trip_id"]] = (numero(r.get("trip_short_name") or r.get("trip_headsign")), ds)
    arrets = defaultdict(list)                        # trip_id → [(ordre, uic, arr, dep)]
    for r in lire("stop_times.txt"):
        if r["trip_id"] in trajets:
            arrets[r["trip_id"]].append((int(r["stop_sequence"]), uic(r["stop_id"]), r["arrival_time"][:5], r["departure_time"][:5]))
    par_date = defaultdict(lambda: defaultdict(list))
    for tid, (num, ds) in trajets.items():
        L = [[u, a, d] for _, u, a, d in sorted(arrets.get(tid, []))]
        if not num or not L: continue
        for d in ds: par_date[d][num].append(L)
    for d in par_date:
        for num in par_date[d]: par_date[d][num].sort(key=lambda L: L[0][2])
    return par_date, noms


def ecrire(chemin, obj):
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    with open(chemin, "w", encoding="utf-8") as f: json.dump(obj, f, ensure_ascii=False, separators=(",", ":"))


def preparer(b, auj, site):
    dates = [date.fromisoformat(auj) + timedelta(days=i) for i in range(JOURS_HORAIRES)]
    par_date, noms = horaires(dates)
    shutil.rmtree(site, ignore_errors=True); os.makedirs(site)
    shutil.copy(os.path.join(RACINE, "site", "index.html"), site)
    open(os.path.join(site, ".nojekyll"), "w").close()
    # arrêts des trains
    ntrains = 0
    for d, trains in par_date.items():
        groupes = defaultdict(dict)
        for num, L in trains.items(): groupes[cle_fichier(num)][num] = L; ntrains += 1
        for k, g in groupes.items(): ecrire(os.path.join(site, "t", d, k + ".json"), g)
    # passages prévus par gare (départ, ou arrivée au terminus)
    passages = defaultdict(lambda: defaultdict(list))
    for d, trains in par_date.items():
        for num, L in trains.items():
            for arr in L:
                orig, term = arr[0][0], arr[-1][0]
                for i, (u, a, dep) in enumerate(arr):
                    fin = i == len(arr) - 1          # au terminus : heure d'arrivée et gare d'origine
                    passages[u][d].append([a if fin else dep, num, orig if fin else term, "a" if fin else "d"])
    # voies relevées depuis le début du service
    service = debut_service(date.fromisoformat(auj)).isoformat()
    voies = defaultdict(lambda: defaultdict(dict))
    for u, num, v, n in b.execute("SELECT uic, num, voie, n FROM stats WHERE service = ?", (service,)):
        voies[u][num][v] = n
    njours = b.execute("SELECT COUNT(*) FROM jours_resumes WHERE jour >= ?", (service,)).fetchone()[0]
    gares_utiles = set(passages) | set(voies)
    for u in gares_utiles:
        p = {d: sorted(L) for d, L in sorted(passages.get(u, {}).items())}
        ecrire(os.path.join(site, "g", u + ".json"), {"maj": auj, "depuis": service, "jours": njours,
                                                      "passages": p, "voies": voies.get(u, {})})
    ecrire(os.path.join(site, "gares.json"), {u: noms.get(u, u) for u in sorted(gares_utiles)})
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
