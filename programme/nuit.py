#!/usr/bin/env python3
"""Préparation de la nuit, puis publication sur GitHub (branche « pages »).

1. Résume les relevés de voies des jours passés en statistiques par gare et par train
   (depuis le dernier changement de service, 2e dimanche de décembre).
2. Lit les horaires prévus SNCF (GTFS, environ 5 Mo : trains et cars TER), y ajoute les trains d'autres opérateurs
   absents du fichier SNCF (Eurostar, Renfe, ZOU ! de Transdev : etrangers.py, jamais bloquant) et prépare, pour la
   veille (trains après minuit, trains de nuit), aujourd'hui et les 7 jours suivants (format 2, lu par Voie libre) :
     t/<date>/<numéro sans ses 2 derniers chiffres>.json :
        {"v":2, "n":{numéro:[[ [code UIC, arrivée, départ], … ], …]}, "c":[numéros des cars TER],
         "p":{numéro: type (« TER », « Car TER », « TGV INOUI », « Intercités »…)},
         "g":{code UIC: nom}, "r":[codes UIC des simples arrêts de car]}
     g/<code UIC>.json : passages prévus dans la gare
        {"v":2, "maj":date, "p":{date:[[arrivée, départ, numéro, origine, terminus, type], …]},
         "g":{code UIC: nom}} (arrivée vide à l'origine, départ vide au terminus ; heures au-delà de 24:00 après minuit)
     gares.json : nom de chaque gare
     trafic.json : nombre moyen de trains et cars TER par jour à chaque gare
3. Publie le tout (et la page de contrôle) en remplaçant la branche « pages » du dépôt.

Quand publier (passages du soir et de la nuit, puis rattrapages) : la SNCF refait son fichier une fois par jour, le
soir (vers 22 h), et le fichier du jour commence à la veille. Le jour J n'est publié qu'avec un fichier renouvelé
depuis la publication précédente (ou avec le fichier du jour déjà publié la veille au soir, à la main ou après un
secours) ; sinon, rien n'est publié et le passage suivant réessaie. À partir de 15 h, publication de secours avec le
fichier de la veille (republiée dès que le nouveau fichier arrive).
Garde-fou : un fichier dont un jour de la période (aujourd'hui et les 7 jours suivants) n'a aucun train ni car n'est
jamais publié (fichier qui s'arrête trop tôt ou presque vide) ; la publication précédente reste en ligne. Une baisse,
même très forte (grève longue, intempéries, travaux), est publiée : elle est seulement signalée dans le journal et sur
la page de contrôle (« baisses » dans etat.json). VLD_FORCER=true (lancement à la main) : publie sans attendre ni
contrôler. État de la publication en ligne : <dossier d'état>/precedent.json (copié par la tâche de nuit).

Options : --sans-publier (prépare et contrôle seulement, dans le dossier d'état) ; --essai (résume aussi le jour même)
"""
import csv, hashlib, io, json, os, shutil, subprocess, sys, zipfile
from collections import defaultdict
from datetime import date, timedelta
from commun import (DEPOT, ETAT, RACINE, URL_GTFS, JOURS_HORAIRES, JOURS_BRUTS, maintenant, journal,
                    telecharger, uic, numero, cle_fichier, debut_service, jeton, masquer)
from releve import ouvrir
from etrangers import ajouter as ajouter_etrangers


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

HEURE_SECOURS = 15   # à partir de 15 h (heure de Paris) : publication de secours, même avec le fichier de la veille
BAISSE_SIGNALEE = 0.10   # jour qui perd plus de 10 % de ses trains : publié quand même, mais signalé


def fichier_sncf():
    """Octets du fichier d'horaires SNCF (ou du fichier d'essai VLD_GTFS_FICHIER, sans réseau)."""
    f = os.environ.get("VLD_GTFS_FICHIER")
    return open(f, "rb").read() if f else telecharger(URL_GTFS)


