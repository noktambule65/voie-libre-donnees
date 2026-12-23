#!/usr/bin/env python3
"""Mesure ponctuelle : octets réellement envoyés par GitHub Pages pour les fichiers de gares (ancien format, toutes
les dates ; nouveau format, un jour), avec et sans compression demandée. Écrit mesures/pages.md."""
import os, time, urllib.request
BASE = "https://noktambule65.github.io/voie-libre-donnees/"
GARES = {"87671008": "Tarbes", "87611004": "Toulouse-Matabiau", "87391003": "Paris-Montparnasse"}
JOUR = time.strftime("%Y-%m-%d")
def lire(chemin, gzip):
    req = urllib.request.Request(BASE + chemin, headers={"Accept-Encoding": "gzip" if gzip else "identity",
                                                          "User-Agent": "voie-libre-donnees mesure"})
    with urllib.request.urlopen(req, timeout=30) as r:
        corps = r.read(); h = r.headers
        ent = sum(len(k) + len(v) + 4 for k, v in h.items()) + 17
        return len(corps), ent, h.get("Content-Encoding") or "aucune", h.get("Cache-Control") or "", h.get("Age") or ""
L = ["# Octets envoyés par GitHub Pages", "", f"Mesuré le {time.strftime('%Y-%m-%d %H:%M')} UTC (jour : {JOUR}).", "",
     "| Gare | Fichier | Compression | Corps (octets) | En-têtes (octets) | Cache-Control |", "|---|---|---|---|---|---|"]
for u, n in GARES.items():
    for nom, ch in (("ancien, 9 jours", f"g/{u}.json"), ("nouveau, 1 jour", f"g/{JOUR}/{u}.json")):
        for gz in (True, False):
            try:
                c, e, enc, cc, age = lire(ch, gz)
                L.append(f"| {n} | {nom} | {enc} | {c} | {e} | {cc} |")
            except Exception as ex:
                L.append(f"| {n} | {nom} | {'demandée' if gz else 'non'} | erreur {ex} | | |")
os.makedirs("mesures", exist_ok=True)
open("mesures/pages.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
print("\n".join(L))
