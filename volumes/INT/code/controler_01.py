"""Rejoue les codes du chapitre 1 et recalcule ses nombres.   python volumes/INT/code/controler_01.py"""
from fractions import Fraction as Fr
from itertools import product
import random, sys
from pathlib import Path
from rejeu import *
import rejeu
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_01 import PLANS, gain, possible, meilleur
rejouer("01-decider-sous-contraintes.qmd"); t = (rejeu.V / "chapitres/01-decider-sous-contraintes.qmd").read_text(encoding="utf8"); u = (rejeu.V / "exercices/01-corriges.qmd").read_text(encoding="utf8")
mil = lambda x: f"{x:,.0f}".replace(",", " ")
def deux(a, b, c, d, e, f): k = a * d - b * c; return Fr(e * d - b * f, k), Fr(a * f - e * c, k)  # ax+by=e, cx+dy=f
dit(all((6 * x + 12 * y <= 240 and 15 * x + 60 * y <= 840) == possible(x, y) for x in range(60) for y in range(30)), "changement d'unités")
for x, y in ((20, 5), (20, 9)): dit(possible(x, y) and f"{x + 2 * y} | {x + 4 * y} | oui | {mil(gain(x, y))} DA" in t, f"plan {x}, {y}")
dit(not possible(20, 10) and gain(20, 10) == 14000, "plan 20, 10"); dit(len(PLANS) == 363, "363 plans"); G = sorted(((gain(*p), p) for p in PLANS), reverse=True); dit(G[0] == (13600, (24, 8)) and G[1][0] < 13600, "meilleur plan, unique")
dit((round(300 / 6, 1), round(800 / 12, 1), 300 * 4, 800) == (50, 66.7, 1200, 800), "rapports"); dit((gain(0, 14), 240 - 168, gain(40, 0), 14 - 10) == (11200, 72, 12000, 4), "les deux règles"); dit(max(y for y in range(99) if possible(0, y)) == 14 and max(x for x in range(99) if possible(x, 0)) == 40, "plans à un seul produit")
dit(deux(1, 2, 1, 4, 40, 56) == (24, 8) and deux(1, 1, 2, 4, 300, 800) == (200, 100), "plan et prix")
random.seed(1); ok = True
for _ in range(20000):  # une seule ressource : la règle du rapport, contre des plans au hasard
    k = random.randint(2, 6); a = [random.randint(1, 30) for _ in range(k)]; g = [random.randint(1, 99) for _ in range(k)]; w = [random.random() for _ in range(k)]; s = sum(w); ok &= sum(gj * wj / s * 100 / aj for gj, wj, aj in zip(g, w, a)) <= 100 * max(x / y for x, y in zip(g, a)) + 1e-9
dit(ok, "théorème du rapport, 20 000 essais")
ok = True
for _ in range(20000):  # des prix donnent une limite
    k = 4; a = [random.randint(0, 9) for _ in range(k)]; b = [random.randint(0, 9) for _ in range(k)]; p, q = random.random() * 9, random.random() * 9; g = [random.random() * (x * p + y * q) for x, y in zip(a, b)]; x = [random.random() * 5 for _ in range(k)]; M, H = sum(i * j for i, j in zip(a, x)), sum(i * j for i, j in zip(b, x)); ok &= sum(i * j for i, j in zip(g, x)) <= p * M + q * H + 1e-9