def debut_fichier(z):
    """Première date de circulation du fichier SNCF (AAAA-MM-JJ), '' si introuvable. Le fichier refait la nuit du
    jour J commence à la veille J-1 ; celui de la veille commence à J-2."""
    lire = lambda n: csv.DictReader(io.TextIOWrapper(z.open(n), encoding="utf-8-sig"))
    debut = ""
    if "calendar.txt" in z.namelist():
        debut = min(((r.get("start_date") or "").strip() for r in lire("calendar.txt")), default="")
    for r in lire("calendar_dates.txt"):
        k = (r.get("date") or "").strip()
        if (r.get("exception_type") or "").strip() == "1" and k and (not debut or k < debut): debut = k
    return f"{debut[:4]}-{debut[4:6]}-{debut[6:8]}" if len(debut) == 8 and debut.isdigit() else ""


def precedente():
    """État de la publication en ligne (etat.json copié par la tâche de nuit) ; {} s'il n'y en a pas."""
    try:
        with open(os.path.join(ETAT, "precedent.json"), encoding="utf-8") as f:
            p = json.load(f)
        return p if isinstance(p, dict) else {}
    except (OSError, ValueError):
        return {}


def decider(prec, auj, empreinte, debut, heure, forcer=False):
    """Publier, attendre ou ne rien faire : (« publier », frais, raison), (« attendre », None, raison) ou
    (« rien », None, raison). frais : la publication se fait avec le fichier SNCF du jour."""
    veille = (date.fromisoformat(auj) - timedelta(days=1)).isoformat()
    deja = str(prec.get("publie", "")).startswith(auj)
    meme = bool(prec.get("empreinte")) and prec.get("empreinte") == empreinte
    # fichier plus récent que celui de la publication précédente : il commence à la veille, ou plus tard que l'ancien
    plus_recent = bool(debut) and (debut >= veille or debut > prec.get("debut_fichier", "9999"))
    # même fichier que la publication précédente, faite un autre jour, mais qui commence à la veille : c'est le fichier
    # du jour, déjà publié la veille au soir (publication à la main, ou republication après un secours)
    deja_du_jour = meme and not deja and bool(debut) and debut >= veille
    du_jour = (meme and deja and prec.get("frais") is True) or (not meme and plus_recent) or deja_du_jour
    if forcer:
        return "publier", du_jour, "publication demandée à la main (sans attente ni contrôle)"
    if deja:
        if prec.get("frais") is False and du_jour:
            return "publier", True, f"nouveau fichier SNCF après la publication de secours : republication du {auj}"
        return "rien", None, f"publication du {auj} déjà faite"
    if du_jour:
        if deja_du_jour:
            return "publier", True, f"fichier SNCF du jour (dates à partir du {debut}), déjà publié la veille au soir : publication du {auj}"
        return "publier", True, f"nouveau fichier SNCF (dates à partir du {debut}) : publication du {auj}"
    if heure >= HEURE_SECOURS:
        return "publier", False, (f"fichier SNCF toujours pas renouvelé à {heure} h (dates à partir du {debut or '?'}) : "
                                  "publication de secours avec le fichier de la veille")
    return "attendre", None, (f"fichier SNCF pas encore renouvelé (dates à partir du {debut or '?'}"
                              f"{', même fichier que la publication précédente' if meme else ''}) : publication laissée "
                              "au passage suivant")


def controler(comptes, auj):
    """Garde-fou : raison de refuser le fichier SNCF, ou None. Seul cas refusé : un jour de la période (aujourd'hui et
    les 7 jours suivants) sans aucun train ni car en France, signe d'un fichier qui s'arrête trop tôt ou presque vide ;
    même une grève très dure ou une catastrophe régionale laisse des milliers de trains. Une baisse, même très forte,
    n'est jamais refusée (voir baisses)."""
    j0 = date.fromisoformat(auj)
    for i in range(JOURS_HORAIRES):
        d = (j0 + timedelta(days=i)).isoformat()
        if not comptes.get(d):
            return f"aucun train ni car le {d} : fichier SNCF incomplet"
    return None


def baisses(prec, comptes, auj):
    """Jours, à partir d'aujourd'hui, qui ont perdu plus de 10 % de leurs trains depuis la publication précédente :
    {date: [avant, après]}. Publiés quand même (grève, intempéries, travaux…), seulement signalés."""
    avant = prec.get("par_date") if isinstance(prec.get("par_date"), dict) else {}
    return {d: [avant[d], n] for d, n in sorted(comptes.items())
            if d >= auj and isinstance(avant.get(d), int) and avant[d] > 0 and n < (1 - BAISSE_SIGNALEE) * avant[d]}


