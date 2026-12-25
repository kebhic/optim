"""Rejoue les codes du chapitre 8 et recalcule ses nombres.   python volumes/INT/code/controler_08.py"""
from fractions import Fraction as Fr
from itertools import combinations
import sys
from pathlib import Path
from scipy.optimize import linprog
from rejeu import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_08 import *
rejouer("08-projet-complet.qmd")
CH = ["".join(c) for k in range(4) for c in combinations("ABC", k)]
def opti(o, s=1., perte=15, plus=0):
    """Coût optimal par programme linéaire, les moulins étant choisis."""
    M = list(o); n = len(M); c = [COUT[m][j] for m in M for j in range(4)] + [perte] * 4; r = linprog(c, [[k // 4 == i for k in range(4 * n + 4)] for i in range(n)] or None, [PLACE[m] for m in M] or None, [[k % 4 == j for k in range(4 * n + 4)] for j in range(4)], [q * s for q in NORMALE]); return round(fixe(o) + plus * ("A" in o) + r.fun, 6)
T = {o: [opti(o, s) for s in (.8, 1, 1.2)] for o in CH}; dit([T[o] for o in ("", "A", "B", "C", "AC")] == [[1440, 1800, 2160], [728, 980, 1256], [688, 960, 1288], [626, 720, 1006], [682, 740, 798]], "tableau des coûts"); moy = {o: sum(v) / 3 for o, v in T.items()}
dit([round(moy[o]) for o in ("A", "B", "C", "AC")] == [988, 979, 784, 740] and min(moy, key=moy.get) == "AC" and min(CH, key=lambda o: T[o][1]) == "C", "décisions"); dit(all(abs(total(o, s) - opti(o, s)) < 1e-6 for o in ("", "A", "B", "C", "AC") for s in (.8, .9, 1, 1.05, 1.1, 1.2)), "règle du transport, à la main contre solveur")
dit(libre("ABC") == 210 and [o for o in CH if fixe(o) > 510] == ["AB", "BC", "ABC"] == [o for o in CH if fixe(o) > 530], "élimination"); dit([fixe(o) for o in ("AB", "BC", "ABC")] == [600, 650, 850], "ouvertures"); dit(seul("A") == 780 and seul("B") == 560 and seul("C") == 470 and 250 + 252 + 48 + 72 + 192 + 24 * 8 == 1006, "calculs du texte")
A9 = (95, 121, 143, 118, 98, 146, 97, 142, 120); g = sorted(A9); dit([round(sum(g[k:k + 3]) / 3) for k in (0, 3, 6)] == [97, 120, 144] and (min(g), max(g)) == (95, 146), "carnet"); dit(30 + 20 + 300 + 40 == 390, "faute de frappe")
dit((626 + 720) / 2 == 673 and (682 + 740) / 2 == 711 and round(38 / 246, 3) == .154, "seuil de probabilité"); m = lambda o, **k: sum(opti(o, s, **k) for s in (.8, 1, 1.2)) / 3
dit(min(CH, key=lambda o: m(o, plus=43)) == "AC" and min(CH, key=lambda o: m(o, plus=45)) == "C", "seuil de l'ouverture : 244"); dit(min(CH, key=lambda o: m(o, perte=9.6)) == "AC" and min(CH, key=lambda o: m(o, perte=9.4)) == "C", "seuil de la perte : 9,5")
B = [min(T[o][k] for o in CH) for k in range(3)]; dit(round(sum(B) / 3) == 715 and round(740 - sum(B) / 3) == 25, "prévision parfaite"); dit([max(a - b for a, b in zip(T[o], B)) for o in ("C", "AC")] == [208, 56] and min(CH, key=lambda o: max(T[o])) == "AC" and min(CH, key=lambda o: max(a - b for a, b in zip(T[o], B))) == "AC", "pire cas et regret"); dit((740 - 682 + 0, 682 - 626, 740 - 720, 1006 - 798)[1:] == (56, 20, 208), "assurance")
# exercices
dit(150 + 40 + 90 + 80 == 360 and 400 + 360 + 200 == 960, "ex 1"); dit(round(m("AC", plus=60)) == 800 and min(CH, key=lambda o: m(o, plus=60)) == "C", "ex 5"); dit(opti("C", 1.2, perte=9) == 862 and round(m("C", perte=9), 6) == 736 and min(CH, key=lambda o: m(o, perte=9)) == "C" and all(abs(m("C", perte=p) - 664 - 8 * p) < 1e-6 for p in (8, 10, 15)), "ex 6")
w = lambda o, p: round(sum(a * b for a, b in zip(T[o], p)), 6); p = (.5, .4, .1); dit((w("C", p), w("AC", p)) == (701.6, 716.8) and min(CH, key=lambda o: w(o, p)) == "C", "ex 7"); p = (.2, .5, .3); dit((w("C", p), w("AC", p)) == (787, 745.8) and min(CH, key=lambda o: w(o, p)) == "AC" and round(sum(a * b for a, b in zip(B, p)), 6) == 724.6, "ex 8")
dit(all(abs(opti("C", s) - 250 - 470 * s - 960 * (s - 1)) < 1e-4 and abs(opti("AC", s) - 450 - 290 * s) < 1e-4 for s in (1, 1.02, 1.05, 1.1)) and round(120 * 1160 / 1140, 1) == 122.1, "ex 9"); dit(10 + 20 * 440 == 8810, "ex 10"); dit(abs(200 / 3 + 250 + 12 + 126 + 40 + 60 + 160 - (626 + 720 + 798) / 3) < 1e-9 and 24 + 30 + 0 == 54 and (24 + 30) / 3 == 18, "ex 11"); bilan()
