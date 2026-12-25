"""Rejoue les codes du chapitre 4 et recalcule ses nombres.   python volumes/INT/code/controler_04.py"""
from fractions import Fraction as Fr
from math import comb
import random, sys
from pathlib import Path
from scipy.optimize import linprog
from rejeu import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_04 import *
rejouer("04-methode-graphique.qmd")
S = sommets(LAITERIE); G = lambda S, a, b: {s: a * s[0] + b * s[1] for s in S}
dit(S == [(0, 0), (0, 12), (28, 6), (40, 0)] and G(S, 300, 800) == {(0, 0): 0, (0, 12): 9600, (28, 6): 13200, (40, 0): 12000}, "sommets et gains"); dit(comb(4, 2) == 6 and 3 * 0 + 14 * 20 > 168 and 56 > 40, "six croisements, deux non réalisables")
dit(comb(20, 10) == 184756 and 9e28 < comb(100, 50) < 1.1e29, "nombre de croisements"); dit(30 + 2 * 12 == 54 and 8 + 12 <= 40, "points essayés")
M = sommets(CANTINE); dit(G(M, 30, 40) == {(0, 8): 320, (2, 4): 220, (6, 2): 260, (18, 0): 540}, "cantine"); eg(linprog([30, 40], [c[:2] for c in CANTINE[:3]], [c[2] for c in CANTINE[:3]]).fun, 220, "cantine, solveur")
dit(400 * 28 + 4800 == 400 * 40 == 16000, "plusieurs solutions"); dit(not linprog([-300, -800], [[1, 2], [3, 14], [0, -1]], [40, 168, -13]).success and 13 * 70 == 910, "aucune solution"); dit(linprog([-300, -800], [[1, -3]], [0]).status == 3, "gain sans limite")
dit([[g * x + 800 * y for x, y in ((0, 12), (28, 6), (40, 0))] for g in (150, 300, 500)] == [[9600, 9000, 6000], [9600, 13200, 12000], [9600, 18800, 20000]], "tableau des gains du yaourt")
dit(all((max(G(S, g, 800).values()) <= 28 * g + 4800 + 1e-9) == (1200 / 7 <= g <= 400) for g in range(0, 700)), "marge du plan (28, 6)"); r = linprog([-300, -800], [[1, 2], [3, 14]], [41, 168]); dit(abs(r.x[0] - 29.75) + abs(r.x[1] - 5.625) < 1e-9 and round(-r.fun, 6) == 13425, "six litres de plus")
random.seed(4); ok = 0  # le théorème : le solveur et le meilleur sommet, sur des domaines bornés tirés au hasard
for _ in range(400):
    C = [(random.randint(-3, 9), random.randint(-3, 9), random.randint(1, 40)) for _ in range(4)] + [(1, 0, 20), (0, 1, 20), (-1, 0, 0), (0, -1, 0)]; a, b = random.randint(-9, 9), random.randint(-9, 9)
    ok += abs(-linprog([-a, -b], [c[:2] for c in C], [c[2] for c in C]).fun - max(G(sommets(C), a, b).values())) < 1e-6 and len(sommets(C)) <= len(set(C))
dit(ok == 400, "théorème du sommet, 400 domaines")
# exercices
dit([x + 2 * y for x, y in ((10, 10), (20, 12), (40, 0))] == [30, 44, 40], "ex 1"); dit(G(sommets(((1, 1, 10), (2, 1, 16), (-1, 0, 0), (0, -1, 0))), 5, 4) == {(0, 0): 0, (8, 0): 40, (6, 4): 46, (0, 10): 40}, "ex 2")
dit([sommets(LAITERIE + (c,)) == S for c in ((1, 0, 45), (0, 1, 10), (1, 0, 30))] == [True, False, False] and all(max(G(sommets(LAITERIE + (c,)), 300, 800).values()) == 13200 for c in ((1, 0, 45), (0, 1, 10), (1, 0, 30))), "ex 3"); dit([(x, y) for y in range(13) for x in range(41) if 3 * x + 8 * y == 120 and x + 2 * y <= 40 and 3 * x + 14 * y <= 168] == [(40, 0), (32, 3), (24, 6)], "ex 4")
dit(G(sommets(((-1, -1, -6), (-1, -3, -12), (-1, 0, 0), (0, -1, 0))), 20, 30) == {(0, 6): 180, (3, 3): 150, (12, 0): 240}, "ex 5"); dit(28 * Fr(1500, 7) + 6000 == 12000 and 28 * 500 + 6000 == 40 * 500 == 20000, "ex 6"); dit(not sommets(LAITERIE + ((-1, 0, -15), (0, -1, -10))) and 123 // 14 == 8 and 15 + 16 <= 40, "ex 7")
dit(all((lambda x, y: x + 2 * y == m and 3 * x + 14 * y == 168 and 300 * x + 800 * y == 225 * m + 4200 and (x >= 0 and y >= 0) == (24 <= m <= 56))(Fr(7 * m, 4) - 42, 21 - Fr(3 * m, 8)) for m in range(10, 70)), "ex 8"); eg(-linprog([-1, 2], [[1, -1]], [2]).fun, 2, "ex 9"); dit(linprog([-1, -1], [[1, -1]], [2]).status == 3, "ex 9, sans limite")
acc = lambda x, y: x <= 10 or y <= 5; dit(acc(10, 20) and acc(12, 5) and not acc(11, 12.5), "ex 10"); dit(22 * 21 // 2 == 231, "ex 11"); dit(all((lambda p, q: p + 3 * q == a and 2 * p + 14 * q == b and (p >= 0 and q >= 0) == (Fr(3, 14) <= Fr(a, b) <= Fr(1, 2)))(Fr(14 * a - 3 * b, 8), Fr(b - 2 * a, 8)) for a in range(1, 40) for b in range(1, 40)), "ex 12"); bilan()
