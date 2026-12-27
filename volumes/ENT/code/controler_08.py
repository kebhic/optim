"""Rejoue les codes du chapitre 8 et recalcule ses nombres.   python volumes/ENT/code/controler_08.py"""
import random, re, sys
from fractions import Fraction as F
from math import ceil
from pathlib import Path
from rejeu import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_08 import *
import numpy as np
from scipy.optimize import Bounds, LinearConstraint, linprog, milp
rejouer("08-localiser.qmd"); lire = lambda f: (V / f).read_text(encoding="utf8"); q = lire("chapitres/08-localiser.qmd"); s = lire("exercices/08-enonces.qmd"); x_ = lire("exercices/_08-enonces.qmd")
def tab(t_, tete):
    L = t_[t_.index("| " + tete):].split("\n\n")[0].split("\n")[2:]; return [[c.replace("**", "").strip() for c in x.strip("| ").split("|")] for x in L]
def modele(u=TAILLE, liens=1, mini=0, coupes=(), entier=0, S=None, d=CAMIONS, f=OUVRIR, c=LIVRER):
    """Avec partage : (coût, y, x). entier=0 : relaxation. S : dépôts fixés."""
    m, n = len(f), len(d); u = [u] * m if isinstance(u, int) else u; A, lo, hi = [], [], []
    for j in range(n): r = np.zeros(m + m * n); r[m + j::n] = 1; A.append(r); lo.append(1); hi.append(1)
    for i in range(m):
        r = np.zeros(m + m * n); r[m + n * i:m + n * i + n] = d; r[i] = -u[i]; A.append(r); lo.append(-np.inf); hi.append(0)
        for K in ([[j] for j in range(n)] if liens else []) + list(coupes): r = np.zeros(m + m * n); r[[m + n * i + j for j in K]] = 1; r[i] = -max(1, len(K) - 1); A.append(r); lo.append(-np.inf); hi.append(0)
    if mini: r = np.zeros(m + m * n); r[:m] = 1; A.append(r); lo.append(mini); hi.append(np.inf)
    b = Bounds(np.r_[[float(S is not None and i in S) for i in range(m)], np.zeros(m * n)], np.r_[[float(S is None or i in S) for i in range(m)], np.ones(m * n)])
    r = milp(np.r_[f, np.ravel(c)], constraints=LinearConstraint(np.array(A), lo, hi), bounds=b, integrality=np.r_[np.full(m, entier), np.zeros(m * n)]); return (r.fun, r.x[:m], r.x[m:].reshape(m, n)) if r.status == 0 else None
val = lambda *a, **k: round(modele(*a, **k)[0], 2)
def gain(v, lam, u=TAILLE, d=CAMIONS, c=LIVRER): return [u * k + sum(max(0, p - a - k * e) for p, a, e in zip(v, l_, d)) for k, l_ in zip(lam, c)]
dit([[int(v) for v in r[1:]] for r in tab(q, "Dépôt | Ouvrir")] == [[f] + l_ for f, l_ in zip(OUVRIR, LIVRER)] == [[int(v) for v in r[1:]] for r in tab(s, "| Ouvrir")[:4]] and [int(v) for v in tab(q, "Commune | C1")[0][1:]] == CAMIONS + [26] == [int(v) for v in tab(s, "| Ouvrir")[4][2:]] + [26], "données")
dit(cout((2, 3))[0] == 37 and charges((2, 3, 3, 3, 2, 3)) == [0, 0, 8, 18] and sorted(cout(S)[0] for S in CHOIX)[:2] == [37, 38], "le plan du chapitre 1 déborde"); dit(val(entier=1) == 38 == val(S=(0, 3)) and val(S=(2, 3)) == 40, "avec partage : 38"); dit(sans_partage() == (40, (2, 3)) and seul((0, 3)) == (41, (0, 0, 3, 3, 0, 3)) and charges(seul((2, 3))[1]) == [0, 0, 12, 14], "sans partage : 40, et 41")
dit([F(LIVRER[2][j] - LIVRER[3][j], CAMIONS[j]) for j in (1, 2, 3, 5)] == [1, F(4, 3), F(10, 7), F(3, 4)], "camion à déplacer")
W = [min((LIVRER[i][j] + F(CAMIONS[j] * OUVRIR[i], 14), i) for i in range(4)) for j in range(6)]; dit([r[1:] for r in tab(q, "Commune | Dépôt")] == [[f"D{i + 1}", str(LIVRER[i][j]), fr(round(float(z - LIVRER[i][j]), 2)), fr(round(float(z), 2))] for j, (z, i) in enumerate(W)] and round(float(sum(z for z, _ in W)), 2) == 34.71 == val(liens=0), "limite faible 34,71")
v, lam = [F(11, 2), 10, F(23, 4), F(15, 4), 8, F(9, 2)], [F(1, 4), 0, 0, F(1, 4)]; g = gain(v, lam); dit(sum(v) == F(75, 2) and val() == 37.5 and [r[3] for r in tab(q, "Dépôt | Places")] == [fr(z) for z in g] and all(a <= b for a, b in zip(g, OUVRIR)), "prix : limite 37,5"); dit([[fr(14 * lam[i])] + [fr(z) for z in [p - LIVRER[i][j] - lam[i] * CAMIONS[j] for j, p in enumerate(v)] if z > 0] for i in range(4)] == [[r[1]] + r[2].split(" + ") for r in tab(q, "Dépôt | Places")], "détail des gains"); dit(gain([4, 9, 6, 3, 9, 5], [0] * 4) <= OUVRIR and sum([4, 9, 6, 3, 9, 5]) == 36, "places à prix nul : 36")
z, y, x = modele(); dit(abs(sum(y) - 1.875) < 1e-6 and val(mini=2) == 37.67 and val(coupes=[(0, 3, 4)]) == 39.95 and sum(CAMIONS[j] for j in (0, 3, 4)) == 15, "coupes : 37,67 et 39,95"); dit(round(1 + 1 + 6 / 7, 2) == 2.86, "coupe fausse avec partage")
def voisins(S): S = set(S); return [tuple(sorted(T)) for T in [S | {i} for i in range(4) if i not in S] + [S - {i} for i in S if len(S) > 1]], [tuple(sorted(S - {i} | {k})) for i in S for k in range(4) if k not in S]
def descente(S, ech=1):
    P = [S]
    while 1:
        a, b = voisins(P[-1]); L = [(seul(T)[0], T) for T in a + (b if ech else []) if seul(T)]
        if not L or min(L)[0] >= seul(P[-1])[0]: return [(seul(T)[0], T) for T in P]
        P.append(min(L)[1])
