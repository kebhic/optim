"""Rejoue les codes du chapitre 4 et recalcule ses nombres.   python volumes/LIN/code/controler_04.py"""
import re, sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from rejeu import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_04 import *
rejouer("04-deux-phases.qmd"); R3 = [(a, "<", b) for a, b in zip(A, B)]; U, D = [0, 1, 0], [1, 1, 0]
noms, L, s = deux_phases(R3 + CONTRATS, G); t = (V / "chapitres/04-deux-phases.qmd").read_text(encoding="utf8")
dit(all(latex(noms, e, k < 3, p) in t for k, (e, p) in enumerate(zip(L, (("a1", "x2"), ("a2", "x1"), ("e1", "x3"), None)))), "les quatre tableaux du cours")
dit([lire(e) for e in L] == [(0, 0, 0), (0, 5, 0), (10, 5, 0), (10, 5, 20)] and [e[1][5][-1] for e in L] == [20, 10, 0, 0] and [-e[1][6][-1] for e in L] == [0, 45, 85, 205], "chemin, manque, gain"); q = lambda e, k: [round(float(r[-1] / r[noms.index(k)]), 1) for r in e[1][:5] if r[noms.index(k)] > 0]
dit(q(L[0], "x2") == [20, 23.3, 26.7, 5, 15] and q(L[1], "x1") == [30, 55, 65, 10] and q(L[2], "x3") == [20, 22.5, 55], "quotients")
def ext(c, lignes): # vérification par un autre solveur
    u = [(a, b) if s == "<" else ([-v for v in a], -b) for a, s, b in lignes if s != "="]; e = [(a, b) for a, s, b in lignes if s == "="]; r = linprog([-v for v in c], [a for a, _ in u] or None, [b for _, b in u] or None, [a for a, _ in e] or None, [b for _, b in e] or None); return round(-r.fun, 6) if r.status == 0 else r.status
def fin(lignes, c=G): n, E, s = deux_phases(lignes, c); return n, E, s, lire(E[-1], len(c)), dict(zip(n, E[-1][1][-2])), dict(zip(n, E[-1][1][-1]))
dit(ext(G, R3 + CONTRATS) == 205 and 6 * 40 - 5 - 30 == 205 and [L[-1][1][6][noms.index(k)] for k in ("e1", "e2", "e3", "s1", "s2")] == [-6, 0, 0, -1, -2], "205 et ses prix")
n, E, s, x, mq, g = fin(R3 + [(U, ">", 25)]); dit(s == "impossible" and E[-1][1][-2][-1] == 5 and x == (0, 20, 0) and [mq[k] for k in n] == [Fr(-1, 2), 0, Fr(-1, 2), Fr(-1, 2), 0, 0, -1] and ext(G, R3 + [(U, ">", 25)]) == 2, "25 lots : il manque 5")
n, E, s, x, mq, g = fin(R3 + [([1, 1, 1], "=", 32)]); dit([(lire(e), -e[1][-1][-1]) for e in E[1:]] == [((32, 0, 0), 128), ((24, 8, 0), 168), ((2, 8, 22), 212)] and ext(G, R3 + [([1, 1, 1], "=", 32)]) == 212, "exactement 32 lots")
dit([amende(M) for M in (Fr(1, 2), Fr(3, 2), 3, 1000)] == [(10, 0, 30, 5, 5), (5, 5, 25, 0, 5), (10, 5, 20, 0, 0), (10, 5, 20, 0, 0)] and [gain(amende(M)[:3]) for M in (Fr(1, 2), Fr(3, 2), 3)] == [220, 215, 205] and amende(Fr(199, 100))[4] == 5 and amende(Fr(201, 100))[4] == 0 and amende(Fr(99, 100))[3:] == (5, 5), "amendes et seuils 1 et 2"); dit(3.0 + 1e17 == 1e17, "3 + M = M")
# le théorème du seuil et celui de Farkas, sur des problèmes tirés au hasard
h = np.random.default_rng(4); nb = [0, 0, 0]
for _ in range(400):
    k = 3; P = [([int(v) for v in h.integers(1, 10, k)], "<", int(h.integers(20, 90))) for _ in range(3)]; Q = [([int(v) for v in h.integers(0, 4, k)], ">", int(h.integers(1, 14))) for _ in range(2)]; c = [int(v) for v in h.integers(1, 10, k)]; n, E, s = deux_phases(P + Q, c); w = E[-1][1][-2][-1]; z = dict(zip(n, E[-1][1][-1])); r = ext(c, P + Q)
    if s == "impossible":
        y = dict(zip(n, E[-1][1][-2])); y = [-y[v] for v in ("e1", "e2", "e3", "s1", "s2")]; T = [(a, b) for a, _, b in P] + [([-v for v in a], -b) for a, _, b in Q]; nb[0] += r == 2 and min(y) >= 0 and all(sum(u * a[j] for u, (a, _) in zip(y, T)) >= 0 for j in range(k)) and sum(u * b for u, (_, b) in zip(y, T)) == -w < 0
    else:
        M = max(-z["s1"], -z["s2"]) + Fr(1, 100); n2, E2, _ = deux_phases([(a + [0, 0], sg, b) for a, sg, b in P] + [(Q[0][0] + [1, 0], ">", Q[0][2]), (Q[1][0] + [0, 1], ">", Q[1][2])], c + [-M, -M]); X = lire(E2[-1], 5); nb[1] += abs(float(-E[-1][1][-1][-1]) - r) < 1e-5 and X[3] == X[4] == 0 and sum(u * v for u, v in zip(c, X)) == -E[-1][1][-1][-1]
    nb[2] += 1
