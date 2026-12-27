"""Rejoue les codes du chapitre 2 et recalcule ses nombres.   python volumes/ENT/code/controler_02.py"""
import random, re, sys
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from rejeu import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_02 import *
import numpy as np
from scipy.optimize import linprog
rejouer("02-relaxation.qmd"); lire = lambda f: (V / f).read_text(encoding="utf8"); q = lire("chapitres/02-relaxation.qmd"); s = lire("exercices/02-enonces.qmd"); fr = lambda x, k=2: f"{float(x):.{k}f}".replace(".", ",")
L_ = lambda t_: [[x.replace("**", "").strip() for x in l_.split("|")] for l_ in re.findall(r"^\| D[1-4] \| (.*) \|$", t_, re.M)]
dit(L_(q)[:4] == L_(s) == [[str(x) for x in [f] + c] for f, c in zip(OUVRIR, LIVRER)], "tableau des coûts"); C_ = [[x.replace('**', '').strip() for x in l_.split('|')] for l_ in re.findall(r'^\| C[1-6] \| (.*) \|$', q, re.M)]; dit(C_ == [[fr(LIVRER[i][j] + F(OUVRIR[i], 6)) for i in range(4)] for j in range(6)], "coûts avec la part d'ouverture"); G = gains(PRIX); dit(L_(q)[4:8] == [[str(x) for x in g + [sum(g), f]] for g, f in zip(G, OUVRIR)], "tableau des gains")
a, c, y = faible(); dit(fr(a) == "25,83" and c == [2, 3, 3, 0, 0, 3] and y == [F(1, 3), 0, F(1, 6), F(1, 2)] and round((37 - float(a)) / 37 * 100) == 30 and [fr(faible(M)[0]) for M in (6, 12, 60)] == ["25,83", "20,42", "16,08"] and sum(min(k[j] for k in LIVRER) for j in range(6)) == 15, "limites faibles")
x = remplir(DEMI); dit(valeur(x, DEMI) == 36 == sum(PRIX) and permis(PRIX) and set(x.values()) == {F(1, 2)} and sum(a_ * b for a_, b in zip(OUVRIR, DEMI)) == 15.5, "limite forte 36, avec sa preuve"); dit([cout(S)[0] for S in descente((0,))] == [39, 38, 37] and descente((0,))[1:] == [(0, 3), (2, 3)] and [cout(S)[0] for S in descente((0,), False)] == [39, 38] and round(100 / 37, 1) == 2.7, "petits changements")
def forte(f, c):
    m, n = len(f), len(c[0]); A = np.zeros((m * n, m + m * n)); E = np.zeros((n, m + m * n))
    for i in range(m):
        for j in range(n): A[i * n + j, i] = -1; A[i * n + j, m + i * n + j] = 1; E[j, m + i * n + j] = 1
    return linprog(list(f) + sum(c, []), A, np.zeros(m * n), E, np.ones(n), bounds=(0, 1)).fun
def mini(f, c): return min(sum(f[i] for i in S) + sum(min(c[i][j] for i in S) for j in range(len(c[0]))) for S in [[i for i in range(len(f)) if z[i]] for z in product((0, 1), repeat=len(f))] if S)
def montee(f, c, ordre=None):
    n = len(c[0]); v = [min(l_[j] for l_ in c) for j in range(n)]
    for j in ordre or range(n):
        while permis([x + (k == j) for k, x in enumerate(v)], f, c): v[j] += 1
    return v
