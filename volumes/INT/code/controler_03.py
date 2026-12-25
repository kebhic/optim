"""Rejoue les codes du chapitre 3 et recalcule ses nombres.   python volumes/INT/code/controler_03.py"""
from fractions import Fraction as Fr
from itertools import combinations, product
import random, sys
from pathlib import Path
from scipy.optimize import linprog
from rejeu import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_03 import *
rejouer("03-variables-objectif-contraintes.qmd")
def flux(prod, lo, hi, c, sens):
    """Tous les plans entiers : meilleur total, et la liste des plans qui l'atteignent."""
    b, S = None, []
    for a in product(*[range(h + 1) for h in hi]):
        if sum(a) > prod[0]: continue
        for d in product(*[range(max(l - v, 0), h - v + 1) for l, h, v in zip(lo, hi, a)]):
            if sum(d) > prod[1]: continue
            v = total(c, (a, d))
            if b is None or sens * v > sens * b: b, S = v, []
            if v == b: S.append((a, d))
    return b, S
dit(max((300 * x + 800 * y, x, y) for x in range(41) for y in range(20) if x + 2 * y <= 40 and 15 * x + 70 * y <= 840 and y >= 5 and x <= 30) == (13200, 28, 6), "demandes de l'hôtel et des magasins : le plan ne change pas")
dit(total(COUT, CHAUFFEUR) == 255 and total(COUT, PLAN) == 225, "deux plans de transport"); dit(flux(PROD, DEM, DEM, COUT, -1) == (225, [PLAN]), "225, seul plan optimal")
p, q = (4, 6, 7), (0, 3); dit(all(COUT[i][j] >= p[j] - q[i] for i in range(2) for j in range(3)) and sum(a * b for a, b in zip(p, DEM)) - 3 * 20 == 225, "certificat du transport"); dit(total(COUT, ((15, 14, 0), (0, 6, 15))) == 222, "une caisse du sud au lieu du nord : 3 dinars")
def equipes(n): return min(sum(x) for x in product(range(max(n) + 1), repeat=6) if all(a >= b for a, b in zip(presents(x), n)))
dit(presents(SEIZE) == [3, 2, 6, 9, 7, 5] and sum(SEIZE) == 16 == 3 + 6 + 7 and 2 + 9 + 4 == 15, "seize personnes"); dit(sum(FIXES) == 19 and max(2, 6) + max(9, 7) + max(4, 3) == 19, "équipes fixes"); dit(equipes((3, 2, 6, 5, 4, 4)) >= 13, "petit cas"); r = linprog([1] * 6, [[-(j in (k, (k - 1) % 6)) for j in range(6)] for k in range(6)], [-n for n in BESOIN]); eg(r.fun, 16, "équipes, sans l'entier")
dit(sum(presents(FIXES)) - sum(BESOIN) == 7 and sum(presents(SEIZE)) - sum(BESOIN) == 1, "présences en trop")
dit(all((y >= th * (x + y) - 1e-12) == ((1 - th) * y >= th * x - 1e-12) for x in range(20) for y in range(20) if x + y for th in (.1, .25, .5, .9)), "proportion")
dit(flux((20, 20), (0, 0, 0), DEM, GAIN, 1) == (245, [PLUS]), "panne, gain maximal"); dit(flux((20, 20), (12, 16, 12), DEM, GAIN, 1) == (232, [PARTAGE]), "panne, partage"); dit([round(100 * (PLUS[0][j] + PLUS[1][j]) / DEM[j]) for j in range(3)] == [100, 100, 33] and round(100 * 13 / 245) == 5, "parts servies")
random.seed(3); ok = True
for _ in range(300):  # maximin et écart : la reformulation contre le calcul direct
    f = [[random.randint(-5, 9) for _ in range(3)] for _ in range(3)]; a = linprog([0, 0, -1], [[-g[0], -g[1], 1] for g in f] + [[1, 1, 0]], [g[2] for g in f] + [4], bounds=[(0, None), (0, None), (None, None)]); d = max(min(g[0] * x / 20 + g[1] * y / 20 + g[2] for g in f) for x in range(81) for y in range(81 - x)); ok &= -a.fun >= d - 1e-9 and -a.fun <= d + .8
dit(ok, "théorème du minimum, 300 essais")
# exercices
dit(total(COUT, ((10, 20, 0), (5, 0, 15))) == 245, "ex 2"); dit(presents((3, 0, 6, 3, 4, 0)) == [3, 3, 6, 9, 7, 4], "ex 3"); dit(Fr(15, 100) / Fr(4, 10) * 100 == Fr(75, 2) and 40 * 62.5 + 100 * 37.5 == 6250, "ex 5")
c = min(100 * (a + b + d) + 10 * (a - 20 + a + b - 50 + a + b + d - 100) for a in range(20, 41) for b in range(41) for d in range(41) if a + b >= 50 and a + b + d >= 100); dit(c == 10100, "ex 6"); dit((4 + 20) / 200 == 36 / 300 == 60 / 500 == .12 and 4 + 36 + 60 == 100, "ex 7")
n = (2, 4, 8, 7, 6, 3); dit(max(n[:2]) + max(n[2:4]) + max(n[4:]) == 18 and all(a >= b for a, b in zip(presents((0, 4, 4, 3, 3, 2)), n)) and 2 + 8 + 6 == 16 == sum((0, 4, 4, 3, 3, 2)), "ex 8")
def ecart(pi): return linprog([-300, -800, pi], [[1, 2, 0], [15, 70, 0], [1, 0, -1], [-1, 0, -1]], [40, 840, 20, -20]).x
eg(300 - 15 / 70 * 800, 128.571, "ex 9", 1e-5); dit(abs(ecart(128)[0] - 28) < 1e-6 and abs(ecart(129)[0] - 20) < 1e-6, "ex 9, limite")
ind = [s for k in range(1, 4) for s in combinations(range(6), k) if all((a - b) % 6 not in (1, 5) for a, b in combinations(s, 2))]; rl = lambda n: linprog([1] * 6, [[-(j in (k, (k - 1) % 6)) for j in range(6)] for k in range(6)], [-v for v in n], integrality=[1] * 6).fun; random.seed(5); dit(all(round(rl(n)) == max(sum(n[k] for k in s) for s in ind) for n in ([random.randint(0, 9) for _ in range(6)] for _ in range(200))) and round(rl((9, 0, 0, 9, 0, 0))) == 18, "ex 10, la limite est atteinte dans 200 cas")
r = linprog([4, -1], [[-1, -1]], [-3], [[1, -2]], [1], bounds=[(0, None), (None, None)]); eg(r.fun, 26 / 3, "ex 11", 1e-9); r = linprog([4, -1, 1], [[-1, -1, 1], [1, -2, 2], [-1, 2, -2]], [-3, 1, -1]); eg(r.fun, 26 / 3, "ex 11, forme générale", 1e-9)
dit(flux((20, 20), (9, 12, 9), DEM, GAIN, 1) == (241, [((15, 5, 0), (0, 11, 9))]) and 80 + 140 + 30 - 9 == 241, "ex 12"); w = (2, 0, -1); dit(all(GAIN[i][j] <= (4, 7)[i] + w[j] for i in range(2) for j in range(3)), "ex 12, certificat"); bilan()
