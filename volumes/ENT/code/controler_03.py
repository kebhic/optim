"""Rejoue les codes du chapitre 3 et recalcule ses nombres.   python volumes/ENT/code/controler_03.py"""
import random, re, sys
from fractions import Fraction as F
from itertools import product
from math import ceil, floor
from pathlib import Path
from rejeu import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_03 import *
from figures_02 import DEMI
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix
rejouer("03-separation.qmd"); lire = lambda f: (V / f).read_text(encoding="utf8"); q = lire("chapitres/03-separation.qmd"); s = lire("exercices/03-enonces.qmd"); k_ = lire("exercices/03-corriges.qmd"); x_ = lire("exercices/_03-enonces.qmd")
def tab(t_, tete):
    """Lignes du tableau dont l'en-tête commence par « tete »."""
    L = t_[t_.index("| " + tete):].split("\n\n")[0].split("\n")[2:]; return [[c.replace("**", "").strip() for c in x.strip("| ").split("|")] for x in L]
C0 = [["D%d" % (i + 1)] + [str(x) for x in [f] + c] for i, (f, c) in enumerate(zip(OUVRIR, LIVRER))]; dit(tab(q, "Dépôt | Ouvrir") == C0 == tab(s, "Dépôt | Ouvrir"), "tableau des coûts")
M = [["C%d" % (j + 1)] + [fr2 if (fr2 := f"{float(LIVRER[i][j] + F(OUVRIR[i], 6)):.2f}".replace(".", ",")) and i < 3 else str(LIVRER[3][j]) for i in range(4)] for j in range(6)]; dit(tab(q, "Commune | D1") == M, "coûts quand D4 est ouvert"); dit(limite([None, None, None, 1]) == (F(181, 6), [F(1, 6), 0, F(1, 6), 1]), "limite 30,17")
T, U = recherche(); R = tab(q, "Étape | Cas"); D = lambda e: (tuple(i for i in range(4) if e[i] == 1), tuple(i for i in range(4) if e[i] == 0))
def cas(txt):
    o, f_ = [], []
    for p in re.split(r", ", txt):
        n = [int(z) - 1 for z in re.findall(r"D(\d)", p)]; (o if "ouvert" in p else f_).extend(n)
    return tuple(sorted(o)), tuple(sorted(f_))
dit(U == 37 and [(r[0], r[2]) for r in R] == [(str(k + 1), fr(t_[1])) for k, t_ in enumerate(T)] and all(cas(r[1]) == D(t_[0]) for r, t_ in zip(R, T)) and all((r[3] == f"couper sur D{t_[2] + 1}") if isinstance(t_[2], int) else r[3].startswith("plan" if t_[2] == "plan" else "trop cher") for r, t_ in zip(R, T)), "les neuf étapes")
n = lambda **o: len(recherche(**o)[0]); dit([int(r[2]) for r in tab(q, "Dépôt à couper")] == [n(), n(dabord=0), n(choix=premier), n(choix=premier, dabord=0), n(ordre="limite")], "nombre d'étapes par règle"); dit([n(U=37), n(U=37, dabord=0), n(U=37, ordre="limite")] == [9, 9, 9] and n(arrondir=False) == 11, "départ à 37, et sans arrondi")
dit([[int(z) for z in r] for r in tab(q, "Coupures")] == [[k, a, b, a - b] for k, (a, b) in enumerate(ecarts())] and round(300 / 37, 1) == 8.1 and round(800 / 39, 1) == 20.5 and round(700 / 38, 1) == 18.4, "écart après chaque coupure")
MOD = {}
def forte(e, f=OUVRIR, c=LIVRER):
    m, n = len(f), len(c[0]); cle = (tuple(f), tuple(map(tuple, c)))
    if cle not in MOD:
        A = lil_matrix((m * n, m + m * n)); E = lil_matrix((n, m + m * n))
        for i in range(m):
            for j in range(n): A[i * n + j, i] = -1; A[i * n + j, m + i * n + j] = 1; E[j, m + i * n + j] = 1
        MOD[cle] = A.tocsr(), E.tocsr(), np.r_[f, np.ravel(c)]
    A, E, g = MOD[cle]; r = linprog(g, A, np.zeros(m * n), E, np.ones(n), bounds=[(0, 1) if v is None else (v, v) for v in e] + [(0, 1)] * (m * n))
    return None if r.status else (r.fun, [round(float(v), 6) for v in r.x[:m]])
