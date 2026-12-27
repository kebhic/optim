"""Rejoue les codes du chapitre 7 et recalcule ses nombres.   python volumes/ENT/code/controler_07.py"""
import random, re, sys
from fractions import Fraction as F
from math import ceil
from pathlib import Path
from rejeu import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_07 import *
import numpy as np
from scipy.optimize import linprog
rejouer("07-couvrir.qmd"); lire = lambda f: (V / f).read_text(encoding="utf8"); q = lire("chapitres/07-couvrir.qmd"); s = lire("exercices/07-enonces.qmd"); x_ = lire("exercices/_07-enonces.qmd"); c_ = lire("exercices/07-corriges.qmd")
def tab(t_, tete):
    L = t_[t_.index("| " + tete):].split("\n\n")[0].split("\n")[2:]; return [[c.replace("**", "").replace("−", "-").strip() for c in x.strip("| ").split("|")] for x in L]
H = lambda d: sum(F(1, k) for k in range(1, d + 1)); mat = lambda a, n: np.array([[int(k in g) for g in a] for k in range(1, n + 1)]); nombres = lambda v: tuple(map(int, re.findall(r"\d+", v)))
def lp(a=SERT, c=COUT, n=6, plus=None, b=2):
    A = mat(a, n); A = np.vstack([A, plus]) if plus is not None else A; r = linprog(c, -A, -np.array([1] * n + ([b] if plus is not None else [])), bounds=(0, None)); return r.fun, r.x, -r.ineqlin.marginals
prs = lambda y, a=SERT: [sum(y[k - 1] for k in g) for g in a]
dit([(nombres(r[1].replace("Q", "")), int(r[2])) for r in tab(q, "Site | Quartiers")] == list(zip(SERT, COUT)) and [nombres(v) for v in tab(s, "Site | S1")[0][1:]] == SERT and list(map(int, tab(s, "Site | S1")[1][1:])) == COUT, "données")
dit(couvrir() == (8, (0, 3, 5)) and sum(cout(S) == 8 and len(servis(S)) == 6 for S in groupes(6)) == 1 and partitionner() == [(10, (1, 2))], "couvrir 8, partitionner 10, choix uniques"); dit(max((cout(S), S) for S in groupes(6) if sum(len(SERT[j]) for j in S) == len(servis(S))) == (10, (1, 2)), "choix sans conflit : 10")
dit(all(4 in SERT[j] for j in range(6) if 6 in SERT[j]) and {3, 6} <= set(SERT[0]) | set(SERT[3]) and COUT[0] + COUT[3] <= COUT[1] and set(SERT[5]) == set(SERT[2]) - {5} and COUT[5] < COUT[2], "simplifications")
def table_glouton():
    R, E, T = set(range(1, 7)), [], [[] for _ in SERT]
    for j, _, _ in glouton():
        for i in range(6): n = len(R & set(SERT[i])); T[i].append("ouvert" if i in E else f"{COUT[i]}/{n}" if n else "–")
        E.append(j); R -= set(SERT[j])
    return T
