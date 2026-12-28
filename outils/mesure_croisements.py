#!/usr/bin/env python3
"""Mesure ponctuelle : croisements prévus en voie unique, d'après les horaires publiés (branche « pages ») et deux
fichiers de SNCF Réseau (liste des gares : code UIC → ligne et PK ; régime d'exploitation des lignes : portions en
double voie DV, voie unique VU ou voie banalisée BANAL). Ne publie rien : écrit seulement mesures/croisements.md.

Croisement retenu dans la gare S entre un train A et un train B de sens opposé :
  - A et B sont en gare en même temps (minutes d'arrivée et de départ qui se chevauchent), aucun des deux n'est un car ;
  - et B repart vers la gare d'où vient A par un tronçon en voie unique, ou B arrive de la gare où va A par un tronçon
    en voie unique (une rencontre sur la double voie, ou avec un train d'une autre ligne, n'est pas un croisement).
Qui attend : le train arrivé le premier (même minute : on ne sait pas).
À vérifier, signalé à part : deux trains de sens opposé sur un même tronçon en voie unique en même temps (croisement
hors gare commerciale, train qui ne s'arrête pas, ou régime faux), arrêts de 3 min ou plus en voie unique sans
croisement trouvé (fret, train sans voyageurs, ou simple marge).

  python3 outils/mesure_croisements.py            (sur GitHub : télécharge les fichiers de SNCF Réseau)
  python3 outils/mesure_croisements.py --essai    (essai local : régime simulé, ligne de l'Ariège et de Luchon en VU)
"""
import csv, io, json, os, re, subprocess, sys, time, unicodedata, urllib.request
from collections import Counter, defaultdict

ESSAI = '--essai' in sys.argv
csv.field_size_limit(2**31 - 1)   # colonnes de géométrie (tracé des portions) très longues
UA = {'User-Agent': 'voie-libre-donnees mesure (contact voielibreadc@gmail.com)'}
JEUX = {'gares': 'liste-des-gares', 'regime': 'regime-dexploitation-des-lignes'}
SORTIE = 'mesures/croisements.md'
# lignes détaillées dans le compte rendu (gares repérées par leur nom dans les horaires publiés)
AXES = [('Toulouse – Foix – Latour-de-Carol', ('Foix', 'Pamiers', 'Ax-les-Thermes', 'Tarascon-sur-Ariège')),
        ('Montréjeau – Luchon', ('Luchon',)),
        ('Toulouse – Tarbes – Pau (contrôle : double voie jusqu’à Puyoô)', ('Tarbes', 'Lourdes', 'Pau'))]
JOURS_DETAIL = ['2026-12-29', '2027-01-02']

def norm(s):
    s = unicodedata.normalize('NFD', str(s or '')).encode('ascii', 'ignore').decode().lower().strip()
    return re.sub(r'[^a-z0-9]+', '_', s).strip('_')

# ---------- horaires publiés (branche pages, lue par git) ----------
def git(*a, entree=None):
    return subprocess.run(['git', *a], capture_output=True, input=entree)