W, U2 = recherche(lim=forte); dit(U2 == 37 and [round(w[1], 6) for w in W] == [36, 38, 37] and W[0][3] == [.5, 0, .5, .5] and W[0][2] == 0, "limite forte : trois étapes"); G = lambda i, v: round(forte([v if k == i else None for k in range(4)])[0], 6); dit([[int(z) for z in r[1:]] for r in tab(x_, "Dépôt | S'il")] == [[G(1, 1), G(1, 0)], [G(3, 1), G(3, 0)]] and forte([None] * 3 + [1])[1] == [0, 0, 1, 1] and len(recherche(lim=forte, choix=lambda y, L: 3)[0]) == 3, "ex 7")
def hasard(m, n, g):
    """Étapes avec la limite faible puis forte ; coûts tirés au hasard, départ par petits changements."""
    r = np.random.default_rng(g); f = r.integers(20, 41, m); C = r.integers(1, 31, (m, n)); co = lambda S: f[S].sum() + C[S].min(0).sum()
    def faible(e):
        K = C + np.array([f[i] / n if e[i] is None else 0 if e[i] else 1e9 for i in range(m)])[:, None]
        if K.min() >= 1e9: return None
        y = np.bincount(K.argmin(0), minlength=m) / n; return K.min(0).sum() + sum(f[i] for i in range(m) if e[i]), [y[i] if e[i] is None else e[i] for i in range(m)]
    S = [min(range(m), key=lambda i: co([i]))]
    while 1:
        N = [S + [i] for i in range(m) if i not in S] + [[k for k in S if k != i] for i in S if len(S) > 1] + [[k for k in S if k != i] + [j] for i in S for j in range(m) if j not in S]; b = min(N, key=co)
        if co(b) >= co(S): break
        S = b
    R = []
    for lim in (faible, lambda e: forte(e, f, C)):
        U = int(co(S)); P = [[None] * m]; k = 0
        while P:
            e = P.pop(); k += 1; w = lim(e)
            if w is None or ceil(w[0] - 1e-6) >= U: continue
            L = [i for i in range(m) if e[i] is None and 1e-6 < w[1][i] < 1 - 1e-6]; U = min(U, int(co([i for i in range(m) if w[1][i] > 1e-6])))
            if L:
                i = min(L, key=lambda i: abs(w[1][i] - .5))
                for v in (0, 1): P.append(e[:i] + [v] + e[i + 1:])
        R.append((k, U))
    assert R[0][1] == R[1][1]; return R[0][0], R[1][0]
for r in tab(q, "Dépôts | Choix"):
    m = int(r[0]); z = lambda t_: [int(re.sub(r"\s", "", a)) for a in t_.split("à")]
    H = [hasard(m, 2 * m, g) for g in range(3)]; dit(z(r[1]) == [2 ** m - 1] and all(z(r[2 + k]) == [min(h[k] for h in H), max(h[k] for h in H)] for k in (0, 1)), f"{m} dépôts au hasard : {H}")
ok = dict(exact=1, monte=1, meilleur=1); N = 150
for z in range(N):
    r = random.Random(z); m, n_ = r.randint(2, 5), r.randint(2, 5); f = [r.randint(1, 15) for _ in range(m)]; c = [[r.randint(0, 12) for _ in range(n_)] for _ in range(m)]
    mini = min(sum(f[i] for i in S) + sum(min(c[i][j] for i in S) for j in range(n_)) for S in [[i for i in range(m) if b[i]] for b in product((0, 1), repeat=m)] if S)
    for o in (dict(), dict(dabord=0), dict(choix=premier), dict(ordre="limite", arrondir=False)):
        t_, u = recherche(U=10 ** 6, f=f, c=c, **o); ok["exact"] &= u == mini; L = {tuple(e): a for e, a, _, _ in t_}
        for e, a, d, _ in t_:
            if isinstance(d, int):
                for v in (0, 1): g = list(e); g[d] = v; w = L.get(tuple(g)); ok["monte"] &= w is None or w >= a
                if o.get("ordre"): ok["meilleur"] &= a <= mini