dit(nb[0] + nb[1] == nb[2] and min(nb) > 40, f"Farkas {nb[0]} fois, seuil {nb[1]} fois, sur {nb[2]} problèmes")
# exercices
n, E, s, x, mq, g = fin([([1, 2], "<", 8), ([1, 0], "<", 4), ([1, 1], ">", 3)], [5, 4]); dit([(lire(e, 2), -e[1][-1][-1]) for e in E] == [((0, 0), 0), ((3, 0), 15), ((4, 0), 20), ((4, 2), 28)] and (g["e1"], g["e2"], E[-1][1][1][-1]) == (-2, -3, 3), "ex 2 et 3")
n, E, s, x, mq, g = fin([([1, 1], "<", 4), ([1, 0], ">", 3), ([0, 1], ">", 2)], [1, 1]); dit(s == "impossible" and x == (3, 1) and [mq[k] for k in n] == [0, 0, -1, -1, -1], "ex 4")
n, E, s, x, mq, g = fin(R3 + [(U, ">", 5)]); dit([(lire(e), -e[1][-1][-1]) for e in E] == [((0, 0, 0), 0), ((0, 5, 0), 45), ((0, 20, 0), 180), ((0, 10, 20), 210), ((5, 5, 25), 215)] and [g[k] for k in ("e1", "e2", "e3", "s1")] == [-2, -2, 0, -1] and ext(G, R3 + [(U, ">", 6)]) == 214, "ex 5")
Q = [([1, 0, 0], ">", 15), ([0, 0, 1], ">", 30)]; n, E, s, x, mq, g = fin(R3 + Q); T = lambda a, b: ext(G, [(A[0], "<", a), (A[1], "<", b), (A[2], "<", 80)] + Q); dit(s == "impossible" and x == (15, 0, 25) and [mq[k] for k in n] == [0, -2, 0, -1, 0, 0, -1, -1] and T(45, 70) == 2 and T(45, 75) == 240 and T(44.9, 75) == 2, "ex 6")
n, E, s, x, mq, g = fin(R3 + [([1, 1, 1], "=", 25)]); dit([(lire(e), -e[1][-1][-1]) for e in E[1:]] == [((25, 0, 0), 100), ((10, 15, 0), 175), ((0, 15, 10), 195)] and (g["x1"], g["e1"]) == (-2, -3), "ex 7")
n, E, s, x, mq, g = fin([([1, 1], "=", 4), ([2, 2], "=", 8), ([1, 0], "<", 3)], [3, 1]); dit(x == (3, 1) and E[-1][0][1] == "a2" and set(E[-1][1][1]) == {0} and g["e1"] == -2, "ex 8")
v = lambda M: ext([*G, -M], [([*a, 0], "<", b) for a, b in zip(A, B)] + [([0, 1, 0, 1], ">", 5)]); dit(all(abs(v(M) - max(220 - 5 * M, 215)) < 1e-6 for M in (0, .3, .8, 1, 1.4, 5)), "ex 9"); dit(all(sum(p * q for p, q in zip(a, (0, 15, 0))) <= b for a, b in zip(A, B)), "ex 10"); bilan()
