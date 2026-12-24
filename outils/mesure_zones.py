#!/usr/bin/env python3
"""Mesure ponctuelle (lancée à la main) : dans le direct Train Nomade (API publique, sans clé, données SNCF, ODbL),
les « voies » qui n'en sont pas, comme « Hall 1 » à Paris-Nord ou « Zone Bleue » à Saint-Lazare : un endroit de la
gare affiché avant que la voie soit annoncée. Lit le tableau (gare/{UIC}.json : de 30 min avant à 3 h après) des gares
les plus fréquentées, puis le réseau entier (sncf.json : les trains suivis, avec la voie de chaque arrêt).
Ne publie rien. Résultat dans mesures/voies-zones.md."""
import json, gzip, urllib.request, os, re, time
from collections import Counter, defaultdict
UA = {'User-Agent': 'VoieLibre/1.362 (mesure ponctuelle; contact voielibreadc@gmail.com)', 'Accept-Encoding': 'gzip'}
PAGES = 'https://noktambule65.github.io/'
def lire(u):
    with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60) as f:
        b = f.read(); return json.loads(gzip.decompress(b) if f.headers.get('Content-Encoding') == 'gzip' else b)
NOMS = lire(PAGES + 'voie-libre-donnees/gares.json')
try: NOMS.update({k: v for k, v in lire(PAGES + 'voie-libre-idf/gares.json').items() if k not in NOMS})
except Exception: pass
T = lire(PAGES + 'voie-libre-donnees/trafic.json')['t']
def sorte(v):
    v = v.strip()
    if re.fullmatch(r'\d+', v): return 'numéro'
    if re.fullmatch(r'\d+\s?[A-Za-z]{1,2}', v): return 'numéro et lettre'
    if re.fullmatch(r'[A-Za-z]{1,2}\d?', v): return 'lettre'
    if re.search(r'[A-Za-zÀ-ÿ]{3,}', v): return 'mot'          # Hall 1, Zone Bleue…
    return 'autre'
# 1. tableaux des 80 gares qui ont le plus de trains grandes lignes et TER (Paris compris)
gares = [u for u, _ in sorted(T.items(), key=lambda x: -x[1])[:80]]
for u in ('87271007', '87271023', '87113001', '87686006', '87547000', '87686667', '87391003', '87384008'):
    if u not in gares: gares.append(u)
vus = defaultdict(Counter); ex = defaultdict(dict); lues = 0; passages = 0; erreurs = []
for u in gares:
    try: o = lire(f'https://api.trainnomade.fr/gare/{u}.json'); lues += 1
    except Exception as e: erreurs.append(f'{u} : {e}'); time.sleep(1); continue
    for p in o.get('passages') or []:
        passages += 1; v = str(p.get('v') or '').strip()
        if not v: continue
        k = sorte(v); vus[u][(k, v)] += 1
        if k in ('mot', 'autre', 'lettre') and v not in ex[u]:
            h = p.get('d') if p.get('d') is not None else p.get('a')
            ex[u][v] = f"{p.get('n', '?')} à {int(h) // 3600 % 24:02d}:{int(h) % 3600 // 60:02d}" if isinstance(h, (int, float)) else str(p.get('n', '?'))
    time.sleep(0.7)
# 2. réseau entier : la voie de chaque arrêt des trains suivis
res = defaultdict(Counter); nb_tr = 0
try:
    S = lire('https://api.trainnomade.fr/sncf.json'); tr = S.get('trains', {})
    for n, t in (tr.items() if isinstance(tr, dict) else enumerate(tr)):
        nb_tr += 1
        for a in t.get('ar') or []:
            v = str(a.get('v') or '').strip()
            if v and sorte(v) in ('mot', 'autre'): res[str(a.get('s'))][v] += 1
except Exception as e: erreurs.append(f'sncf.json : {e}')
nom = lambda u: NOMS.get(u, u)
L = ['# Voies qui n’en sont pas, dans le direct Train Nomade', '',
     f'Mesuré le {time.strftime("%Y-%m-%d %H:%M", time.localtime())} (heure du serveur, UTC), sans rien publier.', '',
     f'- tableaux lus : {lues} gares sur {len(gares)}, {passages} passages ; réseau entier : {nb_tr} trains suivis', '']
L += ['## Valeurs avec un mot (« Hall 1 », « Zone Bleue »…), par gare', '', '| Gare | Code | Valeurs (nombre de passages) | Exemple |', '|---|---|---|---|']
for u in gares:
    m = [(v, c) for (k, v), c in vus[u].items() if k == 'mot']
    if m:
        m.sort(key=lambda x: -x[1]); L.append(f'| {nom(u)} | {u} | ' + ', '.join(f'« {v} » ({c})' for v, c in m) + f' | {ex[u].get(m[0][0], "")} |')
L += ['', '## Réseau entier : arrêts avec un mot ou une autre forme', '', '| Gare | Code | Valeurs (nombre d’arrêts) |', '|---|---|---|']
for u, c in sorted(res.items(), key=lambda x: -sum(x[1].values())):
    L.append(f'| {nom(u)} | {u} | ' + ', '.join(f'« {v} » ({k})' for v, k in c.most_common()) + ' |')
L += ['', '## Autres formes vues dans les tableaux (pour information)', '', '| Gare | Lettres seules | Formes rares |', '|---|---|---|']
for u in gares:
    le = sorted({v for (k, v) in vus[u] if k == 'lettre'}); au = sorted({v for (k, v) in vus[u] if k == 'autre'})
    if le or au: L.append(f'| {nom(u)} | {", ".join(le) or "—"} | {", ".join(au) or "—"} |')
L += ['', '## Toutes les formes, comptées', '']
tot = Counter()
for u in gares:
    for (k, v), c in vus[u].items(): tot[k] += c
L += [f'- {k} : {c} passages' for k, c in tot.most_common()]
if erreurs: L += ['', '## Erreurs', ''] + [f'- {e}' for e in erreurs[:20]]
os.makedirs('mesures', exist_ok=True)
open('mesures/voies-zones.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('\n'.join(L)[:6000])