dit(descente((0, 1)) == [(51, (0, 1)), (41, (0, 3)), (40, (2, 3))], "petits changements"); dit([[int(r[0]), float(r[1].replace(",", ".")), int(r[2])] for r in tab(q, "Taille | Avec")] == [[u, val(u, entier=1), sans_partage(u)[0]] for u in (13, 14, 15, 17, 18)] and sans_partage(16)[0] == 38 and [val(u, entier=1) for u in range(13, 20)] == [38, 38, 38, 38, 37.75, 37, 37], "tailles"); dit(sans_partage([14, 14, 14, 18]) == (37, (2, 3)) and [sans_partage([14, 14, 14, u])[0] for u in (15, 16, 17)] == [40] * 3, "agrandir D4 seulement")
N = [min((cout(S)[2], S) for S in CHOIX if len(S) == p) for p in range(1, 5)]; dit([z for z, _ in N] == [29, 16, 15, 15] == [int(r[2]) for r in tab(q, "Dépôts | Les")] and N[0][1] == (0,) and cout((2, 3))[2] == 16 and N[2][1] == (0, 2, 3), "nombre de dépôts")
ob = q[q.rindex("région, 1"):]; a, b = map(float, re.search(r"limites : ([\d.]+) puis ([\d.]+)", ob).groups()); c, d_ = map(float, re.search(r"avec partage : ([\d.]+)  sans partage : ([\d.]+)", ob).groups()); dit((round(100 * (1 - a / c)), round(100 * (1 - b / c)), round(100 * (d_ / c - 1), 1)) == (13, 3, .3), "grande région")
ok = dict(prix=1, partages=1, coupe=1, ordre=1, nombre=1); n_ = 60
for z_ in range(n_):
    r = random.Random(z_); m, n = r.randint(2, 4), r.randint(3, 5); d = [r.randint(1, 7) for _ in range(n)]; u = r.randint(max(d), max(d) + 6); c = [[r.randint(1, 12) for _ in range(n)] for _ in range(m)]; f = [r.randint(3, 15) for _ in range(m)]
    if m * u < sum(d): continue
    L = modele(u, d=d, f=f, c=c)[0]; P = modele(u, entier=1, d=d, f=f, c=c); T = [seul(S, [u] * 4, d, c, f) for k in range(1, m + 1) for S in combinations(range(m), k)] if m == 4 else []; T = [t_[0] for t_ in T if t_]
    lam = [F(r.randint(0, 4), 4) for _ in range(m)]; v = [F(r.randint(0, 24), 2) for _ in range(n)]; g = gain(v, lam, u, d, c); h = max([F(1)] + [a / b for a, b in zip(g, f)]); v2, l2 = v, lam
    if h > 1:   # on baisse tous les prix jusqu'à ce qu'ils soient permis
        while any(a > b for a, b in zip(gain(v2, l2, u, d, c), f)): v2, l2 = [p * F(9, 10) for p in v2], [p * F(9, 10) for p in l2]
    ok["prix"] &= sum(v2) <= L + 1e-6; ok["ordre"] &= L <= P[0] + 1e-6 and all(t_ >= P[0] - 1e-6 for t_ in T); ok["nombre"] &= round(sum(P[1])) >= ceil(sum(d) / u)
    S = [i for i in range(m) if P[1][i] > .5]; E = np.zeros((n, len(S) * n)); G = np.zeros((len(S), len(S) * n))
    for a, i in enumerate(S):
        for j in range(n): E[j, a * n + j] = 1; G[a, a * n + j] = d[j]
    w = linprog([c[i][j] for i in S for j in range(n)], G, [u] * len(S), E, np.ones(n), method="highs-ds").x.reshape(len(S), n); ok["partages"] &= sum((w[:, j] > 1e-7).sum() > 1 for j in range(n)) <= len(S) - 1
    K = [K for k in range(2, n + 1) for K in combinations(range(n), k) if sum(d[j] for j in K) > u]; ok["coupe"] &= not T or not K or modele(u, coupes=K, d=d, f=f, c=c)[0] <= min(T) + 1e-6