def texte_baisses(b):
    """« 28/12 : 9902 → 6100 trains (-38 %) » pour chaque jour en baisse."""
    return ", ".join(f"{d[8:]}/{d[5:7]} : {a} → {n} trains ({round(100 * (n - a) / a)} %)" for d, (a, n) in b.items())


def sortie(cle, valeur):
    """Résultat pour les étapes suivantes de la tâche GitHub (rien en dehors de GitHub)."""
    f = os.environ.get("GITHUB_OUTPUT")
    if f:
        with open(f, "a", encoding="utf-8") as fh: fh.write(f"{cle}={valeur}\n")


def noter(texte):
    """Décision de ce passage, en une ligne : la tâche GitHub l'affiche dans le nom de sa dernière étape, que la page de
    contrôle lit sur l'API publique de GitHub (le dernier essai du passage l'emporte)."""
    sortie("note", " ".join(str(texte).split())[:200])


def resume_etrangers(site, auj):
    """« Eurostar 95, Renfe 4 » (trains du jour) ou « Eurostar absent », d'après etat.json du site préparé."""
    try:
        with open(os.path.join(site, "etat.json"), encoding="utf-8") as f: E = json.load(f).get("etrangers") or {}
    except (OSError, ValueError): return ""
    return ", ".join(f"{x.get('nom')} absent" if x.get("erreur") else f"{x.get('nom')} {(x.get('par_date') or {}).get(auj, 0)}"
                     for x in E.values())


def horaires(dates, z):
    """Arrêts prévus des trains et cars TER pour chaque date : {date: {num: [[ [uic, arr, dep], … ], …]}},
    noms des gares, numéros des cars TER par date, et codes des simples arrêts de car (sans train)."""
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


def ecrire(chemin, obj):
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    with open(chemin, "w", encoding="utf-8") as f: json.dump(obj, f, ensure_ascii=False, separators=(",", ":"))