dit(ok, "proposition du certificat, 20 000 essais")
dit(deux(1, 2, 1, 4, 42, 56) == (28, 7) and gain(28, 7) == 14000 and deux(1, 2, 1, 4, 40, 60) == (20, 10) and gain(20, 10) == 14000, "12 litres, une heure")
fin = lambda m, q: max(gain(x / 20, y / 20) for x in range(0, 20 * m + 1) for y in range(0, 10 * m + 1) if x + 2 * y <= 20 * m and x + 4 * y <= 20 * q)
for m, q in ((40, 40), (40, 56), (40, 80), (40, 92), (40, 30), (30, 56)): dit(abs(fin(m, q) - meilleur(m, q)) <= 60, f"meilleur gain, {m} bidons, {q} quarts d'heure : {meilleur(m, q):.0f}")
dit(all((abs(meilleur(m, q) - 200 * m - 100 * q) < 1e-6) == (m <= q <= 2 * m) for m in range(1, 60) for q in range(1, 130)), "domaine de validité des prix"); dit(21**10 > 16e12, "21 puissance 10")
# exercices
for x, y in ((10, 10), (30, 5), (12, 11)): dit(possible(x, y) and f"$({x},{y})$ | {x + 2 * y} | {x + 4 * y} | oui | {mil(gain(x, y))} DA" in u, f"ex 1, {x}, {y}")
dit(35 + 8 == 43 and 35 + 16 == 51, "ex 1, dernier"); dit((90000 / 3000, 200000 / 5000, 300000 / 6000, 12000 / 6000 * 300000) == (30, 40, 50, 600000), "ex 3"); dit((400 * 40, 300 * 56) == (16000, 16800), "ex 4")
P = lambda g: max((300 * x + g * y, (x, y)) for x, y in PLANS); dit(deux(1, 1, 2, 4, 300, 1000) == (100, 200) and P(1000) == (15200, (24, 8)) and P(1300) == (18200, (0, 14)) and 40 * 6 - 28 * 6 == 72, "ex 5")
dit(all((P(g)[0] == 300 * 24 + g * 8) == (600 <= g <= 1200) for g in range(500, 1400, 10)), "ex 5, intervalle"); dit(max((gain(x, y), (x, y)) for x, y in PLANS if x <= 20) == (13200, (20, 9)) and (40 - 38) * 6 == 12, "ex 6")
v = [meilleur(40, 56 + 4 * k) - 350 * k - 13600 for k in range(10)]; dit(max(range(10), key=lambda k: v[k]) == 6 and v[6] == 300 and v[1] == 50 and meilleur(40, 80) == 16000, "ex 7")
c = dict(A=(6, 13), B=(5, 10), C=(5, 10)); L = [("".join(s), sum(c[k][1] for k in s)) for s in (tuple(k for k, b in zip("ABC", z) if b) for z in product((0, 1), repeat=3)) if sum(c[k][0] for k in s) <= 10]; dit(sorted(L) == [("", 0), ("A", 13), ("B", 10), ("BC", 20), ("C", 10)], "ex 8")
B = lambda g: max((300 * x + 800 * y + g * z, (x, y, z)) for z in range(14) for y in range(15) for x in range(41) if x + 2 * y + 3 * z <= 40 and x + 4 * y + 2 * z <= 56); dit(B(750) == (13600, (24, 8, 0)) and 300 * 16 + 800 * 9 + 850 * 2 == 13700 and 16 + 18 + 6 == 40 and 16 + 36 + 4 == 56, "ex 9")
dit(deux(2, 1, 1, 3, 10, 15) == (3, 4) and deux(2, 1, 1, 3, 40, 50) == (14, 12) and min(40 * a / 50 + b for a in range(0, 1001) for b in range(0, 1001) if 2 * a + b >= 500 and a + 3 * b >= 750) == min(40 * a / 50 + b for a, b in ((150, 200),)), "ex 10")
E = [(x, y) for x in range(60) for y in range(30) if 6 * x + 12 * y <= 250 and x + 4 * y <= 56]; dit(max(gain(*p) for p in E) == 13700 and possible(27, 7, 41, 55) and gain(27, 7) == 13700, "ex 11, entier"); eg(meilleur(250 / 6, 56), 13933, "ex 11", 1e-4); eg(2000 / 6, 333, "ex 11", 2e-3)
dit(all(sum(p[1] == y for p in PLANS) == (41 - 2 * y if y <= 8 else 57 - 4 * y) for y in range(15)) and sum(41 - 2 * y for y in range(9)) == 297 and sum(57 - 4 * y for y in range(9, 15)) == 66, "ex 12, comptage"); eg(21**10 / 1e6 / 86400, 193, "ex 12, jours", 1e-3); eg(21**11 / 1e6 / 86400 / 365, 11, "ex 12, années", .02); bilan()
