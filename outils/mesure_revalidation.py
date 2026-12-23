#!/usr/bin/env python3
"""Mesure ponctuelle : GitHub Pages permet-il de revalider un fichier déjà téléchargé (réponse 304 sans contenu) ?
Écrit mesures/revalidation.md."""
import os, time, urllib.request, urllib.error
URL = "https://noktambule65.github.io/voie-libre-donnees/g/87611004.json"
def get(h):
    req = urllib.request.Request(URL, headers={"Accept-Encoding": "gzip", "User-Agent": "voie-libre-donnees mesure", **h})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, len(r.read()), dict(r.headers)
    except urllib.error.HTTPError as e:
        return e.code, len(e.read() or b""), dict(e.headers)
s1, n1, h1 = get({})
et, lm = h1.get("ETag"), h1.get("Last-Modified")
s2, n2, h2 = get({"If-None-Match": et} if et else {})
s3, n3, h3 = get({"If-Modified-Since": lm} if lm else {})
taille = lambda h: sum(len(k) + len(v) + 4 for k, v in h.items()) + 17
L = ["# Revalidation des fichiers par GitHub Pages", "", f"Mesuré le {time.strftime('%Y-%m-%d %H:%M')} UTC sur g/87611004.json (Toulouse).", "",
     f"- ETag présent : {'oui' if et else 'non'} · Last-Modified : {lm or 'absent'} · Cache-Control : {h1.get('Cache-Control')}",
     f"- 1er téléchargement : statut {s1}, corps {n1} octets, en-têtes {taille(h1)} octets",
     f"- Revalidation par ETag : statut {s2}, corps {n2} octets, en-têtes {taille(h2)} octets",
     f"- Revalidation par date : statut {s3}, corps {n3} octets, en-têtes {taille(h3)} octets"]
os.makedirs("mesures", exist_ok=True)
open("mesures/revalidation.md", "w", encoding="utf-8").write("\n".join(L) + "\n"); print("\n".join(L))