for a, t_ in ok.items(): dit(bool(t_), f"résultat « {a} » sur {n_} cas au hasard")
# exercices
a = (0, 0, 3, 3, 0, 3); dit(charges(a) == [12, 0, 0, 14] and 22 + sum(LIVRER[i][j] for j, i in enumerate(a)) == 41, "ex 1"); dit([k for k in range(8) if 8 + k <= 14 and 11 + 7 - k <= 14] == [4, 5, 6] and LIVRER[0][3] == LIVRER[3][3], "ex 2")
def caisses(d, u, k):
    def f(L, B): return not L or any(B[i] + L[0] <= u and f(L[1:], B[:i] + [B[i] + L[0]] + B[i + 1:]) for i in range(k))
    return f(d, [0] * k)
D = [9, 8, 7, 6, 5, 4]; dit(sum(D) == 39 and caisses(D, 13, 3) and not caisses(D, 13, 2) and caisses(D, 12, 4) and not caisses(D, 12, 3) and not caisses([9, 9, 8], 14, 2), "ex 3"); dit(4 + 7 + 4 == 15 and 6 + 4 + 4 == 14, "ex 4"); dit(round(37 + 4 * .6, 1) == 39.4 and F(3, 4) * 4 == 3 and val([14, 14, 14, 18], entier=1) == 37, "ex 5")
v = [6, 10, F(13, 2), F(11, 2), 6, 3]; dit(gain(v, [F(1, 2), 0, 0, F(1, 2)]) == [10, 2, F(15, 2), 12] and sum(v) == 37 and gain(v, [0] * 4)[0] == 13, "ex 6"); dit(F(5, 3) - F(2, 3) - (F(9, 4) - F(6, 4)) == F(1, 4) and [LIVRER[0][1], LIVRER[3][1], LIVRER[0][2], LIVRER[3][2]] == [9, 6, 5, 2], "ex 7")
t8 = {k: int(b) for r in tab(x_, "Dépôts | Coût | Dépôts") for k, b in zip(r[::2], r[1::2]) if k}; dit(all(seul(tuple(range(4)) if k == "les quatre" else tuple(int(w) - 1 for w in re.findall(r"\d", k)))[0] == b for k, b in t8.items()) and len(t8) == 11, "ex 8, tableau"); dit(descente((0, 2), 0) == [(44, (0, 2))] and descente((0, 2))[-1] == (40, (2, 3)) and [z for z, _ in descente((0, 1, 2, 3), 0)] == [54, 46, 40], "ex 8, chemins")
dit(all(min((p * f_ + w, p) for p, w in enumerate((29, 16, 15, 15), 1))[1] == (3 if f_ < 1 else 2 if f_ < 13 else 1) for f_ in (F(1, 2), F(3, 2), 5, 12, 14, 30)), "ex 9"); dit(caisses([3, 5, 6, 7, 9], 15, 2) and not caisses([8, 8, 8, 3, 3], 15, 2), "ex 10"); dit(F(2, 3) + F(4, 7) + F(2, 3) == F(40, 21) and 6 * F(2, 3) + 7 * F(4, 7) + 2 * F(2, 3) == F(28, 3) == 14 * F(2, 3), "ex 11"); U = [12, 8, 14, 16]; dit([S for S in CHOIX if len(S) == 2 and sum(U[i] for i in S) >= 26] == [(0, 2), (0, 3), (2, 3)] and all(len({0, 2, 3} & set(S)) >= 2 for S in CHOIX if sum(U[i] for i in S) >= 26), "ex 12")
js = (V.parents[1] / "commun/essai-taille.js").read_text(encoding="utf8"); dit(all(str(w) in js for w in (OUVRIR, LIVRER, CAMIONS)), "données de l'essai interactif"); bilan()