dit([r[1:] for r in tab(q, "Site | Étape")] == table_glouton() and [j for j, _, _ in glouton()] == [0, 2, 3] and H(3) == F(11, 6), "règle gloutonne et H(3)")
z, x, y = lp(); dit(abs(z - 7.5) < 1e-9 and sum(PRIX) == F(15, 2) and [(re.split(" = ", r[1])[1], int(r[2])) for r in tab(q, "Site | Somme")] == [(fr(v), k) for v, k in zip(prs(PRIX), COUT)] and all(v <= k for v, k in zip(prs(PRIX), COUT)), "limite 7,5 et prix"); X = [F(1, 2), 0, 0, 1, F(1, 2), F(1, 2)]; dit(sum(a * b for a, b in zip(X, COUT)) == F(15, 2) and all(sum(X[j] for j in range(6) if k in SERT[j]) >= 1 for k in range(1, 7)), "solution de la relaxation")
co = [1, 1, 1, 0, 1, 1]; dit(all(sum(co[j] for j in S) >= 2 for S in groupes(6) if len(servis(S)) == 6) and sum(a * b for a, b in zip(co, X)) == F(3, 2) and abs(lp(plus=co)[0] - 8) < 1e-9 and [int(bool({1, 2, 3} & set(g))) for g in SERT] == [1, 1, 1, 1, 1, 1][:3] + [0, 1, 1], "coupe : 7,5 puis 8")
B = [(int(r[0]), tuple(k - 1 for k in nombres(r[1])), int(r[2])) for r in tab(q, "Budget | Sites")]; dit(all(budget(b)[0] == n == len(servis(S)) and cout(S) == b for b, S, n in B) and [min(b for b in range(12) if budget(b)[0] >= n) for n in (3, 4, 5, 6)] == [2, 4, 5, 8], "budget")
for g, k, l_, m in (((1, 6), 4, "7,33", 8), ((2, 5), 2, "7,5", 8), ((3, 4), 1, "7", 7)): dit(fr(round(lp(SERT + [g], COUT + [k])[0], 9)) == l_ and couvrir(SERT + [g], COUT + [k])[0] == m and (prs(PRIX, [g])[0] <= k) == (l_ == "7,5"), f"nouveau site {g}")
ob = re.search(r"limite ([\d.]+)  minimum (\d+)  règle (\d+)\nplus grand site : (\d+)", q); L, M, G, D = float(ob[1]), *map(int, ob.groups()[1:]); dit(f"de {M - ceil(L)} sous le minimum" in q and f"coûte {round(100 * (G / M - 1))} % de trop" in q and f"H({D})\\approx{float(H(D)):.2f}".replace(".", "{,}") in q and L <= M <= G <= H(D) * M, "grande ville")
ok = dict(garantie=1, prix=1, simplifier=1, groupe=1, colonne=1, partition=1); N = 200
for z_ in range(N):
    r = random.Random(z_); n = r.randint(3, 6); m = r.randint(4, 7); a = [tuple(sorted(r.sample(range(1, n + 1), r.randint(1, min(4, n))))) for _ in range(m)]; a.append(tuple(sorted(set(range(1, n + 1)) - {k for g in a for k in g}) or (1,))); c = [r.randint(1, 9) for _ in a]; W = couvrir(a, c, n)[0]; d = max(map(len, a)); z, x, y = lp(a, c, n)
    ok["garantie"] &= sum(c[j] for j, _, _ in glouton(a, c, n)) <= H(d) * W; ok["prix"] &= sum(y) <= W + 1e-7 and abs(sum(y) - z) < 1e-7; P = partitionner(a, c, n); ok["partition"] &= not P or P[0][0] >= W
    for i in range(len(a)):
        A = a[:i] + a[i + 1:]; C = c[:i] + c[i + 1:]
        if any(set(a[i]) <= servis(S, A) and cout(S, C) <= c[i] for S in groupes(len(A))): ok["simplifier"] &= couvrir(A, C, n)[0] == W
    for i in range(1, n + 1):
        for k in range(1, n + 1):
            if i != k and all(k in g for g in a if i in g): f = lambda g: tuple(v - (v > k) for v in g if v != k); ok["simplifier"] &= min(cout(S, c) for S in groupes(len(a)) if len(servis(S, a) - {k}) == n - 1) == W
    T = set(r.sample(range(1, n + 1), min(n, 3)))
    if not any(T <= set(g) for g in a): ok["groupe"] &= all(sum(bool(T & set(a[j])) for j in S) >= 2 for S in groupes(len(a)) if len(servis(S, a)) == n)
    g = tuple(sorted(r.sample(range(1, n + 1), 2))); k = ceil(sum(y[v - 1] for v in g) - 1e-9); ok["colonne"] &= abs(lp(a + [g], c + [k], n)[0] - z) < 1e-7
