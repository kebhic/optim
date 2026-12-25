"""Rejoue les codes du chapitre 6 et recalcule ses nombres.   python volumes/LIN/code/controler_06.py"""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from rejeu import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_06 import *
rejouer("06-dualite.qmd"); R3 = [(list(a), b) for a, b in zip(A, B)]
def lp(c, L, lib=None): r = linprog([-v for v in c], [a for a, _ in L], [b for _, b in L], bounds=lib); return (round(-r.fun, 6), tuple(r.x.round(6) + 0)) if r.status == 0 else r.status
def du(c, L): r = linprog([b for _, b in L], [[-v for v in k] for k in zip(*[a for a, _ in L])], [-v for v in c]); return round(r.fun, 6) if r.status == 0 else r.status
dit([(accepte(y), cout(y)) for y in ((0, 3, 0), (6, 0, 0), (1, 3, 0), (2, 2, 0))] == [(False, 210), (True, 240), (True, 250), (True, 220)] and vaut((0, 3, 0)) == (3, 9, 6), "les offres du cours"); dit(lp(G, R3) == (220, (10, 0, 30)) and du(G, R3) == 220, "dualité forte")
dit(set(offres()) == {(0, 0, 6), (0, 2, 2), (0, 4, 0), (2, 2, 0), (6, 0, 0)} and all(abs(lp(G, [(A[0], u), (A[1], v), (A[2], 80)])[0] - float(valeur((u, v, 80)))) < 1e-5 for u in range(0, 101, 5) for v in range(0, 101, 5)), "gain = offre la moins chère, 441 quantités")
dit(all(valeur((u, 70, 80)) == min(6 * u, 140 + 2 * u, 280) for u in range(120)) and all(valeur((40, h, 80)) == min(4 * h, 80 + 2 * h, 240) for h in range(120)) and valeur((140, 70, 80)) - 220 == 60 and valeur((45, 70, 80)) == 230, "les deux courbes")
h = np.random.default_rng(6); S = {}
for _ in range(500): # les quatre cas, et rien d'autre
    m, n = h.integers(1, 4, 2); L = [([int(v) for v in r], int(b)) for r, b in zip(h.integers(-3, 4, (m, n)), h.integers(-6, 9, m))]; c = [int(v) for v in h.integers(-3, 5, n)]; p, d = lp(c, L), du(c, L); k = ("opt" if isinstance(p, tuple) else p, "opt" if isinstance(d, float) else d); S[k] = S.get(k, 0) + 1
    if k == ("opt", "opt") and abs(p[0] - d) > 1e-5: S["faux"] = 1
print("cas", S); dit(set(S) <= {("opt", "opt"), (3, 2), (2, 3), (2, 2), (3, 4), (4, 3), (4, 2), (2, 4)} and S[("opt", "opt")] > 50 and "faux" not in S, "quatre cas sur 500 problèmes")
dit(lp([1, 1], [([1, -1], -1), ([-1, 1], -1)]) == 2 and du([1, 1], [([1, -1], -1), ([-1, 1], -1)]) == 2 and lp([1], [([-1], 1)]) == 3 and lp([1], [([1], -1)]) == 2, "exemples des quatre cas")
dit(all(b - sum(p * q for p, q in zip(a, (0, 20, 0))) == e for a, b, e in zip(A, B, (0, 10, 20))) and vaut((4.5, 0, 0)) == (4.5, 9, 4.5), "20 lots de concentré")
Z = [ajoute(*a) for a in (([0, -1, 0], -5), ([0, 0, 1], 24), ([-1, -1, 0], -15))]; plan6 = lambda e: tuple(next((e[0][i][-1] for i, k in enumerate(e[1]) if k == j), 0) for j in range(3))
Q = [dual_simplexe(*z)[0] for z in Z]; dit([(len(q) - 1, plan6(q[-1]), -q[-1][0][-1][-1]) for q in Q] == [(1, (5, 5, 25), 215), (1, (4, 6, 24), 214), (1, (15, 0, 25), 210)] and lp(G, R3 + [([0, -1, 0], -5)])[0] == 215 and lp(G, R3 + [([0, 0, 1], 24)])[0] == 214 and lp(G, R3 + [([-1, -1, 0], -15)])[0] == 210, "simplexe dual, trois contraintes")
ok = nn = 0 # le simplexe dual contre un autre solveur
for _ in range(300):
    a = [int(v) for v in h.integers(-3, 4, 3)]; b = int(h.integers(-30, 60)); q, s = dual_simplexe(*ajoute(a, b)); p = lp(G, R3 + [(a, b)]); nn += len(q) > 1; ok += (s == "impossible" and p == 2) or (s == "optimal" and abs(p[0] - float(-q[-1][0][-1][-1])) < 1e-4)
dit(ok == 300 and nn > 80, f"300 contraintes tardives, dont {nn} qui changent le plan")
# exercices
dit(lp([300, 800], [([1, 2], 40), ([3, 14], 168)])[0] == 13200 == 40 * 225 + 168 * 25 and lp([3, 2], [([1, 1], 4), ([1, 0], 3)]) == (11, (3, 1)), "ex 1 et 2"); dit([(accepte(y), cout(y)) for y in ((3, 1.5, 0), (2, 1.5, .5), (0, 2, 2))] == [(True, 225), (False, 225), (True, 300)] and vaut((2, 1.5, .5)) == (4, 10, 5.5) and vaut((3, 1.5, 0)) == (4.5, 10.5, 6), "ex 3")
dit(lp([2, 5], [([1, 1], 10), ([-1, -1], -10), ([-1, 1], -2)], [(0, None), (None, None)]) == (32, (6, 4)) and 10 * 3.5 - 2 * 1.5 == 32, "ex 4"); y = (6, 0, 0, -1, -2); dit((y[0] + y[4], 2 * y[0] + y[3] + y[4], y[0]) == (4, 9, 6) and 240 - 5 - 30 == 205, "ex 5"); dit(vaut((0, 3, 0)) == (3, 9, 6) and lp((3, 9, 6), R3)[0] == 210, "ex 6"); dit(du([1, 1], [([-1, 1], 2), ([1, -2], 4)]) in (2, 4), "ex 7")
v = lambda p: max((valeur((u, 70, 80)) - Fr(p) * (u - 40), u) for u in range(120)); dit(v(Fr(3, 2)) == (235, 70) and v(3) == (225, 35) and valeur((100, 70, 80)) - 220 == 60, "ex 8")
T, bs, _ = Q[2][-1]; dit(T[-1] == [0, -1, 0, -6, 0, 0, -2, -210], "ex 9, gains nets"); T = [r[:-1] + [0, r[-1]] for r in T[:-1]] + [[0, -1, 0, 0, 0, 0, 0, 1, -5]] + [T[-1][:-1] + [0, T[-1][-1]]]; q, s = dual_simplexe(T, bs + [7]); dit(len(q) == 2 and plan6(q[-1]) == (10, 5, 20) and -q[-1][0][-1][-1] == 205, "ex 9, second pas")
T = [r[:] for r in FIN]; [r.__setitem__(-1, w) for r, w in zip(T, (-10, 40, 50, -200))]; q, s = dual_simplexe(T, BFIN); dit(len(q) == 2 and plan6(q[-1]) == (0, 0, 30) and q[-1][0][-1] == [-2, -3, 0, -6, 0, 0, -180] and [r[-1] for r in q[-1][0][:3]] == [10, 30, 50], "ex 10"); dit([valeur((u, 70, 80)) for u in (20, 40, 60)] == [120, 220, 260], "ex 11"); bilan()
