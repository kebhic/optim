"""Rejoue les codes du chapitre 5 et recalcule ses nombres.   python volumes/INT/code/controler_05.py"""
from fractions import Fraction as Fr
import random, sys
from pathlib import Path
from scipy.optimize import linprog
from rejeu import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_05 import gain
rejouer("05-hasard-ou-certitude.qmd")
T = [Fr(1, 3)] * 3; D = (2, 6, 10); X = lambda y: min(Fr(40) - 2 * y, Fr(168 - 14 * y, 3)); E = lambda y, D=D, P=T, h=gain: sum(p * h(X(y), y, d) for d, p in zip(D, P))
def quatre(D, P):
    """Plan du comptable, meilleur en moyenne, information parfaite, gain annoncé : par programmes linéaires."""
    P = [float(p) for p in P]; f = lambda D, P: (lambda r: (-r.fun, r.x))(linprog([-300, 0] + [-800 * p for p in P], [[1, 2] + [0] * len(D), [3, 14] + [0] * len(D)] + [[0, -1] + [i == j for j in range(len(D))] for i in range(len(D))], [40, 168] + [0] * len(D), bounds=[(0, None)] * 2 + [(0, d) for d in D]))
    m = sum(p * d for p, d in zip(P, D)); a, z = f([m], [1.]); return sum(p * gain(z[0], z[1], d) for p, d in zip(P, D)), f(D, P)[0], sum(p * f([d], [1.])[0] for p, d in zip(P, D)), a
dit([gain(28, 6, d) for d in D] == [10000, 13200, 13200] and [gain(36, 2, d) for d in D] == [12400] * 3, "gains par scénario"); dit([round(E(y)) for y in range(7)] == [12000, 12200, 12400, 12333, 12267, 12200, 12133], "tableau des gains moyens"); dit(round(Fr(1600, 3) - 600) == -67, "effet d'une caisse")
Q = quatre(D, T); dit([round(v) for v in Q] == [12133, 12400, 12933, 13200] and round(Q[2] - Q[1]) == 533 and round(Q[1] - Q[0]) == 267, "quatre gains"); random.seed(6); ok = 0
for _ in range(300):
    k = random.randint(2, 5); d = [random.randint(0, 14) for _ in range(k)]; w = [random.random() for _ in d]; p = [v / sum(w) for v in w]; q = quatre(d, p); ok += all(a <= b + 1e-6 for a, b in zip(q, q[1:]))
    P = [sum(b for a, b in zip(d, p) if a >= y) for y in range(1, 13)]; y = sum(1 for v in P[:6] if v > .75); ok += abs(float(E(y, d, p)) - q[1]) < 1e-6
dit(ok == 600, "théorèmes de l'ordre et de la règle, 300 lois"); dit(100 + 2 == 102 and 2 + 200 == 202, "taille avec 100 scénarios")
P5 = [Fr(1, 5), Fr(2, 5), Fr(2, 5)]; dit(E(6, D, P5) == 12560 == max(E(y, D, P5) for y in range(13)), "un jour sur cinq"); B = [12400, 13200, 13200]; reg = lambda y: [b - gain(X(y), y, d) for b, d in zip(B, D)]; dit([reg(y) for y in (2, 3, 6)] == [[0, 800, 800], [600, 600, 600], [2400, 0, 0]] and min(range(13), key=lambda y: max(reg(y))) == 3 and max(range(13), key=lambda y: min(gain(X(y), y, d) for d in D)) == 2, "pire cas et regret"); dit(E(6, (6, 7, 8)) == 13200, "petite incertitude")
f = lambda y: max(float(b - gain(min(40 - 2 * y, (168 - 14 * y) / 3), y, d)) for b, d in zip(B, D)); dit(min(f(k / 100) for k in range(1201)) >= 600 - 1e-6, "regret, plans fractionnaires aussi")
# exercices
dit(round(4 * .5 + 8 * .3 + 12 * .2, 9) == 6.8 and 4 * .5 + 8 * .5 == 6, "ex 2"); dit([gain(32, 4, d) for d in D] == [11200, 12800, 12800], "ex 3"); dit(round(Q[2] - 400) == 12533 and round(Q[2] - 600) == 12333, "ex 4")
d6 = range(1, 7); G = {y: E(y, d6, [Fr(1, 6)] * 6) for y in range(13)}; dit(max(G, key=G.get) == 2 and round(G[2]) == 12267, "ex 5"); h = lambda x, y, d: gain(x, y, d) + 300 * max(y - d, 0); G = {y: E(y, h=h) for y in range(13)}; dit(max(G, key=G.get) == 6 and round(G[6]) == 12533 and h(28, 6, 2) == 11200, "ex 6")
q = quatre((3, 8), (.4, .6)); dit([round(v) for v in q] == [12240, 12600, 12960, 13200] and max(range(13), key=lambda y: E(y, (3, 8), (Fr(2, 5), Fr(3, 5)))) == 3, "ex 7")
C = {"A": (30, 60, 90), "B": (50, 55, 60), "C": (20, 70, 80)}; M = [max(v[i] for v in C.values()) for i in range(3)]; dit([sum(v) / 3 for v in C.values()][:2] == [60, 55] and {k: max(m - a for m, a in zip(M, v)) for k, v in C.items()} == {"A": 20, "B": 30, "C": 30} and max(C, key=lambda k: min(C[k])) == "B", "ex 8")
v2 = (12400 + 2 * max(E(y, (6, 10), [Fr(1, 2)] * 2) for y in range(13))) / 3 - 12400; v10 = (13200 + 2 * max(E(y, (2, 6), [Fr(1, 2)] * 2) for y in range(13))) / 3 - 12400; dit(round(v2) == 533 and round(v10) == 267, "ex 9"); h = lambda x, y, d: 150 * x + 800 * min(y, d); dit(max(range(13), key=lambda y: E(y, h=h)) == 6, "ex 10"); dit(Fr(4, 3) == sum(max(6 - d, 0) for d in D) / Fr(3), "ex 11")
Z = [gain(28, 6, d) - 12400 for d in D]; m = Fr(sum(Z), 3); v = Fr(sum(z * z for z in Z), 3) - m * m; dit(Z == [-2400, 800, 800] and m == Fr(-800, 3) and v == Fr(20480000, 9) and 4 * v / m ** 2 == 128, "ex 12"); bilan()
