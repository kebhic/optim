"""Rejoue les codes du chapitre 7 et recalcule ses nombres.   python volumes/LIN/code/controler_07.py"""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from rejeu import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_07 import *
rejouer("07-sensibilite.qmd"); F = Fr
def lp(c=G, b=B, A=A): r = linprog([-float(v) for v in c], A, b); return round(-r.fun, 6), tuple(r.x.round(6) + 0)
dit(marges_gain(FINALE) == [(1, 2), (None, 1), (1, 2)] and marges_ressource(FINALE) == [(5, 30), (30, 10), (40, None)], "six intervalles")
e = 1e-3; g = lambda k, d: tuple(v + d * (i == k) for i, v in enumerate(G)); s = lambda k, d: tuple(v + d * (i == k) for i, v in enumerate(B)); P0 = (10, 0, 30)
dit(all(lp(g(k, d))[1] == P0 for k, d in ((0, -1 + e), (0, 2 - e), (1, 1 - e), (1, -8), (2, -1 + e), (2, 2 - e))) and all(lp(g(k, d))[1] != P0 for k, d in ((0, -1 - e), (0, 2 + e), (1, 1 + e), (2, -1 - e), (2, 2 + e))), "bornes des gains, autre solveur")
pr = lambda b: tuple(round(lp(b=tuple(v + 1e-3 * (i == k) for i, v in enumerate(b)))[0] * 1000 - lp(b=b)[0] * 1000, 2) for k in range(3)); dit(all(pr(s(k, d)) == (2, 2, 0) for k, d in ((0, -4.9), (0, 29.9), (1, -29.9), (1, 9.9), (2, -39.9), (2, 50))) and all(pr(s(k, d)) != (2, 2, 0) for k, d in ((0, -5.1), (0, 30.1), (1, -30.1), (1, 10.1), (2, -40.1))), "bornes des ressources, autre solveur")
dit(lp((2.9, 9, 6)) == (210, (0, 0, 35)) and lp((6.1, 9, 6)) == (244, (40, 0, 0)), "au-delà des bornes"); dit(sum(u * v for u, v in zip(G, (0, 10, 20))) == 210 == 6 * 35, "sous 3 : deux plans à égalité"); dit(lp(b=(55, 75, 80)) == (260, (35, 0, 20)) and lp(b=(70, 100, 80)) == (340, (40, 0, 30)), "règle des 100 %, exemples")
h = np.random.default_rng(7); ok = [0, 0, 0] # la règle, sur des problèmes au hasard
while ok[0] < 300:
    a = [[int(v) for v in r] for r in h.integers(1, 9, (3, 3))]; b = [int(v) for v in h.integers(20, 90, 3)]; c = [int(v) for v in h.integers(2, 12, 3)]; L = revise(a, b, c)[-1]; ba = L[0]
    if min(L[2]) <= 0 or any(r == 0 for j, r in enumerate(L[4]) if j not in ba): continue
    ok[0] += 1; w = [F(int(v)) for v in h.integers(1, 9, 3)]; w = [v / sum(w) for v in w]
    for m, kk, v0 in ((marges_ressource(ba, a, b, c), "b", b), (marges_gain(ba, a, b, c), "c", c)):
        q = [int(v) for v in h.integers(0, 2, 3)]; d = [w[k] * (1 if q[k] else -1) * (m[k][q[k]] if m[k][q[k]] is not None else 5) for k in range(3)]; k = {"A": a, "b": b, "c": c}; k[kk] = [u + v for u, v in zip(v0, d)]; ok[1 + (kk == "c")] += tient(ba, **k)