def preparer(b, auj, site, z, fichier, toutes=False):
    """Prépare la publication dans le dossier site ; fichier : empreinte, fraîcheur et début du fichier SNCF (notés
    dans etat.json pour le passage suivant). toutes : avec les sources d'autres opérateurs pas encore activées (essai
    sans publier). Renvoie trains, gares, jours de relevés et trains par date."""
    # la veille aussi : ses trains après minuit (heures au-delà de 24:00) et ses trains de nuit roulent aujourd'hui
    dates = [date.fromisoformat(auj) + timedelta(days=i) for i in range(-1, JOURS_HORAIRES)]
    par_date, noms, cars, car_seul, produits = horaires(dates, z)
    # garde-fous de la nuit (jour vide, fortes baisses) : trains SNCF seuls, comptés avant ceux des autres opérateurs
    comptes = {d: len(par_date[d]) for d in sorted(par_date)}
    # trains d'autres opérateurs absents du fichier SNCF (Eurostar, Renfe, ZOU !) : une source en échec est laissée de côté
    etrangers = ajouter_etrangers(dates, z, par_date, noms, produits, toutes)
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
    # gares à code UIC seulement : les gares étrangères hors du fichier SNCF (« eurostar:… ») n'ont pas de tableau
    gares_utiles = {u for u in set(passages) | set(voies) if u.isdigit()}
    for u in gares_utiles:
        p = {d: sorted(L, key=lambda x: (x[1] or x[0], x[2])) for d, L in sorted(passages.get(u, {}).items())}
        bouts = sorted({x[k] for L in p.values() for x in L for k in (3, 4)})
        o = {"v": 2, "maj": auj, "p": p, "g": {x: nom(x) for x in bouts}}
        if voies.get(u): o.update({"depuis": service, "jours": njours, "voies": voies[u]})
        ecrire(os.path.join(site, "g", u + ".json"), o)
    ecrire(os.path.join(site, "gares.json"), {u: noms.get(u, u) for u in sorted(gares_utiles)})
    # trafic de chaque gare : nombre moyen de trains et cars TER qui s'y arrêtent par jour (aujourd'hui et les jours
    # suivants publiés, sans la veille) ; sert à l'appli pour mettre en tête les gares les plus desservies autour de toi
    jours_t = sorted(par_date)[1:] or sorted(par_date)
    ecrire(os.path.join(site, "trafic.json"), {"v": 1, "maj": auj, "t": {
        u: round(sum(len(passages[u].get(d, [])) for d in jours_t) / len(jours_t)) for u in sorted(passages) if u.isdigit()}})
    dernier = {}
    try:
        with open(os.path.join(ETAT, "dernier_releve.json")) as f: dernier = json.load(f)
    except OSError: pass
    ecrire(os.path.join(site, "etat.json"), {"publie": maintenant().strftime("%Y-%m-%d %H:%M"), "depuis": service,
                                             "jours_releves": njours, "dernier_releve": dernier,
                                             "trains": ntrains, "gares": len(gares_utiles),
                                             "dates": sorted(par_date), "par_date": comptes, **fichier,
                                             "etrangers": etrangers})
    return ntrains, len(gares_utiles), njours, comptes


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
    essai_seul = "--sans-publier" in sys.argv
    forcer = os.environ.get("VLD_FORCER", "").strip().lower() == "true"
    prec = precedente()
    try:
        brut = fichier_sncf()
        z = zipfile.ZipFile(io.BytesIO(brut))
        debut = debut_fichier(z)
    except Exception as e:
        journal(f"nuit : fichier SNCF illisible : {e}"); noter(f"échec : fichier SNCF illisible ({e})"); return 1
    empreinte = hashlib.sha256(brut).hexdigest()[:16]
    journal(f"nuit : fichier SNCF de {len(brut) // 1024} Ko, dates à partir du {debut or '?'}, empreinte {empreinte}"
            + (f" (publication en ligne : {prec.get('publie')}, empreinte {prec.get('empreinte') or 'non notée'})" if prec else ""))
    choix, frais, raison = decider(prec, auj, empreinte, debut, maintenant().hour, forcer)
    journal(f"nuit : {raison}")
    if choix != "publier" and not essai_seul:
        noter(("rien à faire : " if choix == "rien" else "en attente : ") + raison)
        sortie("etat", choix); return 0
    b = ouvrir()
    jours = resumer(b, auj, "--essai" in sys.argv)
    site = os.path.join(ETAT, "site")
    try:
        nt, ng, nj, comptes = preparer(b, auj, site, z,
                                       {"empreinte": empreinte, "frais": bool(frais), "debut_fichier": debut}, essai_seul)
    except Exception as e:
        journal(f"nuit : préparation impossible : {e}"); noter(f"échec : préparation impossible ({e})"); return 1
    finally:
        b.close()
    journal(f"nuit : {len(jours)} jour(s) résumé(s), {nt} trains, {ng} gares, {nj} jours de relevés depuis le service")
    defaut = None if forcer else controler(comptes, auj)
    if defaut:
        journal(f"nuit : fichier SNCF refusé, rien n'est publié (la publication précédente reste en ligne) : {defaut}")
        noter(f"refusé par les garde-fous : {defaut} (la publication précédente reste en ligne)")
        return 2
    signal = baisses(prec, comptes, auj)
    if signal:
        journal("nuit : forte baisse du nombre de trains, publiée telle quelle (grève, intempéries, travaux ?) : "
                + texte_baisses(signal))
        p = os.path.join(site, "etat.json")
        with open(p, encoding="utf-8") as f: e = json.load(f)
        e["baisses"] = signal
        ecrire(p, e)
    if essai_seul:
        journal("nuit : trains par jour : " + ", ".join(f"{d[5:]} {n}" for d, n in comptes.items()))
        journal(f"nuit : essai sans publier, contrôles passés (décision normale : {choix})")
        etr = resume_etrangers(site, auj)
        noter(f"essai sans publier, contrôles passés (décision normale : {choix}) · {comptes.get(auj, 0)} trains SNCF aujourd’hui"
              + (f" · {etr}" if etr else ""))
        sortie("etat", "essai"); return 0
    try:
        publier(site); journal("nuit : publié")
    except Exception as e:
        journal(f"nuit : {e}"); noter(f"échec de la publication ({e})"); return 1
    etr = resume_etrangers(site, auj)
    noter("publié" + (" à la main" if forcer else "") + ("" if frais else " (secours : fichier SNCF de la veille)")
          + f" · {comptes.get(auj, 0)} trains SNCF aujourd’hui" + (f" · {etr}" if etr else "")
          + (" · forte baisse signalée" if signal else ""))
    sortie("etat", "publie")
    return 0


if __name__ == "__main__":
    sys.exit(main())