dit(abs(forte(OUVRIR, LIVRER) - 36) < 1e-7 and mini(OUVRIR, LIVRER) == 37, "limite forte par programme linéaire"); ok = dict(ordre=1, prix=1, faible=1, M=1); N = 120
for z in range(N):
    r = random.Random(z); m, n = r.randint(2, 4), r.randint(2, 5); f = [r.randint(1, 15) for _ in range(m)]; c = [[r.randint(0, 12) for _ in range(n)] for _ in range(m)]; w = faible(n, range(m), f, c)[0]; g = forte(f, c); o = mini(f, c); v = montee(f, c); ok["ordre"] &= float(w) <= g + 1e-7 and g <= o + 1e-7; ok["prix"] &= permis(v, f, c) and sum(v) <= g + 1e-7; ok["M"] &= faible(3 * n, range(m), f, c)[0] <= w
    A = np.zeros((m, m + m * n)); E = np.zeros((n, m + m * n))
    for i in range(m):
        A[i, i] = -n
        for j in range(n): A[i, m + i * n + j] = 1; E[j, m + i * n + j] = 1
    ok["faible"] &= abs(linprog(f + sum(c, []), A, np.zeros(m), E, np.ones(n), bounds=(0, 1)).fun - float(w)) < 1e-6
for n, x in ok.items(): dit(bool(x), f"résultat « {n} » sur {N} cas au hasard")
# exercices
b, d, _ = faible(D=(0, 1, 2)); dit(fr(b) == "33,67" and d == [2, 0, 0, 0, 0, 2] and round(300 / 52, 1) == 5.8, "ex 1 et 3"); v = (3, 8, 5, 3, 7, 4); dit([sum(g) for g in gains(v)] == [6, 0, 5, 9] and sum(v) == 30 and all(permis([x + (k == j) for k, x in enumerate(v)]) for j in range(6)), "ex 4"); dit([fr(min(k[j] + F(f, 12) for k, f in zip(LIVRER, OUVRIR))) for j in range(6)] == ["2,75", "7,00", "3,00", "2,83", "2,83", "2,00"], "ex 5")
def K(n):
    P = [(i, k) for i in range(n) for k in range(i)]; A = np.zeros((len(P), n))
    for r, (i, k) in enumerate(P): A[r, i] = A[r, k] = -1
    return linprog(np.ones(n), A, -np.ones(len(P)), bounds=(0, 1)).fun, min(sum(z) for z in product((0, 1), repeat=n) if all(z[i] or z[k] for i, k in P))
dit(all(abs(K(n)[0] - n / 2) < 1e-9 and K(n)[1] == n - 1 for n in range(3, 8)), "ex 6 et 12"); g = [5, -2, -4]; P2 = linprog([-5, 2, 4], [[2, -1, -1]], [0], bounds=(0, 1)); P1 = linprog([-5, 2, 4], [[1, -1, 0], [1, 0, -1]], [0, 0], bounds=(0, 1)); dit(abs(P1.fun) < 1e-9 and -P2.fun >= .5 - 1e-9, "ex 7")
C = lambda D: [cout(S)[0] for S in D]; dit(C(descente((1,))) == [56, 39, 38, 37] and C(descente((1,), False)) == [56, 43, 42, 37] and descente((1,), False) == [(1,), (1, 3), (3,), (2, 3)], "ex 8"); v = montee(OUVRIR, LIVRER); dit(v == [11, 10, 6, 2, 2, 2] and sum(v) == 33 and sum(montee(OUVRIR, LIVRER, [5, 4, 3, 2, 1, 0])) == 28 and [sum(g) for g in gains([11, 6, 2, 2, 2, 1])] == [8, 7, 9, 3], "ex 9")
dit(sum(G[1]) < 8 and all(any(G[i][j] and G[k][j] for j in range(6)) for i, k in ((0, 2), (0, 3), (2, 3))) and G[0][0] and G[2][0] and G[0][2] and G[3][2] and G[2][5] and G[3][5] and all(any(LIVRER[i][j] > PRIX[j] for j in range(6)) for i in (0, 2, 3)) and LIVRER[0][5] == 8 and LIVRER[2][1] == 10 and LIVRER[3][0] == 8, "ex 11")
js = (V.parents[1] / "commun/essai-limite.js").read_text(encoding="utf8"); dit(str(OUVRIR) in js and str(LIVRER) in js and str(PRIX) in js, "données de l'essai interactif"); bilan()
