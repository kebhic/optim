"""Rejoue les codes du chapitre 7 et recalcule ses nombres.   python volumes/INT/code/controler_07.py"""
from fractions import Fraction as Fr
import random, sys
from pathlib import Path
from scipy.optimize import linprog
from rejeu import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_07 import *
rejouer("07-hypotheses-et-limites.qmd")
E = [(x, y) for x in range(41) for y in range(13) if x + 2 * y <= 40 and 3 * x + 14 * y <= 168]
def morceaux(a, b, z=False):
    """Modèle à deux morceaux, avec ou sans la règle : gain annoncé, x, y."""
    r = linprog([-a, -b, -800, 0], [[1, 1, 2, 0], [3, 3, 14, 0]] + ([[-1, 0, 0, 20], [0, 1, 0, -20]] if z else []), [40, 168] + ([0, 0] if z else []), bounds=[(0, 20), (0, 20), (0, None), (0, 1)], integrality=[0, 0, 0, int(z)]); return -r.fun, r.x[0] + r.x[1], r.x[2]
vrai = lambda a, b: max(reel(k / 100, fromage(k / 100), a, b) for k in range(4001))
dit(reel(28, 6, 300, 150) == 12000 and round(vrai(300, 150)) == 12171, "le gain baisse"); m = morceaux(300, 150); dit(round(m[0]) == 12171 and abs(m[1] - 20) < 1e-6 and round(m[2], 2) == 7.71 and round(Fr(300 - Fr(1200, 7)) * 20) == 2571, "deux morceaux, gain qui baisse")
m = morceaux(150, 450); dit(round(m[0]) == 15171 and round(reel(m[1], m[2], 150, 450)) == 9171 and round(vrai(150, 450)) == 12000 and round(morceaux(150, 450, True)[0]) == 12000, "la triche, puis la règle"); random.seed(8); ok = 0
for _ in range(200):
    a, b = random.randint(0, 600), random.randint(0, 600); v = vrai(a, b); n = morceaux(a, b)[0]; ok += abs(morceaux(a, b, True)[0] - v) < 1 and (abs(n - v) < 1 if b <= a else n >= v - 1) and abs(max(triche(x, fromage(x), a, b) for x in (0, 20, 28, 40)) - n) < 1
dit(ok == 200, "théorème des deux morceaux, 200 couples de gains")
def net(T): r = linprog([-300, -800, 0], [[1, 2, 0], [15, 70, T], [0, 1, -12]], [40, 840, 0], bounds=[(0, None), (0, None), (0, 1)], integrality=[0, 0, 1]); return round(-r.fun, 6), r.x.round(6).tolist()[:2]
dit(net(60) == (12900, [31, 4.5]) and all(abs(net(T)[0] - nettoyer(T)) < 1e-6 for T in range(0, 400, 20)) and net(260)[1] == [40, 0], "nettoyage"); dit(168 - 140 == 28 and round(300 * 28 / 3 + 8000) == 10800, "ancien client")
ok = 0
for _ in range(1000):
    M = [random.uniform(0, 100) for _ in range(8)]; R = [v + random.uniform(-9, 9) for v in M]; e = max(abs(a - b) for a, b in zip(M, R)); k = M.index(max(M)); ok += M[k] - R[k] <= e and 0 <= max(R) - R[k] <= 2 * e
dit(ok == 1000, "théorème de la perte, 1 000 essais"); dit(max(abs(300 * x + 800 * y - reel(x, y, 300, 150)) for x, y in E) == 3000 and max((reel(x, y, 300, 150), x, y) for x, y in E) == (12050, 23, 7), "plans entiers"); dit((13200 - 12000, 12171 - 12000, 15171 - 9171, 12000 - 9171) == (1200, 171, 6000, 2829), "tableau des écarts")
# exercices
dit(reel(24, 6, 300, 150) == 11400 and reel(35, 2, 300, 150) == 9850 and (24, 6) in E and (35, 2) in E, "ex 2"); dit((500 - 420, 450 - 420, 400 - 440, 450 - 440) == (80, 30, -40, 10), "ex 4"); m = morceaux(300, 200); dit(round(m[0]) == 12400 and abs(m[1] - 28) < 1e-6 and round(1200 / 7) == 171, "ex 5"); dit(morceaux(300, 172)[1] > 27 and morceaux(300, 171)[1] < 21, "ex 5, seuil")
r = linprog([-300, -800, 200, 260], [[1, 2, -1, -1], [3, 14, 0, 0]], [40, 168], bounds=[(0, None), (0, None), (0, 4), (0, None)]); dit(round(-r.fun, 6) == 13300 and r.x.round(6).tolist() == [35, 4.5, 4, 0], "ex 6"); dit(net(100) == (12700, [33, 3.5]) and net(20)[0] == 13100, "ex 7"); dit(max(abs(a - b) for a, b in ((100, 103), (104, 99), (97, 100))) == 5, "ex 8")
G = lambda x: 150 * x if x <= 20 else 3000 + 450 * (x - 20); dit(all(abs(max(150 * u + 450 * (x - u) for z in (0, 1) for u in range(21) if x >= u >= 20 * z and x - u <= 20 * z) - G(x)) < 1e-9 for x in range(41)), "ex 10")
r = linprog([-300, -200, -100, -800], [[1, 1, 1, 2], [3, 3, 3, 14]], [40, 168], bounds=[(0, 10), (0, 15), (0, None), (0, None)]); dit(round(-r.fun) == 11314 and r.x[:3].round(6).tolist() == [10, 15, 0] and round(r.x[3], 2) == 6.64, "ex 11")
f = lambda k: linprog([-300, -800 + 300 * k], [[1, 2], [3, 14]], [40, 168]); dit(round(-f(.5).fun) == 12300 and f(.5).x[1] > 5 and round(-f(1).fun) == 12000 and 8400 + 3000 == 11400 and f(.66).x[1] > 5 and f(.67).x[1] < 1, "ex 12"); bilan()