for a, v in ok.items(): dit(bool(v), f"résultat « {a} » sur {N} cas au hasard")
# exercices
a, c = [(1, 2), (2, 3), (3, 4), (1, 4)], [3, 2, 3, 3]; dit(partitionner(a, c, 4) == [(5, (1, 3)), (6, (0, 2))] and couvrir(a, c, 4) == (5, (1, 3)), "ex 1"); a, c = [(1, 2, 3), (1, 2), (3, 4)], [5, 4, 4]; dit([j for j, _, _ in glouton(a, c, 4)] == [0, 2] and couvrir(a, c, 4) == (8, (1, 2)), "ex 2")
dit(prs([1, 1, 1, 0, 1, 3]) == [2, 4, 3, 4, 2, 2] and prs([2, 1, 1, 0, 1, 3])[2] == 4 and prs([2, 1, 1, 0, 1, 3])[5] == 3, "ex 3"); c = COUT[:5] + [3]; dit(couvrir(c=c)[0] == 9 and [S for S in groupes(6) if len(servis(S)) == 6 and cout(S, c) == 9] == [(0, 2, 3), (0, 3, 4), (0, 3, 5)] and [j for j, _, _ in glouton(c=c)] == [0, 2, 3], "ex 4")
t5 = [r[1:] for r in tab(x_, "Site | A")]; a, c = [nombres(v) for v in t5[0]], list(map(int, t5[1])); dit(couvrir(a, c, 5)[0] == 10 == cout((0, 1, 3), c) and len(servis((0, 1, 3), a)) == 5 and partitionner(a, c, 5) == [(10, (3, 4, 5))], "ex 5")
t6 = tab(x_, "Rotation | Vols"); a, c = [nombres(r[1]) for r in t6], [int(r[2]) for r in t6]; dit(partitionner(a, c, 5) == [(11, (3, 4)), (15, (0, 1, 2))] and couvrir(a, c, 5) == (10, (5, 6)) and set(a[5]) & set(a[6]) == {4}, "ex 6"); a = [(1, 2), (2, 3), (3, 4), (4, 5), (1, 5)]; dit(abs(lp(a, [1] * 5, 5)[0] - 2.5) < 1e-9 and couvrir(a, [1] * 5, 5)[0] == 3 == couvrir([a[0], a[2], a[4]], [1] * 3, 5)[0], "ex 7")
w = [5, 3, 4, 2, 6, 8]; dit(prs(w) == [9, 14, 14, 16, 9, 8] and budget(6, w=w)[0] == 24 == sum(w[k - 1] for k in servis((3, 5))) and sum(w[k - 1] for k in servis((0, 2))) == 20 and budget(4, w=w) == (16, -4, (3,)) and sum(w[k - 1] for k in servis((0, 5))) == 14, "ex 8")
dit(min((cout(S), S) for S in groupes(6) if all(sum(k in SERT[j] for j in S) >= 2 for k in range(1, 7))) == (18, (0, 1, 2, 3, 5)), "ex 9"); a = [(1, 2, 3), (1,), (2,), (3,)]; dit([j for j, _, _ in glouton(a, [7, 2, 3, 6], 3)] == [1, 2, 3] and couvrir(a, [7, 2, 3, 6], 3)[0] == 7, "ex 10")
for n in range(2, 9): a = [tuple(range(1, n + 1))] + [(k,) for k in range(1, n + 1)]; c = [1 + F(1, 1000)] + [F(1, n - k + 1) for k in range(1, n + 1)]; dit(sum(p[2] for p in glouton(a, c, n)) == H(n), f"ex 10, n = {n}")
y = [-1, 3, 4, -5, 1, 8]; dit(prs(y) == COUT and sum(y) == 10, "ex 11"); fa = [(i, j) for i in range(3) for j in range(4) if 4 * i + 3 * j <= 10]; dit(max(F(i, 2) + F(j, 3) for i, j in fa) == F(7, 6) == F(1, 2) + F(2, 3) and max(F(i, 2) + F(j, 4) for i, j in fa) == 1 and 4 * F(1, 2) + 8 * F(1, 4) == 4, "ex 12")
js = (V.parents[1] / "commun/essai-couvrir.js").read_text(encoding="utf8"); dit(str(COUT) in js and str([list(g) for g in SERT]) in js, "données de l'essai interactif"); bilan()
