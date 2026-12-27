"""Rejoue les codes du chapitre 5 et recalcule ses nombres.   python volumes/ENT/code/controler_05.py"""
import random, re, sys
from fractions import Fraction as F
from itertools import product
from math import ceil
from pathlib import Path
from rejeu import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_05 import *
from figures_02 import PRIX, gains
from figures_04 import BOIS, HEURES, entiers, meilleur
import numpy as np, scipy
from scipy.optimize import Bounds, LinearConstraint, linprog, milp
rejouer("05-separation-coupes.qmd"); lire = lambda f: (V / f).read_text(encoding="utf8"); q = lire("chapitres/05-separation-coupes.qmd"); s = lire("exercices/05-enonces.qmd"); x_ = lire("exercices/_05-enonces.qmd")
def tab(t_, tete):
    L = t_[t_.index("| " + tete):].split("\n\n")[0].split("\n")[2:]; return [[c.replace("**", "").strip() for c in x.strip("| ").split("|")] for x in L]
C0 = [["D%d" % (i + 1)] + [str(x) for x in [f] + c] for i, (f, c) in enumerate(zip(OUVRIR, LIVRER))]; dit(tab(q, "Dépôt | Ouvrir") == C0 == tab(s, "Dépôt | Ouvrir"), "tableau des coûts")
J, U, k, L = melange(1); R = tab(q, "N° | Cas"); f2 = lambda v: fr(round(v, 6)); dit(U == 37 and [r[2:4] for r in R] == [[f2(h[0]), f2(h[1]) if len(h) > 1 else "–"] for _, h, _ in J] and [r[4] for r in R] == ["couper sur D1", "plan : $U=38$", "couper sur D4", "plan : $U=37$", "trop cher"] and [d for _, _, d in J] == [0, "plan", 3, "plan", "arrêt"] and len(L) == 9, "les cinq étapes")
M = [melange(t) for t in range(4)]; dit([[int(z) for z in r] for r in tab(q, "Tours par cas")] == [[t, len(m[0]), m[2], len(m[3])] for t, m in enumerate(M)], "cas, calculs et liens par nombre de tours")
H = M[3][0][0][1]; w = relaxation([None] * 4, M[3][3], True); dit([f2(b - a) for a, b in zip(H, H[1:])] == ["6", "3,17", "1"] and len(H) == 4 and abs(w[0] - 37) < 1e-7 and np.allclose(w[1], [0, 0, 1, 1]), "un cas et 5 calculs avec la coupe du triangle")
Z = entiers([BOIS, HEURES]); dit(max(x for x, y in Z if y >= 2) == 1 and (3, 0) in Z, "coupe locale"); G = [sum(g) for g in gains(PRIX)]; dit(36 + OUVRIR[1] - G[1] == 43, "D2 fermé pour toujours")
def hi(m, g, long, **o):
    n = 2 * m; r = np.random.default_rng(g); f = r.integers(20, 41, m); C = r.integers(1, 31, (m, n)); D = np.kron(np.eye(m), np.ones((n, 1))); A = np.hstack([-D, np.eye(m * n)]) if long else np.hstack([-n * np.eye(m), D.T]); z = milp(np.r_[f, C.ravel()], constraints=[LinearConstraint(A, -np.inf, 0), LinearConstraint(np.hstack([np.zeros((n, m)), np.tile(np.eye(n), m)]), 1, 1)], integrality=np.r_[np.ones(m), np.zeros(m * n)], bounds=Bounds(0, 1), options=o); return round(z.fun), z.mip_node_count, z.mip_dual_bound
if scipy.__version__ == "1.18.1":
    for r in tab(q, "Dépôts | Modèle court"):
        W = [[hi(int(r[0]), g, l_) for g in range(3)] for l_ in (False, True)]; dit(r[1:] == [f"{min(a[1] for a in w)} à {max(a[1] for a in w)}" for w in W] and [a[0] for a in W[0]] == [a[0] for a in W[1]], f"{r[0]} dépôts avec HiGHS : {[[a[1] for a in w] for w in W]}")
    z = hi(20, 0, False, mip_rel_gap=.05); dit(z[:2] == (292, 9) and round(z[2], 2) == 278.76 and round((292 - z[2]) / 292 * 100, 1) == 4.5, "écart de 5 %")
