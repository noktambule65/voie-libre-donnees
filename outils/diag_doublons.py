#!/usr/bin/env python3
"""Mesure ponctuelle, sans rien publier : un même numéro de train a-t-il plusieurs parcours le même jour dans les
fichiers Eurostar et Renfe (trajets en double, tronçons) ? Écrit mesures/doublons.md."""
import io, os, sys, zipfile
from collections import Counter, defaultdict
from datetime import date, timedelta
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "programme"))
from commun import URL_GTFS, maintenant, numero, telecharger
import etrangers as E

auj = maintenant().date()
DATES = [auj + timedelta(days=i) for i in range(-1, 8)]
L = ["# Parcours multiples d'un même numéro (Eurostar, Renfe)", "", f"Mesuré le {maintenant():%Y-%m-%d %H:%M}, sans rien publier.", ""]
z_sncf = zipfile.ZipFile(io.BytesIO(telecharger(URL_GTFS)))
G = E.gares_sncf(z_sncf); S = {u: E.simple(g[0]) for u, g in G.items()}
for src in E.SOURCES:
    L += ["", f"## {src['nom']}", ""]
    try:
        b, maj = E.telecharger_date(src["url"]); z = zipfile.ZipFile(io.BytesIO(b))
    except Exception as e:
        L.append(f"Fichier illisible : {e}"); continue
    P, N, det = E.lire_source(src, z, DATES, G, S)
    plusieurs = Counter(); identiques = Counter(); inclus = Counter(); memes_passages = Counter(); exemples = []
    for d in sorted(P):
        for n, runs in P[d].items():
            if len(runs) < 2: continue
            plusieurs[d] += 1
            cles = [tuple(map(tuple, r)) for r in runs]
            if len(set(cles)) < len(cles): identiques[d] += 1
            ens = [set(c) for c in cles]
            if any(i != j and ens[i] <= ens[j] for i in range(len(ens)) for j in range(len(ens))): inclus[d] += 1
            fr = [{(a[0], a[1], a[2]) for a in r if a[0].startswith("87")} for r in runs]
            if any(i < j and fr[i] & fr[j] for i in range(len(fr)) for j in range(len(fr))): memes_passages[d] += 1
            if len(exemples) < 6: exemples.append((d, n, runs))
    L.append(f"- numéros avec plusieurs parcours le même jour : " + ", ".join(f"{d[5:]} {plusieurs.get(d, 0)}" for d in sorted(P)))
    L.append(f"- dont parcours identiques : " + ", ".join(f"{d[5:]} {identiques.get(d, 0)}" for d in sorted(P)))
    L.append(f"- dont un parcours compris dans un autre : " + ", ".join(f"{d[5:]} {inclus.get(d, 0)}" for d in sorted(P)))
    L.append(f"- dont un même passage (gare française, mêmes heures) dans deux parcours : " + ", ".join(f"{d[5:]} {memes_passages.get(d, 0)}" for d in sorted(P)))
    nom = lambda u: (G.get(u) or (N.get(u),))[0] or u
    for d, n, runs in exemples:
        L.append(f"- exemple {d} n° {n} :")
        for r in runs: L.append("  - " + " → ".join(f"{nom(a[0])} {a[1] or '·'}/{a[2] or '·'}" for a in r))
    # trajets bruts d'un numéro en double (identifiants, services)
    if exemples:
        d0, n0, _ = exemples[0]; SV = E.services(z, DATES)
        for t in E.lire(z, "trips.txt"):
            if numero(t.get("trip_short_name")) == n0 and d0 in SV.get(t.get("service_id"), ()):
                L.append(f"  - trajet `{t.get('trip_id')}` · service `{t.get('service_id')}` · ligne `{t.get('route_id')}`")
os.makedirs("mesures", exist_ok=True)
open("mesures/doublons.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
print("\n".join(L))
