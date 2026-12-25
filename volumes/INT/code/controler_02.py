"""Rejoue les codes du chapitre 2 et recalcule ses nombres.   python volumes/INT/code/controler_02.py"""
from fractions import Fraction as Fr
import random, sys
from pathlib import Path
from rejeu import *
import rejeu
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_02 import JOURS, NOUVEAUX, G, gain, meilleur
rejouer("02-demarche.qmd"); t = (rejeu.V / "chapitres/02-demarche.qmd").read_text(encoding="utf8")
def deux(a, b, c, d, e, f): k = a * d - b * c; return Fr(e * d - b * f, k), Fr(a * f - e * c, k)  # ax+by=e, cx+dy=f
def mc(J): S = lambda f: sum(f(*j) for j in J); return deux(S(lambda x, y, m: x * x), S(lambda x, y, m: x * y), S(lambda x, y, m: x * y), S(lambda x, y, m: y * y), S(lambda x, y, m: x * m), S(lambda x, y, m: y * m))
dit(24 * 15 + 8 * 70 - 840 == 80 and all(m <= 840 and x + 2 * y <= 40 for x, y, m in JOURS + NOUVEAUX), "80 minutes de trop ; journées possibles")
dit([m - 15 * x - 60 * y for x, y, m in JOURS] == [92, 41, 56, 21], "erreurs de l'ancien modèle"); dit([m - 15 * x for x, y, m in JOURS] == [632, 281, 416, 141], "restes"); dit([f"{(m - 15 * x) / y:.1f}" for x, y, m in JOURS] == ["70.2", "70.2", "69.3", "70.5"], "temps par jour (281/4 = 70,25)")
dit(Fr(sum(y * (m - 15 * x) for x, y, m in JOURS), sum(y * y for x, y, m in JOURS)) == 70, "une inconnue"); dit(mc(JOURS) == (15, 70), "deux inconnues"); dit((sum(x * x for x, y, m in JOURS), sum(x * y for x, y, m in JOURS), sum(y * y for x, y, m in JOURS), sum(x * m for x, y, m in JOURS), sum(y * m for x, y, m in JOURS)) == (2300, 390, 137, 61800, 15440), "sommes")
dit([m - 15 * x - 70 * y for x, y, m in JOURS] == [2, 1, -4, 1], "erreurs du nouveau modèle"); dit([(m, 15 * x + 60 * y, 15 * x + 70 * y) for x, y, m in NOUVEAUX] == [(729, 675, 725), (795, 720, 800)], "journées nouvelles")
dit(deux(1, 3, 2, 14, 300, 800) == (225, 25) and 225 * 40 + 25 * 168 == 13200 and meilleur(70) == (13200, 28, 6), "plan corrigé et certificat"); dit(meilleur(50) == (14400, 16, 12) and 6 * 20 == 120, "machine")
fr = lambda b, g1=300, g2=800: max(g1 * x + g2 * y for x, y in ((0, 0), (min(40, 56), 0), (0, min(20, 840 / b)), *(((40 - 2 * (240 / (b - 30))), 240 / (b - 30)),) * (b >= 42)))
dit(all(abs(fr(b) - G(b)) < 1e-6 for b in range(35, 140)), "gain selon b, contre l'essai des coins"); dit(all((abs(fr(70, 300, g) - (300 * 28 + g * 6)) < 1e-6) == (600 <= g <= 1400) for g in range(300, 2000, 10)), "marge sur le gain du fromage")
random.seed(2); ok = True  # théorème sur la marge, données au hasard
for _ in range(20000):
    a1, a2, b1, b2 = [random.uniform(1, 9) for _ in range(4)]
    if a2 / a1 >= b2 / b1: continue
    x, y = random.uniform(1, 9), random.uniform(1, 9); A, B = a1 * x + a2 * y, b1 * x + b2 * y; g1, g2 = random.uniform(1, 9), random.uniform(1, 9); m = max(g1 * x + g2 * y, g1 * min(A / a1, B / b1), g2 * min(A / a2, B / b2)); ok &= (g1 * x + g2 * y >= m - 1e-9) == (a2 / a1 <= g2 / g1 <= b2 / b1)
dit(ok, "théorème de la marge, 20 000 essais"); dit([meilleur(b / 10)[1:] == (28, 6) for b in (642, 643, 700, 701)] == [False, True, True, False], "plan entier de 64,3 à 70 minutes")
# exercices
dit([(15 * x + 70 * y, 6 * x + 12 * y) for x, y in ((20, 9), (28, 6), (30, 5))] == [(930, 228), (840, 240), (800, 240)], "ex 2"); dit((10 * 51 + 20 * 98 + 30 * 151) / 1400 == 5, "ex 3"); dit(900000 / (1200 * 300) == 2.5, "ex 4"); dit(mc(((1, 0, 11), (0, 1, 21), (1, 1, 29))) == (10, 20), "ex 5")
eg(800 * 15 / 70, 171, "ex 6", 3e-3); dit(abs(fr(70, 150) - 9600) < 1e-9 and all((abs(fr(70, g) - (28 * g + 4800)) < 1e-6) == (800 * 15 / 70 <= g <= 400) for g in range(100, 500)), "ex 6, intervalle"); dit(max(300 * 14 / 15, 800 * 14 / 70) == 280, "ex 7")
p, q = deux(10, 9, 30, 4, 782, 731), deux(20, 6, 30, 2, 716, 591); dit(round(float(p[1]), 1) == 70.2 and round(float(p[0]), 1) == 15 and q == (Fr(151, 10), 69), f"ex 8 : {float(p[0]):.2f}, {float(p[1]):.2f}")
dit(48000 / 1600 == 30 and 48000 / 400 == 120 and round(G(69) - G(70), 1) == 30.8 and (G(60) - G(70), G(50) - G(60)) == (400, 800) and G(41) == 16000, "ex 9"); dit((13600 - 13200) / 80 == 5 == 25 / 5, "ex 10")
N = ((2, 41), (4, 59), (6, 79), (8, 101)); b = Fr(sum(n * m for n, m in N), sum(n * n for n, m in N)); dit(b == Fr(40, 3) and [round(float(m - b * n), 1) for n, m in N] == [14.3, 5.7, -1, -5.7], "ex 11, un"); dit(deux(4, 20, 20, 120, sum(m for n, m in N), sum(n * m for n, m in N)) == (20, 10) and [m - 20 - 10 * n for n, m in N] == [1, -1, -1, 1] and b * 12 == 160, "ex 11, deux"); bilan()