else: print("scipy", scipy.__version__, ": le nombre de cas de HiGHS n'est pas comparé (texte : 1.18.1)")
ok = dict(exact=1, fermer=1); N = 80
for z in range(N):
    r = random.Random(z); m, n = r.randint(2, 4), r.randint(2, 5); f = [r.randint(1, 15) for _ in range(m)]; c = [[r.randint(0, 12) for _ in range(n)] for _ in range(m)]; co = {S: sum(f[i] for i in range(m) if S[i]) + sum(min(c[i][j] for i in range(m) if S[i]) for j in range(n)) for S in product((0, 1), repeat=m) if any(S)}
    for t in (0, 1, 2, 5): ok["exact"] &= melange(t, 10 ** 6, f, c)[1] == min(co.values())
    v = [min(l_[j] for l_ in c) for j in range(n)]
    for _ in range(60):
        j = r.randrange(n); u = v[:]; u[j] += 1
        if all(sum(g) <= a for g, a in zip(gains(u, c), f)): v = u
    g = [sum(x) for x in gains(v, c)]; ok["fermer"] &= all(co[S] >= sum(v) + f[i] - g[i] for S in co for i in range(m) if S[i])
for a, x in ok.items(): dit(bool(x), f"résultat « {a} » sur {N} cas au hasard")
# exercices
dit(max(y for x, y in Z if x >= 3) == 1 and (1, 2) in Z, "ex 3"); dit([round(100 * a / b, 1) for a, b in ((12, 240), (2, 236), (15, 500))] == [5, .8, 3], "ex 4 et 9"); v = (3, 8, 5, 3, 7, 4); g = [sum(a) for a in gains(v)]; dit(g == [6, 0, 5, 9] and [30 + a - b for a, b in zip(OUVRIR, g)] == [34, 38, 34, 33], "ex 6")
K = [BOIS, HEURES]; X = lambda *c: float(meilleur(K + list(c))[0]); dit(X() == 13.5 and X((0, 1, 2)) == 13 and X((0, 1, 2), (1, 0, 1)) == 12 and X((0, 1, 2), (-1, 0, -2)) == 12.75 and not [p for p in Z if p[1] >= 3] and 9 > 8 and X((1, 2, 5)) == 12.5 and meilleur(K + [(1, 2, 5), (0, 1, 2)]) == (12, (1, 2)), "ex 7")
p, a = [4, 2, 6, 5], [20, 8, 18, 10]; lp = lambda A, b, B: -linprog([-z for z in a], A, b, bounds=B).fun; I = (0, 1); dit([round(lp([p, [1, 0, 1, 0]], [8, 1], [I, I, I, d]), 6) for d in (I, (0, 0), (1, 1))] == [32, 28, 25] and abs(lp([p, [1, 0, 1, 1]], [8, 1], [I] * 4) - 28) < 1e-9, "ex 8")
al = lambda t: all(x <= 1 + t * (2 - y) for x, y in Z); dit(al(2) and not al(1.99) and max(x for x, y in Z if y == 1) == 3 and max(x for x, y in Z if y == 0) == 5, "ex 10")
u = (7, 9, 4, 6, 7, 8); h = [sum(max(0, u[j] - LIVRER[i][j] - 4 * ((i, j) in TRI)) for j in range(6)) for i in range(4)]; fp = [b - 4 * (i != 1) for i, b in enumerate(OUVRIR)]; co = {S: sum(OUVRIR[i] for i in S) + sum(min(LIVRER[i][j] for i in S) for j in range(6)) for S in [tuple(i for i in range(4) if z[i]) for z in product((0, 1), repeat=4)] if S}; dit(fp == [6, 8, 5, 8] and h == [5, 3, 5, 8] and [37 + b - c for b, c in zip(fp, h)] == [38, 42, 37, 37] and (co[2,], co[3,]) == (46, 42) and [S for S in co if co[S] == 37] == [(2, 3)], "ex 11")
dit(max(t for t in range(3000) if t + 2 ** 8 - 1 < 2 ** 11 - 1) == 1791 and max(t for t in range(50) if (t + 1) * (2 ** 8 - 1) < 2 ** 11 - 1) == 7, "ex 12")
js = (V.parents[1] / "commun/essai-melange.js").read_text(encoding="utf8"); dit(str(OUVRIR) in js and str(LIVRER) in js and str([list(z) for z in TRI]) in js, "données de l'essai interactif"); bilan()