dit(ok == [300, 300, 300], "règle des 100 %, 600 tirages")
for x in (F(7, 4), F(9, 5), 2, F(5, 2), 3): assert tient(FINALE, A=((1, 2, 1), (1, 3, x), (1, 3, 1)))
dit(not any(tient(FINALE, A=((1, 2, 1), (1, 3, x), (1, 3, 1))) for x in (F(17, 10), F(31, 10))) and lp(A=((1, 2, 1), (1, 3, 1.8), (1, 3, 1))) == (235, (2.5, 0, 37.5)), "recette de la sauce"); dit(lp(A=((1, 2, 1), (1, 2.4, 2), (1, 3, 1)))[1][1] > 0 and lp(A=((1, 2, 1), (1, 2.6, 2), (1, 3, 1)))[1][1] == 0 and lp(A=((1, 1.4, 1), (1, 3, 2), (1, 3, 1)))[1][1] > 0 and lp(A=((1, 1.6, 1), (1, 3, 2), (1, 3, 1)))[1][1] == 0, "recette du concentré")
D = (35, 70, 80); dit([(etat(q, b=D)[2], marges_gain(q, b=D)[2], marges_ressource(q, b=D)[0]) for q in (FINALE, [2, 4, 5])] == [([2, 2, 0], (1, 2), (0, 35)), ([6, 0, 0], (F(3, 2), None), (35, 0))] and lp((4, 9, 4.8), D)[1] == (0, 0, 35) and lp((4, 9, 4.6), D)[1] == (0, 0, 35) and lp((4, 9, 4.4), D)[1] != (0, 0, 35) and lp((4, 9, 20), D)[1] == (0, 0, 35), "sommet dégénéré")
# exercices
dit(lp((5, 9, 6)) == (230, P0) and lp((4, 9, 7)) == (250, P0) and lp((4, 9.5, 6)) == (220, P0) and lp(b=(50, 70, 80)) == (240, (30, 0, 20)), "ex 1"); q = dict(A=((1, 2), (3, 14)), b=(40, 168), c=(300, 800)); dit(marges_gain([0, 1], **q)[0] == (F(900, 7), 100) and marges_ressource([0, 1], **q)[0] == (16, 16) and lp((300, 800), (60, 168), ((1, 2), (3, 14)))[0] == 13200 + 3600, "ex 2 et 3")
q = dict(A=((1, 2, 1), (1, 3, 2), (1, 3, 1), (0, -1, 0), (-1, -1, 0)), b=(40, 70, 80, -5, -15)); dit(marges_ressource([0, 1, 2, 4, 5], **q)[0] == (20, F(5, 2)) and etat([0, 1, 2, 4, 5], **q)[2][0] == 6, "ex 5"); dit(lp((4.5, 9, 6.5)) == (240, P0) and lp((3.5, 9, 7))[0] == 245 and lp((3.5, 9, 7.5)) == (262.5, (0, 0, 35)), "ex 6")
dit(lp(b=(50, 55, 80)) == (210, (45, 0, 5)) and not tient(FINALE, b=(37, 76, 80)) and etat(FINALE, b=(37, 76, 80))[1][0] == -2, "ex 7"); dit(lp((4.4, 9.9, 6.6)) == (242, P0) and lp(b=(44, 77, 88)) == (242, (11, 0, 33)), "ex 8"); dit(lp((7, 9, 6)) == (280, (40, 0, 0)) and etat(FINALE, c=(7, 9, 6))[3] == [0, -4, 0, -8, 1, 0] and marges_gain([0, 4, 5], c=(7, 9, 6))[0] == (1, None), "ex 9")
R = lambda x: ((x, 2, 1), (1, 3, 2), (1, 3, 1)); dit(all(tient(FINALE, A=R(x)) for x in (F(2, 3), F(9, 10), 1, 5, 50)) and not tient(FINALE, A=R(F(66, 100))) and lp(A=R(.9)) == (222.5, (12.5, 0, 28.75)), "ex 10"); dit(inverse(((1, 0, 0), (2, 1, 0), (1, 0, 1))) == [[1, 0, 0], [-2, 1, 0], [-1, 0, 1]], "ex 11"); dit([lp((v, 9, 6))[0] for v in (2, 5, 8)] == [210, 230, 320], "ex 12"); bilan()
