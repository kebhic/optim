"""Rejoue les codes du chapitre 2 et recalcule ses nombres.   python volumes/LIN/code/controler_02.py"""
import random, sys
from fractions import Fraction as Fr
from math import comb
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from rejeu import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_02 import *
rejouer("02-polyedres-et-sommets.qmd")
ec = lambda x, b=B: tuple(q - sum(a * v for a, v in zip(r, x)) for q, r in zip(b, A)); ok = lambda x, b=B: min(*x, *ec(x, b)) >= 0; plus = lambda x, d, t: tuple(a + t * k for a, k in zip(x, d))
dit(sum(ok((a, b, c)) for a in range(41) for b in range(21) for c in range(36)) == 6266, "6 266 plans entiers"); S = sommets(); dit(sorted((s, gain(s)) for s in S) == [((0, 0, 0), 0), ((0, 0, 35), 210), ((0, 10, 20), 210), ((0, 20, 0), 180), ((10, 0, 30), 220), ((40, 0, 0), 160)], "six sommets")
faces = {k: [s for s in S if (*s, *ec(s))[k] == 0] for k in range(6)}; dit(sorted(len(f) for f in faces.values()) == [0, 3, 3, 4, 4, 4] and not faces[5], "cinq faces ; la mise en boîte n'en a pas"); dit(sum(len([k for k in range(6) if (*s, *ec(s))[k] == 0 == (*u, *ec(u))[k]]) == 2 for s, u in combinations(S, 2)) == 9, "neuf arêtes")
L = dict(choix()); dit([v for v in L[(0, 2, 5)]] == [10, 0, 30, 0, 0, 40] and L[(0, 3, 5)][0] == 70 and L[(0, 3, 5)][3] == -30 and L[(0, 2, 4)] is None and L[(0, 1, 3)] is None, "trois choix")
p = (10, 5, 20); q = plus(p, (-1, 0, 1), 5); r_ = plus(q, (1, -1, 1), 5); dit(ec(p) == (0, 5, 35) and gain(p) == 205 and q == (5, 5, 25) and ec(q)[1] == 0 and gain(q) == 215 and r_ == (10, 0, 30) and not ok(plus(p, (-1, 0, 1), 5.01)), "la marche"); dit(all(ok(x) for x in ((9, 5, 21), (11, 5, 19))), "milieu de deux plans")
w = [(Fr(1, 6), (40, 0, 0)), (Fr(1, 3), (10, 0, 30)), (Fr(1, 2), (0, 10, 20))]; dit(tuple(sum(a * s[j] for a, s in w) for j in range(3)) == p and sum(a for a, _ in w) == 1 and sum(a * gain(s) for a, s in w) == 205, "mélange de sommets")
D = sommets((40, 60, 80)); dit(len(D) == 5 and len(D[(0, 20, 0)]) == 4, "60 heures : cinq sommets, quatre bases"); D = sommets((40, Fr(603, 10), 80)); dit(all(len(v) == 1 for v in D.values()), "60,3 heures : plus de dégénérescence")
dit((comb(6, 3), comb(20, 10), comb(100, 50) // 10**27) == (20, 184756, 100) and round(comb(50, 20) / 1e12) == 47 and 1.4 < comb(50, 20) / 1e6 / 3.156e7 < 1.6 and 3e15 < comb(100, 50) / 1e6 / 3.156e7 < 3.3e15, "tableau des choix")
# théorème fondamental et équivalence, sur des problèmes tirés au hasard
random.seed(2); bon = eq = 0
for _ in range(300):
    M = np.array([[random.randint(1, 5) for _ in range(4)] for _ in range(3)], float); b = np.array([random.randint(10, 60) for _ in range(3)], float); c = np.array([random.randint(-2, 9) for _ in range(4)], float); T = np.hstack([M, np.eye(3)]); g = []
    for J in combinations(range(7), 3):
        if abs(np.linalg.det(T[:, J])) > 1e-9:
            x = np.zeros(7); x[list(J)] = np.linalg.solve(T[:, J], b)
            if x.min() > -1e-9: g.append(c @ x[:4])
    bon += abs(max(g) + linprog(-c, M, b).fun) < 1e-6
dit(bon == 300, "théorème fondamental, 300 problèmes")
# exercices
dit([ec(x) for x in ((0, 0, 35), (20, 0, 20), (0, 10, 20), (0, 0, 20))] == [(5, 0, 45), (0, 10, 40), (0, 0, 30), (20, 30, 60)] and all(ok(x) for x in ((19, 0, 21), (21, 0, 19), (0, 0, 19), (0, 0, 21))), "ex 1")
R = {}
for J in combinations(range(4), 2): T = np.array([[1, 2, 1, 0], [3, 14, 0, 1]], float); x = np.zeros(4); x[list(J)] = np.linalg.solve(T[:, J], [40, 168]); R[J] = tuple(x.round(6))
dit(set(R.values()) == {(0, 0, 40, 168), (0, 20, 0, -112), (0, 12, 16, 0), (40, 0, 0, 48), (56, 0, -16, 0), (28, 6, 0, 0)}, "ex 2"); dit(gain((25, 0, 15)) == 190 and gain((0, 15, 10)) == 195, "ex 4"); dit(ec((8, 6, 20)) == (0, 4, 34) and gain((8, 6, 20)) == 206 and gain((4, 6, 24)) == 214 and ec((4, 6, 24))[:2] == (0, 0), "ex 5")
g10 = lambda x: 4 * x[0] + 10 * x[1] + 6 * x[2]; dit(sorted(map(g10, S)) == [0, 160, 200, 210, 220, 220] and all(ok((10 - k, k, 30 - k)) and g10((10 - k, k, 30 - k)) == 220 for k in range(11)), "ex 6"); r = linprog([-1, 2], [[1, -1]], [2]); dit(linprog([-1, -1], [[1, -1]], [2]).status == 3 and abs(r.fun + 2) < 1e-9 and r.x.round(6).tolist() == [2, 0], "ex 7")
D = sommets((40, 70, 60)); dit(set(D) == set(S) and len(D[(0, 20, 0)]) > 1 and ec((0, 20, 0), (40, 70, 60)) == (0, 10, 0), "ex 8"); dit(comb(15, 5) == 3003, "ex 9"); h = lambda x: x[0] + 5 * x[1] + 3 * x[2] - 110; dit([h(s) for s in ((0, 10, 20), (0, 0, 0), (40, 0, 0), (0, 20, 0), (0, 0, 35), (10, 0, 30))] == [0, -110, -70, -10, -5, -10], "ex 11"); bilan()
