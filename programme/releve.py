#!/usr/bin/env python3
"""Relevé des voies annoncées (toutes les 30 minutes).

Lit le flux public SNCF « SIRI ET Lite » (environ 12 Mo, tous les trains de France circulant dans les heures
autour de maintenant, avec leurs arrêts passés et à venir) et note, pour chaque train et chaque gare, la dernière
voie annoncée ce jour-là. Un train qui n'est vu qu'une fois suffit : le flux garde les arrêts passés plusieurs heures.

Lecture au fil de l'eau : environ 45 Mo de mémoire et une seconde de calcul.
Essai sans réseau : VLD_SIRI_FICHIER=chemin/vers/un/fichier.xml
"""
import io, os, sqlite3, sys, json
import xml.etree.ElementTree as ET
from commun import BASE, ETAT, URL_SIRI, maintenant, journal, telecharger, uic, numero

TABLES = """
CREATE TABLE IF NOT EXISTS jour_voie (jour TEXT, num TEXT, uic TEXT, voie TEXT, sens TEXT, maj TEXT,
  PRIMARY KEY (jour, num, uic));
CREATE TABLE IF NOT EXISTS annule (jour TEXT, num TEXT, maj TEXT, PRIMARY KEY (jour, num));
CREATE TABLE IF NOT EXISTS stats (service TEXT, uic TEXT, num TEXT, voie TEXT, n INTEGER,
  PRIMARY KEY (service, uic, num, voie));
CREATE TABLE IF NOT EXISTS jours_resumes (jour TEXT PRIMARY KEY);
"""


def ouvrir():
    b = sqlite3.connect(BASE, timeout=60)
    b.executescript(TABLES)
    return b


def loc(tag):
    return tag.rsplit("}", 1)[-1]


def lire_flux(brut):
    """Parcourt le flux ; renvoie (voies, annulations, nb_trajets).
    voies : liste de (jour, num, uic, voie, sens) ; sens « d » = voie de départ, « a » = d'arrivée (terminus)."""
    voies, annul, nj = [], [], 0
    for ev, e in ET.iterparse(io.BytesIO(brut), events=("end",)):
        if loc(e.tag) != "EstimatedVehicleJourney": continue
        nj += 1
        jour, nums, annule = "", [], False
        for c in e:
            t = loc(c.tag)
            if t == "FramedVehicleJourneyRef":
                for x in c:
                    if loc(x.tag) == "DataFrameRef": jour = (x.text or "").strip()
            elif t == "TrainNumbers":
                nums += [numero(x.text) for x in c if loc(x.tag) == "TrainNumberRef" and (x.text or "").strip()]
            elif t == "Cancellation":
                annule = (c.text or "").strip().lower() == "true"
        if not jour or not nums:
            e.clear(); continue
        if annule:
            annul += [(jour, n) for n in nums]
        for appel in e.iter():
            if loc(appel.tag) not in ("RecordedCall", "EstimatedCall"): continue
            u = vd = va = ""
            for x in appel:
                t = loc(x.tag)
                if t == "StopPointRef": u = uic(x.text)
                elif t == "DeparturePlatformName": vd = (x.text or "").strip()
                elif t == "ArrivalPlatformName": va = (x.text or "").strip()
            if not u or not (vd or va): continue
            for n in nums:
                voies.append((jour, n, u, vd or va, "d" if vd else "a"))
        e.clear()
    return voies, annul, nj


def enregistrer(b, voies, annul):
    m = maintenant().strftime("%Y-%m-%d %H:%M")
    b.executemany("""INSERT INTO jour_voie (jour, num, uic, voie, sens, maj) VALUES (?,?,?,?,?,?)
                     ON CONFLICT(jour, num, uic) DO UPDATE SET voie=excluded.voie, sens=excluded.sens, maj=excluded.maj""",
                  [v + (m,) for v in voies])
    b.executemany("INSERT OR IGNORE INTO annule (jour, num, maj) VALUES (?,?,?)", [a + (m,) for a in annul])
    b.commit()


def main():
    t = maintenant()
    f = os.environ.get("VLD_SIRI_FICHIER")
    echecs = os.path.join(ETAT, "echecs_releve")
    try:
        brut = open(f, "rb").read() if f else telecharger(URL_SIRI)
    except Exception as e:
        # une coupure passagère du flux est normale : on ne prévient (code d'erreur, donc mail) qu'au 4e échec de suite
        n = 1
        try: n = int(open(echecs).read() or 0) + 1
        except (OSError, ValueError): pass
        open(echecs, "w").write(str(n))
        journal(f"relevé : {e} (échec n° {n})")
        return 1 if n == 4 else 0
    if os.path.exists(echecs): os.remove(echecs)
    voies, annul, nj = lire_flux(brut)
    b = ouvrir(); enregistrer(b, voies, annul); b.close()
    etat = {"heure": t.strftime("%Y-%m-%d %H:%M"), "taille_ko": len(brut) // 1024, "trajets": nj,
            "voies": len(voies), "annules": len(annul)}
    with open(os.path.join(ETAT, "dernier_releve.json"), "w") as fh: json.dump(etat, fh)
    journal(f"relevé : {nj} trajets, {len(voies)} voies, {len(annul)} annulations, {len(brut)//1024} Ko")
    return 0


if __name__ == "__main__":
    sys.exit(main())
