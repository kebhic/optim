"""Rejoue les codes du chapitre 6 et recalcule ses nombres.   python volumes/INT/code/controler_06.py"""
from fractions import Fraction as Fr
from itertools import product
from math import ceil, comb
import random, sys
from pathlib import Path
from scipy.optimize import linprog
from rejeu import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_06 import *
rejouer("06-temps-et-entiers.qmd")
def complets(d, C, pas=1): return [p for p in product(range(0, C + 1, pas), repeat=len(d)) if min(s := stocks(p, d)) >= 0 and s[-1] == 0]
dit(tard(DEM, 25) == ([10, 20, 25, 25], 0) and 10 * sum(stocks((10, 20, 25, 25))) == 100, "plan le plus tardif"); dit(stocks((10, 20, 15, 25))[-1] == -10, "au jour le jour, il manque 10")
random.seed(7); ok = 0
for _ in range(300):
    d = [random.randint(0, 9) for _ in range(4)]; C = random.randint(2, 7); L = complets(d, C); c = all(sum(d[:t + 1]) <= (t + 1) * C for t in range(4)); ok += bool(L) == c
    if L: p, r = tard(d, C); S = stocks(p, d); ok += p and tuple(p) in L and r == 0 and all(all(a <= b for a, b in zip(S, stocks(q, d))) for q in L) or 0
    else: ok += tard(d, C)[1] > 0
dit(ok == 600, "les deux théorèmes sur 300 demandes, contre tous les plans")
r = linprog([-4, -7], [[1, 1], [5, 9]], [6, 36]); eg(-r.fun, 28.5, "camions sans entiers"); dit(abs(r.x[0] - 4.5) + abs(r.x[1] - 1.5) < 1e-9 and len(PLANS) == 20 and max((4 * x + 7 * y, x, y) for x, y in PLANS) == (28, 0, 4), "camions"); dit([(x + y, 5 * x + 9 * y, 4 * x + 7 * y) for x, y in ((4, 1), (5, 1), (4, 2), (5, 2))] == [(5, 29, 23), (6, 34, 27), (6, 38, 30), (7, 43, 34)], "quatre arrondis")
ok = 0
for _ in range(300):
    g = [random.randint(1, 9) for _ in range(3)]; A = [[random.randint(0, 6) for _ in g] for _ in range(2)] + [[1, 1, 1]]; b = [random.randint(5, 40) for _ in A]; x = linprog([-v for v in g], A, b).x; e = [int(v + 1e-9) for v in x]; ok += all(sum(p * q for p, q in zip(a, e)) <= c for a, c in zip(A, b)) and sum(p * (v - w) for p, v, w in zip(g, x, e)) < sum(g)
dit(ok == 300, "arrondi vers le bas, 300 essais")
dit([cout(p) for p in (DEM, (40, 0, 40, 0), (10, 35, 0, 35))] == [2000, 1750, 1650] and stocks((40, 0, 40, 0)) == [30, 10, 35, 0] and stocks((10, 35, 0, 35)) == [0, 15, 0, 0], "trois plans"); dit(min(cout(p) for p in complets(DEM, 40, 5)) == 1650 and stocks((40, 40, 0, 0)) == [30, 50, 35, 0], "1 650 est le minimum, plans par 5 caisses"); dit(2 ** 52 > 4e15, "52 semaines")
val = lambda z: sum(p for p, a in zip(POINTS, z) if a); tient = lambda z: sum(c for c, a in zip(COUT, z) if a) <= BUDGET; Z = [z for z in product((0, 1), repeat=4) if tient(z)]
def lim(**f): i = {"A": 0, "B": 1, "C": 2, "D": 3}; r = linprog([-p for p in POINTS], [COUT], [BUDGET], bounds=[next(((v, v) for k, v in f.items() if i[k] == j), (0, 1)) for j in range(4)]); return round(-r.fun, 6)
dit((lim(), lim(D=0), lim(D=1), lim(D=1, C=0), lim(D=1, C=1)) == (84, 69, 83, 71, 80) and max(Z, key=val) == (1, 0, 1, 1), "l'arbre"); eg(19 / 40, .475, "rapport de B")
# exercices
dit(stocks((20, 15, 20, 25)) == [10, 5, 10, 0], "ex 2"); dit(max(3 * x + 2 * y for x in range(6) for y in range(6) if 2 * x + 2 * y <= 9) == 12, "ex 4"); d = (15, 30, 20, 40); dit(max(ceil(Fr(sum(d[:t + 1]), t + 1)) for t in range(4)) == 27 and tard(d, 25)[1] > 0 and tard(d, 27)[1] == 0 and tard(d, 26)[1] > 0, "ex 5"); dit(tard((5, 30, 10, 30), 20) == ([15, 20, 20, 20], 0) and stocks((15, 20, 20, 20), (5, 30, 10, 30)) == [10, 0, 10, 0], "ex 6")
dit(all(min((4 * F, 3, 4), (3 * F + 150, 2, 3), (2 * F + 750, 1, 2))[2] == (4 if F < 150 else 3 if F < 600 else 2) for F in range(1, 1000) if F not in (150, 600)), "ex 7"); dit(max(val(z) for z in Z if z[3] <= z[1]) == 71 and max((val(z), z) for z in Z if sum(z) <= 2) == (58, (0, 0, 1, 1)), "ex 8")
dit([max(4 * x + 7 * y for x, y in PLANS if y == k) for k in range(5)] == [24, 27, 26, 25, 28] and 1.8e13 < 5 ** 19 < 2e13, "ex 9"); ou = lambda x, y: any(x <= 10 + 30 * z and y <= 5 + 35 * (1 - z) for z in (0, 1)); dit(all(ou(x, y) == (x <= 10 or y <= 5) for x in range(41) for y in range(41)), "ex 10"); d = (10, 25, 25, 35); dit(tard(d, 25)[1] == 0 and stocks(tard(d, 25)[0], d)[:3] == [10, 10, 10], "ex 11")
ok = 0
for _ in range(500):
    B = random.randint(20, 60); C = [random.randint(1, B) for _ in range(6)]; G = [random.randint(1, 40) for _ in C]; I = sorted(range(6), key=lambda i: -G[i] / C[i]); b, R, s = B, 0, 0
    for i in I:
        if C[i] > b: s = G[i]; break
        b -= C[i]; R += G[i]
    ok += 2 * max(R, s) >= max(sum(g for g, a in zip(G, z) if a) for z in product((0, 1), repeat=6) if sum(c for c, a in zip(C, z) if a) <= B)
dit(ok == 500, "ex 12, 500 essais"); bilan()