for a, x in ok.items(): dit(bool(x), f"résultat « {a} » sur {N} cas au hasard")
# exercices
a, y = limite([None, None, 1, None]); dit(fr(a) == "32,67" and y == [F(1, 6), 0, 1, F(1, 2)], "ex 2"); dit(2 ** 5 - 1 == 31 and 2 ** 11 - 1 == 2047 and 2 ** 31 // 10 ** 8 == 21, "ex 3 et 10"); dit([limite([1, None, v, 0])[0] for v in (1, 0)] == [43, 39], "ex 5")
P7 = recherche(U=37)[0]; dit([t_[2] for t_ in P7] == [3, 0, "arrêt", 2, "arrêt", "arrêt", 0, "arrêt", "arrêt"] and n(dabord=0) == 13, "ex 6"); dit(any(fr(t_[1]) == "37,67" and isinstance(t_[2], int) for t_ in recherche(dabord=0)[0]), "ex 12")
g, p = [20, 8, 18, 10], [4, 2, 6, 5]
def sac(e):
    r = 8 - sum(p[i] for i in e if e[i]); z = sum(g[i] for i in e if e[i]); x = dict(e)
    if r < 0: return None
    for i in range(4):
        if i not in e: w = min(F(1), F(r, p[i])); x[i] = w; z += w * g[i]; r -= w * p[i]
    return z, x
P, U, S = [{}], 0, []
while P:
    e = P.pop(); w = sac(e)
    if w is None: S.append(None); continue
    S.append(w[0]); h = [i for i in range(4) if 0 < w[1][i] < 1]
    if floor(w[0]) <= U: continue
    if not h: U = w[0]; continue
    P += [{**e, h[0]: 0}, {**e, h[0]: 1}]
dit(S == [34, 28, None, 26, 32, 25, 28] and U == 28 == max(sum(a * b for a, b in zip(g, z)) for z in product((0, 1), repeat=4) if sum(a * b for a, b in zip(p, z)) <= 8) and [r[2] for r in tab(k_, "Étape | Cas")] == ["34", "28", "aucune", "26", "32", "25", "28"], "ex 8")
def resiste(n, k, u): return linprog([0] * n + [1], A_eq=[[2] * n + [1]], b_eq=[n], bounds=[(1, 1)] * u + [(0, 0)] * (k - u) + [(0, 1)] * (n - k + 1)).fun
dit(all(abs(resiste(n_, k, u)) < 1e-9 for n_ in (3, 5, 7, 9) for k in range((n_ - 1) // 2 + 1) for u in range(k + 1)), "ex 10"); gain = lambda v, i: sum(max(0, a - b) for a, b in zip(v, LIVRER[i])); a, b = (3, 6, 5, 9, 11, 3), (3, 9, 5, 2, 2, 7)
dit([gain(a, i) for i in (1, 2, 3)] == [4, 9, 12] and sum(a) == 37 and [gain(b, i) for i in range(4)] == [0, 0, 4, 12] and sum(b) == 28 and str(a).replace(" ", "") in x_ and str(b).replace(" ", "") in x_, "ex 11")
js = (V.parents[1] / "commun/essai-arbre.js").read_text(encoding="utf8"); J = {x.split()[0]: [float(z) for z in x.split()[1:]] for x in re.search(r'fromEntries\("([^"]+)"', js)[1].split(";")}; dit(str(OUVRIR) in js and str(LIVRER) in js and len(J) == 80 and all((w := forte([None if c == "?" else int(c) for c in e])) and abs(w[0] - v[0]) < 1e-6 and max(abs(a - b) for a, b in zip(w[1], v[1:])) < 1e-5 for e, v in J.items()), "données de l'essai interactif"); bilan()
