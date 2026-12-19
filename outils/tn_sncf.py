#!/usr/bin/env python3
"""Essai unique (lancé à la main) : une lecture de https://api.trainnomade.fr/sncf.json (API publique, sans clé,
ODbL), pour mesurer sa taille et voir comment il décrit les arrêts supprimés. Résultat dans mesures/tn-sncf.md."""
import json, gzip, urllib.request, os, time
U = 'https://api.trainnomade.fr/sncf.json'
r = urllib.request.Request(U, headers={'User-Agent': 'VoieLibre/1.350 (essai unique; contact voielibreadc@gmail.com)',
                                       'Accept-Encoding': 'gzip'})
t0 = time.time()
with urllib.request.urlopen(r, timeout=60) as f:
    brut = f.read(); enc = f.headers.get('Content-Encoding', ''); ent = dict(f.headers)
taille_reseau = len(brut)
txt = gzip.decompress(brut) if enc == 'gzip' else brut
o = json.loads(txt)
L = ['# Essai Train Nomade sncf.json', '', f'- lu le {time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime())} UTC en {time.time()-t0:.1f} s',
     f'- taille transmise : {taille_reseau/1e6:.2f} Mo (encodage : {enc or "aucun"}), décompressée : {len(txt)/1e6:.2f} Mo',
     f'- en-têtes : ' + ', '.join(f'{k}={v}' for k, v in ent.items() if k.lower() in ('cache-control', 'etag', 'last-modified', 'content-type')),
     f'- type racine : {type(o).__name__}, clés de haut niveau : {list(o)[:15] if isinstance(o, dict) else len(o)}', '']
trains = o.get('trains', o) if isinstance(o, dict) else o
def trouve(n):
    if isinstance(trains, dict):
        return trains.get(n) or trains.get(str(n))
    for x in trains:
        if isinstance(x, dict) and str(x.get('n') or x.get('num') or x.get('numero')) == str(n): return x
ex = None
if isinstance(trains, dict):
    L.append(f'- nombre d’entrées : {len(trains)}')
    ex = next(iter(trains.items()))
for n in ('3750', '3970', '14142', '872884'):
    x = trouve(n)
    L += ['', f'## Train {n}', '```json', json.dumps(x, ensure_ascii=False)[:4000] if x is not None else 'absent', '```']
if ex:
    L += ['', '## Exemple d’entrée (la première)', '```json', json.dumps(ex, ensure_ascii=False)[:2500], '```']
if isinstance(o, dict):
    autres = {k: v for k, v in o.items() if k != 'trains'}
    L += ['', '## Autres champs de la racine', '```json', json.dumps(autres, ensure_ascii=False)[:2500], '```']
os.makedirs('mesures', exist_ok=True)
open('mesures/tn-sncf.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('\n'.join(L)[:3000])
