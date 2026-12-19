"""Réglages et outils communs du programme de Voie libre (données SNCF publiques, licence ODbL).

Le programme tourne sur GitHub (Actions, chaque nuit) :
  - nuit.py    : chaque nuit, prépare les horaires prévus (trains et cars TER), puis publie sur GitHub Pages ;
  - releve.py  : facultatif (pas lancé pour l'instant), note les voies annoncées (flux SIRI ET Lite de la SNCF).
Aucune donnée personnelle : seulement des horaires et des voies de trains, publics.
"""
import os, re, time, gzip, urllib.request
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

PARIS = ZoneInfo("Europe/Paris")
DEPOT = "noktambule65/voie-libre-donnees"
URL_SIRI = "https://proxy.transport.data.gouv.fr/resource/sncf-siri-lite-estimated-timetable"
URL_GTFS = "https://eu.ftp.opendatasoft.com/sncf/plandata/Export_OpenData_SNCF_GTFS_NewTripId.zip"
JOURS_HORAIRES = 8        # aujourd'hui + 7 jours (plus la veille)
JOURS_BRUTS = 14          # relevés bruts gardés (le reste est résumé en statistiques)

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(ICI)
ETAT = os.environ.get("VLD_ETAT") or os.path.join(os.path.expanduser("~"), "voie-libre-donnees-etat")
os.makedirs(ETAT, exist_ok=True)
BASE = os.path.join(ETAT, "voies.db")


def maintenant():
    return datetime.now(PARIS)


def journal(msg):
    """Petit journal de bord (gardé à moins de 200 Ko)."""
    p = os.path.join(ETAT, "journal.txt")
    ligne = f"{maintenant():%Y-%m-%d %H:%M:%S} {msg}"
    print(ligne, flush=True)
    try:
        if os.path.exists(p) and os.path.getsize(p) > 200_000:
            with open(p, encoding="utf-8") as f: reste = f.readlines()[-1000:]
            with open(p, "w", encoding="utf-8") as f: f.writelines(reste)
        with open(p, "a", encoding="utf-8") as f: f.write(ligne + "\n")
    except OSError:
        pass


def telecharger(url, essais=3):
    """Télécharge une adresse (avec 3 essais) ; renvoie les octets décompressés."""
    derniere = None
    for i in range(essais):
        try:
            req = urllib.request.Request(url, headers={"Accept-Encoding": "gzip",
                                                       "User-Agent": "voie-libre-donnees (+https://github.com/" + DEPOT + ")"})
            with urllib.request.urlopen(req, timeout=90) as r:
                brut = r.read()
                if r.headers.get("Content-Encoding", "") == "gzip": brut = gzip.decompress(brut)
                return brut
        except Exception as e:
            derniere = e; time.sleep(5 * (i + 1))
    raise RuntimeError(f"téléchargement impossible ({url.rsplit('/', 1)[-1]}) : {derniere}")


def uic(code):
    """Code UIC à 8 chiffres d'un identifiant d'arrêt SNCF (« …87671008 ») ; '' sinon."""
    m = re.search(r"(\d{8})\D*$", code or "")
    return m.group(1) if m else ""


def numero(n):
    """Numéro de train sans zéros de tête (« 008580 » → « 8580 »)."""
    n = (n or "").strip()
    return str(int(n)) if n.isdigit() else n


def cle_fichier(num):
    """Fichier d'un train : numéro sans ses deux derniers chiffres (872737 → 8727, 8580 → 85)."""
    return num[:-2] if len(num) > 2 else "0"


def debut_service(j):
    """Début du service annuel (2e dimanche de décembre) en vigueur au jour j."""
    def second_dimanche(a):
        d = date(a, 12, 1)
        return d + timedelta(days=(6 - d.weekday()) % 7 + 7)
    s = second_dimanche(j.year)
    return s if j >= s else second_dimanche(j.year - 1)


def jeton():
    """Clé d'accès GitHub pour publier : variable VLD_JETON (ou GITHUB_TOKEN pendant les essais sur GitHub),
    sinon fichier ~/.config/voie-libre-donnees/jeton. Jamais écrite dans le dépôt ni affichée."""
    j = os.environ.get("VLD_JETON") or os.environ.get("GITHUB_TOKEN")
    if j: return j.strip()
    p = os.path.join(os.path.expanduser("~"), ".config", "voie-libre-donnees", "jeton")
    if os.path.exists(p):
        with open(p, encoding="utf-8") as f: return f.read().strip()
    return ""


def masquer(texte):
    """Retire la clé d'accès d'un message d'erreur."""
    j = jeton()
    return texte.replace(j, "***") if j else texte
