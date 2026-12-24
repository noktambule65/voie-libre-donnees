#!/usr/bin/env python3
"""Mesure ponctuelle : couleurs officielles des lignes RER et Transilien (routes.txt du fichier « Horaires des lignes
Transilien » de la SNCF, champs route_color et route_text_color). Écrit mesures/couleurs_lignes.md."""
import csv, io, os, sys, zipfile
from collections import Counter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "programme"))
from commun import maintenant, telecharger
z = zipfile.ZipFile(io.BytesIO(telecharger("https://eu.ftp.opendatasoft.com/sncf/gtfs/transilien-gtfs.zip")))
lire = lambda n: csv.DictReader(io.TextIOWrapper(z.open(n), encoding="utf-8-sig"))
ag = {r["agency_id"]: r["agency_name"] for r in lire("agency.txt")}
vus = Counter()
L = ["# Couleurs des lignes RER et Transilien", "", f"Relevé le {maintenant():%Y-%m-%d %H:%M} dans routes.txt du fichier GTFS « Horaires des lignes Transilien » (SNCF).", "",
     "| Ligne | Réseau | Type | route_color | route_text_color | Nom long |", "|---|---|---|---|---|---|"]
for r in sorted(lire("routes.txt"), key=lambda r: (r.get("route_type", ""), r.get("route_short_name", ""))):
    k = (r.get("route_short_name"), ag.get(r.get("agency_id"), ""), r.get("route_type"), r.get("route_color"), r.get("route_text_color"))
    vus[k] += 1
    if vus[k] == 1: L.append(f"| {k[0]} | {k[1]} | {k[2]} | #{k[3]} | #{k[4]} | {r.get('route_long_name', '')} |")
os.makedirs("mesures", exist_ok=True); open("mesures/couleurs_lignes.md", "w", encoding="utf-8").write("\n".join(L) + "\n"); print("\n".join(L))