class Pages:
    def __init__(self):
        if not ESSAI:
            r = git('fetch', '-q', '--depth=1', 'origin', '+pages:refs/remotes/origin/pages')
            if r.returncode: print(r.stderr.decode(), file=sys.stderr)
        self.ref = 'origin/pages'
        self.p = subprocess.Popen(['git', 'cat-file', '--batch'], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    def liste(self, dossier):
        r = git('ls-tree', '--name-only', f'{self.ref}:{dossier}')
        return r.stdout.decode().split() if r.returncode == 0 else []
    def lire(self, chemin):
        self.p.stdin.write(f'{self.ref}:{chemin}\n'.encode()); self.p.stdin.flush()
        h = self.p.stdout.readline().split()
        if len(h) < 3 or h[1] == b'missing': return None
        d = self.p.stdout.read(int(h[2])); self.p.stdout.read(1)
        try: return json.loads(d)
        except Exception: return None
    def commit(self):
        r = git('log', '-1', '--format=%h %ci', self.ref); return r.stdout.decode().strip()

def mn(h):
    if not h or ':' not in str(h): return None
    a, b = str(h).split(':')[:2]; return int(a) * 60 + int(b)
def hh(m): return f'{m // 60 % 24:02d}:{m % 60:02d}'

def trains_du_jour(P, jour):
    """{num: {'r': [(uic, arr, dep)], 'type': str, 'car': bool}} et noms des gares."""
    T, G = {}, {}
    for f in P.liste(f't/{jour}'):
        o = P.lire(f't/{jour}/{f}')
        if not o or o.get('v') != 2: continue
        G.update(o.get('g') or {}); cars = set(o.get('c') or [])
        for n, V in (o.get('n') or {}).items():
            if not V: continue
            r = []
            for u, a, d in V[0]:
                a, d = mn(a), mn(d); a = a if a is not None else d; d = d if d is not None else a
                if a is None: continue
                r.append((u, a, d))
            ty = (o.get('p') or {}).get(n, '')
            if len(r) >= 2: T[n] = {'r': r, 'type': ty, 'car': n in cars or str(ty).startswith('Car'), 'var': len(V)}
    return T, G

# ---------- fichiers de SNCF Réseau ----------
def telecharger(url, essais=3):
    for k in range(essais):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
                return r.read(), r.geturl()
        except Exception as e:
            err = e; time.sleep(5 * (k + 1))
    raise err
def jeu_csv(slug):
    """Télécharge le CSV d'un jeu de SNCF Réseau : adresse donnée par data.gouv.fr, sinon export du portail SNCF."""
    essais, notes = [], []
    try:
        b, _ = telecharger(f'https://www.data.gouv.fr/api/1/datasets/{slug}/')
        for res in json.loads(b).get('resources', []):
            if str(res.get('format', '')).lower() == 'csv' and res.get('url'): essais.append(res['url'])
    except Exception as e:
        notes.append(f'data.gouv.fr : {e}')
    essais += [f'https://ressources.data.sncf.com/api/explore/v2.1/catalog/datasets/{slug}/exports/csv?delimiter=%3B',
               f'https://data.sncf.com/api/explore/v2.1/catalog/datasets/{slug}/exports/csv?delimiter=%3B']
    for u in essais:
        try:
            b, fin = telecharger(u)
            t = b.decode('utf-8-sig', errors='replace')
            if t.count('\n') > 10: return t, fin, notes
            notes.append(f'{u} : contenu trop court')
        except Exception as e:
            notes.append(f'{u} : {e}')
    raise RuntimeError(f'{slug} introuvable : ' + ' ; '.join(notes))
def lignes_csv(t):
    d = ';' if t.split('\n', 1)[0].count(';') >= t.split('\n', 1)[0].count(',') else ','
    R = list(csv.reader(io.StringIO(t), delimiter=d))
    return [norm(x) for x in R[0]], R[1:], d
def colonne(entetes, *motifs, sauf=()):
    for m in motifs:
        for i, h in enumerate(entetes):
            if re.search(m, h) and not any(re.search(s, h) for s in sauf): return i
    return None
def pk(v):
    s = str(v or '').strip().replace(' ', '')
    if not s: return None
    m = re.match(r'^(-?)(\d+)\+(\d+)(?:[.,]\d+)?$', s)
    if m: return (-1 if m.group(1) else 1) * (int(m.group(2)) + int(m.group(3)) / 1000)
    try: return float(s.replace(',', '.'))
    except ValueError: return None
def classe(v):
    s = norm(v)
    if s in ('dv',) or 'double' in s: return 'DV'
    if not s or s == 'autre': return None     # « _Autre » : on ne sait pas
    return 'VU'   # d'après SNCF Réseau, toutes les autres valeurs concernent la voie unique

# ---------- régime simulé (essai local seulement) ----------
VU_ESSAI = ('Pins-Justaret', 'Venerque', 'Auterive', 'Cintegabelle', 'Saverdun', 'Vernet d', 'Pamiers', 'Varilhes',
            'Saint-Jean-de-Verges', 'Foix', 'Tarascon', 'Cabannes', 'Luzenac', 'Ax-les-Thermes', 'Mérens', 'Hospitalet',
            'Porté', 'Latour', 'Luchon', 'Marignac', 'Saléchan', 'Loures')

class Reseau:
    def __init__(self, G):
        self.info = {}; self.notes = []; self.lib = {}; self.contact = {}; self.L = defaultdict(list); self.reg = defaultdict(list); self.par_ligne = defaultdict(dict)
        if ESSAI: self.G = G; return
        tg, ug, dg = jeu_csv(JEUX['gares']); eg, rg, _ = lignes_csv(tg)
        cu, cl, ct, cp, cn = colonne(eg, r'code_uic', r'uic'), colonne(eg, r'code_ligne', r'^ligne'), colonne(eg, r'rg_troncon', r'troncon'), \
                             colonne(eg, r'^pk$', r'^pk'), colonne(eg, r'libelle', r'nom')
        self.info['gares'] = {'source': ug, 'lignes': len(rg), 'colonnes': eg, 'exemples': rg[:3], 'sep': dg}
        if None in (cu, cl, cp): raise RuntimeError(f'liste des gares : colonnes non reconnues {eg}')
        cx, cy = colonne(eg, r'^x_l93'), colonne(eg, r'^y_l93'); self.xy = {}
        for x in rg:
            if len(x) <= max(cu, cl, cp): continue
            u = re.sub(r'\D', '', x[cu]); p = pk(x[cp])
            if not u or p is None: continue
            u = u[:8]; li = (x[cl].strip(), (x[ct].strip() if ct is not None and ct < len(x) else ''))
            self.L[u].append((li, p)); self.par_ligne[li][u] = p
            try: self.xy.setdefault(u, (float(x[cx].replace(',', '.')), float(x[cy].replace(',', '.'))))
            except Exception: pass
        tr, ur, dr = jeu_csv(JEUX['regime']); er, rr, _ = lignes_csv(tr)
        kl, kt = colonne(er, r'code_ligne', r'^ligne$', r'ligne', sauf=(r'lib',)), colonne(er, r'rg_troncon', r'troncon')
        kd, kf = colonne(er, r'^pkd', r'pk_?deb', r'pk_d'), colonne(er, r'^pkf', r'pk_?fin', r'pk_f')
        kr = colonne(er, r'exploit', r'regime', r'^libelle', sauf=(r'ligne',))   # colonne « exploitati » (régime d'exploitation)
        self.info['regime'] = {'source': ur, 'lignes': len(rr), 'colonnes': er, 'exemples': [x[:8] for x in rr[:3]], 'sep': dr,
                               'valeurs': Counter(x[kr] for x in rr if kr is not None and kr < len(x)).most_common(12)}
        if None in (kl, kd, kf, kr): raise RuntimeError(f'régime : colonnes non reconnues {er}')
        kxd, kyd, kxf, kyf, kn = colonne(er, r'^x_d_l93'), colonne(er, r'^y_d_l93'), colonne(er, r'^x_f_l93'), colonne(er, r'^y_f_l93'), colonne(er, r'lib_ligne')
        bouts = defaultdict(list); self.noms_lignes = {}; self.ex_reg = defaultdict(list)
        for x in rr:
            if len(x) <= max(kl, kd, kf, kr): continue
            a, b, c = pk(x[kd]), pk(x[kf]), classe(x[kr])
            li = (x[kl].strip(), (x[kt].strip() if kt is not None and kt < len(x) else ''))
            if kn is not None: self.noms_lignes[li[0]] = x[kn]
            if kn is not None and len(self.ex_reg[x[kr]]) < 6 and x[kn] not in self.ex_reg[x[kr]]: self.ex_reg[x[kr]].append(x[kn])
            if a is None or b is None: continue
            try:
                bouts[li] += [(a, float(x[kxd].replace(',', '.')), float(x[kyd].replace(',', '.'))), (b, float(x[kxf].replace(',', '.')), float(x[kyf].replace(',', '.')))]
            except Exception: pass
            if not c: continue
            self.reg[li].append((min(a, b), max(a, b), c, x[kr]))
        # gare de bifurcation : rattachée aussi à une ligne qui commence ou finit à moins de 1,2 km d'elle
        self.ajouts = 0
        for li, B in bouts.items():
            if not B: continue
            for (p0, X0, Y0) in (min(B), max(B)):
                for u, (X, Y) in self.xy.items():
                    if abs(X - X0) < 1200 and abs(Y - Y0) < 1200 and ((X - X0) ** 2 + (Y - Y0) ** 2) ** .5 <= 1200 \
                       and all(l != li for l, _ in self.L[u]):
                        self.L[u].append((li, p0)); self.par_ligne[li][u] = p0; self.ajouts += 1
        # le régime ne donne pas toujours le rang du tronçon : repli sur le code de ligne seul
        self.reg_l = defaultdict(list)
        for (l, t), v in self.reg.items(): self.reg_l[l] += v
    def _regime(self, li, a, b):
        a, b = min(a, b), max(a, b); P = self.reg.get(li) or self.reg_l.get(li[0]) or []
        Z = [(c, l) for d, f, c, l in P if d < b and f > a] or [(c, l) for d, f, c, l in P if d <= a <= f or d <= b <= f]
        if not Z: return None
        self.lib[(li, a, b)] = sorted({l for _, l in Z})
        return 'VU' if any(c == 'VU' for c, _ in Z) else 'DV'
    def troncon(self, u1, u2, cache={}):
        """Régime entre deux gares qui se suivent : 'VU', 'DV', ou None (inconnu), avec le chemin employé."""
        k = (u1, u2) if u1 < u2 else (u2, u1)
        if k in cache: return cache[k]
        if ESSAI:
            n1, n2 = self.G.get(u1, ''), self.G.get(u2, '')
            vu = any(x in n1 for x in VU_ESSAI) and any(x in n2 for x in VU_ESSAI) or \
                 ('Portet' in n1 + n2 and any(x in n1 + n2 for x in ('Pins-Justaret',)))
            cache[k] = ('VU' if vu else 'DV', 'simulé'); return cache[k]
        A, B = self.L.get(u1, []), self.L.get(u2, [])
        if not A or not B: cache[k] = (None, 'gare absente de la liste des gares'); return cache[k]
        best = None
        for la, pa in A:
            for lb, pb in B:
                if la == lb or la[0] == lb[0]:
                    r = self._regime(la, pa, pb)
                    if r and (best is None or abs(pa - pb) < best[0]): best = (abs(pa - pb), r, f'ligne {la[0]} PK {pa:.1f}–{pb:.1f} : ' + ' / '.join(self.lib.get((la if la in self.reg else la, min(pa, pb), max(pa, pb)), [])))
        if best: cache[k] = (best[1], best[2]); return cache[k]
        # pas de ligne commune : passage par une gare de bifurcation présente sur les deux lignes
        for la, pa in A:
            for lb, pb in B:
                com = set(self.par_ligne.get(la, {})) & set(self.par_ligne.get(lb, {}))
                for j in com:
                    pj1, pj2 = self.par_ligne[la][j], self.par_ligne[lb][j]
                    r1, r2 = self._regime(la, pa, pj1), self._regime(lb, pj2, pb)
                    if r1 and r2:
                        d = abs(pa - pj1) + abs(pj2 - pb)
                        if best is None or d < best[0]: best = (d, 'VU' if 'VU' in (r1, r2) else 'DV', f'lignes {la[0]} et {lb[0]} par {j}', {u1: r1, u2: r2})
        if best: self.contact[k] = best[3]
        cache[k] = (best[1], best[2]) if best else (None, 'pas de ligne commune'); return cache[k]
    def au_contact(self, u1, u2, u):
        """Régime du tronçon u1–u2 du côté de la gare u (différent du régime du tronçon entier par une bifurcation)."""
        r = self.troncon(u1, u2)[0]; k = (u1, u2) if u1 < u2 else (u2, u1)
        return self.contact.get(k, {}).get(u, r)

# ---------- croisements ----------
def croisements(T, R):
    """Croisements en voie unique, rencontres écartées, chevauchements sur un tronçon VU, arrêts longs sans croisement."""
    presence = defaultdict(list)
    for n, t in T.items():
        if t['car']: continue
        for i, (u, a, d) in enumerate(t['r']): presence[u].append((a, d, n, i))
    X, ecartees, inconnus, anomalies, longs = [], Counter(), Counter(), [], []
    vus = set()
    for u, P in presence.items():
        P.sort()
        for x, (a1, d1, n1, i1) in enumerate(P):
            for a2, d2, n2, i2 in P[x + 1:]:
                if a2 > d1: break
                if n1 == n2: continue
                for (A, ia, B, ib) in ((n1, i1, n2, i2), (n2, i2, n1, i1)):
                    ra, rb = T[A]['r'], T[B]['r']
                    avant = {s[0] for s in ra[:ia]}; apres = {s[0] for s in ra[ia + 1:]}
                    bp = rb[ib - 1][0] if ib > 0 else None; bn = rb[ib + 1][0] if ib + 1 < len(rb) else None
                    if (bp in avant) or (bn in apres) or not ((bn in avant) or (bp in apres)):
                        continue   # même sens, ou train d'une autre ligne
                    c1 = ia > 0 and bn in avant and R.au_contact(ra[ia - 1][0], u, u) == 'VU'
                    c2 = ia + 1 < len(ra) and bp in apres and R.au_contact(u, ra[ia + 1][0], u) == 'VU'
                    for v in ((ra[ia - 1][0], u) if ia > 0 and bn in avant else None, (u, ra[ia + 1][0]) if ia + 1 < len(ra) and bp in apres else None):
                        if v and R.troncon(*v)[0] is None: inconnus[(v, R.troncon(*v)[1])] += 1
                    if c1 or c2:
                        aa, ab = ra[ia][1], rb[ib][1]
                        att = A if aa < ab else B if ab < aa else None
                        how = R.troncon(ra[ia - 1][0], u)[1] if c1 else R.troncon(u, ra[ia + 1][0])[1]
                        X.append({'gare': u, 'A': A, 'B': B, 'a': ra[ia][1:], 'b': rb[ib][1:], 'attend': att,
                                  'lab': how.split(' : ', 1)[1] if ' : ' in how else how,
                                  'ligne': (re.findall(r'lignes? (\w+)', how) or [''])[0]}); vus.add((A, ia))
                    else:
                        ecartees[A] += 1
    # deux trains de sens opposé sur un même tronçon en voie unique en même temps
    for A, t in T.items():
        if t['car']: continue
        ra = t['r']
        for k in range(len(ra) - 1):
            s1, s2 = ra[k], ra[k + 1]
            if R.troncon(s1[0], s2[0])[0] != 'VU': continue
            for a2, d2, B, j2 in presence.get(s2[0], []):
                rb = T[B]['r']
                if B == A or j2 + 1 >= len(rb) or rb[j2 + 1][0] != s1[0]: continue
                if s1[2] < rb[j2 + 1][1] and d2 < s2[1]:
                    anomalies.append({'A': A, 'B': B, 'de': s1[0], 'a': s2[0], 'ha': (s1[2], s2[1]), 'hb': (d2, rb[j2 + 1][1])})
        for i, (u, a, d) in enumerate(ra):
            if 3 <= d - a <= 30 and (A, i) not in vus and 0 < i < len(ra) - 1:
                if 'VU' in (R.au_contact(ra[i - 1][0], u, u), R.au_contact(u, ra[i + 1][0], u)): longs.append((A, u, a, d))
    return X, ecartees, inconnus, anomalies, longs

def axe(t, G):
    noms = {G.get(u, u) for u, _, _ in t['r']}
    for nom, cles in AXES:
        if any(c in noms for c in cles): return nom
    return None

def main():
    t0 = time.time(); P = Pages(); jours = P.liste('t'); out = ['# Croisements en voie unique (mesure)', '']
    out.append(f'Mesuré le {time.strftime("%Y-%m-%d %H:%M")} UTC{" (ESSAI LOCAL : régime simulé)" if ESSAI else ""}. '
               f'Horaires publiés : branche pages, {P.commit()} ; jours {", ".join(jours)}.')
    T0, G0 = trains_du_jour(P, JOURS_DETAIL[0])
    try:
        R = Reseau(G0)
    except Exception as e:
        out += ['', f'**Échec : {e}**']; ecrire(out); raise
    if not ESSAI:
        out += ['', '## Fichiers de SNCF Réseau', '']
        for k, nom in (('gares', 'Liste des gares'), ('regime', 'Régime d’exploitation des lignes')):
            i = R.info[k]
            out.append(f'- **{nom}** : {i["lignes"]} lignes, séparateur « {i["sep"]} », source {i["source"]}')
            out.append(f'  - colonnes : {", ".join(i["colonnes"])}')
            for x in i['exemples']: out.append(f'  - exemple : {" | ".join(x[:10])}')
            if 'valeurs' in i:
                out.append('  - valeurs du régime : ' + ', '.join(f'{v} ({n})' for v, n in i['valeurs']))
                for v, _ in i['valeurs']: out.append(f'    - {v} : par exemple {" ; ".join(R.ex_reg.get(v, [])[:5])}')
        out.append(f'- Gares rattachées en plus à une ligne qui commence ou finit à moins de 1,2 km (bifurcations) : {R.ajouts}')
    resume, details = [], {}
    gares_pub = set(); gares_trouvees = set()
    for j in jours:
        T, G = (T0, G0) if j == JOURS_DETAIL[0] else trains_du_jour(P, j)
        if ESSAI: R.G.update(G)
        X, ec, inc, an, lg = croisements(T, R)
        for t in T.values():
            if not t['car']:
                for u, _, _ in t['r']:
                    gares_pub.add(u)
                    if ESSAI or u in R.L: gares_trouvees.add(u)
        resume.append((j, sum(1 for t in T.values() if not t['car']), len(X) // 2, sum(ec.values()) // 2, len(inc), len(an) // 2, len(lg)))
        if j in JOURS_DETAIL: details[j] = (T, G, X, an, lg, inc)
        if j == JOURS_DETAIL[0]:
            par_regime = Counter(c['lab'] for c in X)
            banal = Counter(c['ligne'] for c in X if 'banalis' in c['lab'])
    out += ['', '## France entière, par jour', '',
            '| Jour | Trains | Croisements en voie unique | Rencontres écartées (double voie…) | Tronçons au régime inconnu | Sens opposés sur un même tronçon VU | Arrêts ≥ 3 min en VU sans croisement |',
            '|---|---|---|---|---|---|---|']
    for r in resume: out.append('| ' + ' | '.join(str(x) for x in r) + ' |')
    out += ['', f'Gares des horaires publiés reliées à une ligne de la liste des gares : {len(gares_trouvees)} sur {len(gares_pub)}.',
            '', f'Croisements du {JOURS_DETAIL[0]} selon le régime du tronçon en voie unique (France entière, chaque croisement compté pour ses deux trains) :']
    for v, n in par_regime.most_common(): out.append(f'- {v or "repéré par une bifurcation"} : {n}')
    out += ['', f'Lignes aux croisements les plus nombreux en « Voie banalisée » ({JOURS_DETAIL[0]}) :']
    for l, n in banal.most_common(20): out.append(f'- {l} {getattr(R, "noms_lignes", {}).get(l, "")} : {n}')
    for j, (T, G, X, an, lg, inc) in details.items():
        nom = lambda u: G.get(u, u)
        par = defaultdict(list)
        for c in X: par[c['A']].append(c)
        for ax, _ in AXES:
            trs = sorted((t['r'][0][2], n) for n, t in T.items() if not t['car'] and axe(t, G) == ax)
            out += ['', f'## {ax} · {j}', '']
            if not trs: out.append('Aucun train.'); continue
            controle = ax.startswith('Toulouse – Tarbes')
            if controle:   # ligne témoin : seulement les trains avec un croisement ou un cas à vérifier
                cas = {n for n in par} | {x['A'] for x in an} | {A for A, *_ in lg}
                out.append(f'{len(trs)} trains ; ci-dessous, seulement ceux qui ont un croisement ou un cas à vérifier.')
                trs = [x for x in trs if x[1] in cas]
            for _, n in trs:
                t = T[n]; r = t['r']
                out.append(f'- **{n}** ({t["type"]}) {nom(r[0][0])} {hh(r[0][2])} → {nom(r[-1][0])} {hh(r[-1][1])}')
                for c in sorted(par.get(n, []), key=lambda c: c['a'][0]):
                    w = 'on ne sait pas qui attend (même minute)' if not c['attend'] else (f'le {n} arrive le premier et attend' if c['attend'] == n else f'le {c["B"]} arrive le premier et attend')
                    out.append(f'  - croisement à {nom(c["gare"])} {hh(c["a"][0])}–{hh(c["a"][1])} avec le {c["B"]} '
                               f'({nom(T[c["B"]]["r"][0][0])} → {nom(T[c["B"]]["r"][-1][0])}, en gare {hh(c["b"][0])}–{hh(c["b"][1])}) : {w}')
                for x in an:
                    if x['A'] == n: out.append(f'  - à vérifier : sens opposé au {x["B"]} sur {nom(x["de"])} – {nom(x["a"])} '
                                               f'({n} {hh(x["ha"][0])}→{hh(x["ha"][1])}, {x["B"]} {hh(x["hb"][0])}→{hh(x["hb"][1])})')
                for A, u, a, d in lg:
                    if A == n: out.append(f'  - arrêt de {d - a} min à {nom(u)} ({hh(a)}–{hh(d)}) en voie unique, sans croisement trouvé')
        if j == JOURS_DETAIL[0]:
            # régime des tronçons des lignes détaillées, pour vérification sur le terrain
            vus, L = set(), []
            for n, t in T.items():
                if t['car'] or not axe(t, G): continue
                if axe(t, G).startswith('Toulouse – Tarbes') and t['type'] != 'TER': continue   # témoin : TER seulement
                for (u1, _, _), (u2, _, _) in zip(t['r'], t['r'][1:]):
                    k = tuple(sorted((u1, u2)))
                    if k in vus: continue
                    vus.add(k); reg, ch = R.troncon(u1, u2); L.append((axe(t, G), nom(u1), nom(u2), reg or 'inconnu', ch))
            out += ['', '## Régime des tronçons des lignes détaillées (à vérifier sur le terrain)', '', '| Ligne | Tronçon | Régime | Repérage |', '|---|---|---|---|']
            for ax, a, b, reg, ch in sorted(L): out.append(f'| {ax.split(" (")[0]} | {a} – {b} | {reg} | {ch} |')
            if inc:
                out += ['', '## Tronçons au régime inconnu (premiers cas, France entière)', '']
                for ((u1, u2), why), k in inc.most_common(25): out.append(f'- {nom(u1)} – {nom(u2)} : {why} ({k} fois)')
    out += ['', f'Durée : {time.time() - t0:.0f} s.']
    ecrire(out)

def ecrire(out):
    os.makedirs('mesures', exist_ok=True)
    chemin = SORTIE if not ESSAI else '/tmp/croisements-essai.md'
    open(chemin, 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print('\n'.join(out[:400]))

if __name__ == '__main__':
    main()
