"""Rejoue les codes du chapitre 9 et recalcule ses nombres.   python volumes/LIN/code/controler_09.py"""
import sys
from itertools import combinations, product
from pathlib import Path
import numpy as np
from scipy.optimize import linprog, milp, LinearConstraint
from rejeu import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_09 import *
from figures_08 import resoudre
rejouer("09-etudes-de-cas.qmd"); V = np.array([[float(k) for k in ALIMENTS[n]] for n in ALIMENTS])
def mel(q=18, e=260, prix=None, n=3, plus=None, poids=100):
    W = V[:n].copy() if plus is None else np.vstack([V[:n], plus]); W[:, 0] = W[:, 0] if prix is None else prix; r = linprog(W[:, 0], [-W[:, 1], -W[:, 2]], [-q, -e], [[1] * len(W)], [poids]); return np.round(r.x, 6), round(r.fun, 6)
pr = lambda a, b: np.allclose(a, b, atol=1e-5)
x, c = mel(); dit(pr(x, [60, 20, 20]) and c == 4800 and mel(19)[1] == 5000 and mel(e=261)[1] == 4820 and pr(mel(poids=101)[1], 4760), "ration et prix fictifs"); dit(vaut("maïs") == 44 and pr(mel(n=4)[0], [0, 20, 30, 50]) and mel(n=4)[1] == 4750 and pr(mel(n=4, prix=[40, 100, 20, 44.1])[0], [60, 20, 20, 0]), "maïs")
g = lambda i, p: pr(mel(prix=[p if j == i else v for j, v in enumerate((40, 100, 20))])[0], [60, 20, 20]); dit([g(0, 7), g(0, 139), g(0, 6), g(0, 141), g(1, 34), g(1, 33), g(1, 900), g(2, 48), g(2, 49), g(2, 0)] == [1, 1, 0, 0, 1, 0, 1, 1, 0, 1], "marges des prix")
def ate(d=DEM, h=1, sup=(30,) * 4, place=None):
    R = np.hstack([np.eye(4), np.eye(4), np.eye(4, k=-1) - np.eye(4)]); r = linprog([10] * 4 + [14] * 4 + [h] * 4, A_eq=R, b_eq=d, bounds=[(0, 100)] * 4 + [(0, u) for u in sup] + [(0, place)] * 4); return np.round(r.x, 5), round(r.fun, 5), np.round(r.eqlin.marginals, 5)
z, c, p = ate(); dit(pr(z, NORM + SUP + stocks()) and c == 4620 == cout() and pr(p, [12, 13, 14, 15]) and sum(a * b for a, b in zip(DEM, (12, 13, 14, 15))) == 6050, "atelier"); D4 = lambda k: DEM[:3] + (140 + k,)
dit([ate(D4(k))[1] - 4620 for k in (1, 20, 21, 30)] == [15, 300, 316, 460], "commande du mois 4, ex 3"); dit(all(pr(ate(h=h)[0][:8], NORM + SUP) for h in (.5, 1.9)) and all(pr(ate(h=h)[0][:8], (80, 100, 100, 100, 0, 0, 30, 30)) for h in (2.1, 3, 5)), "coût de garde, ex 10")
A = np.array([[(i - j) % 7 < 5 for j in range(7)] for i in range(7)], float); emp = lambda B: (round(linprog(np.ones(7), -A, -np.array(B)).fun, 6), round(milp(np.ones(7), integrality=np.ones(7), constraints=LinearConstraint(A, B, np.inf)).fun)); couvre = lambda x, B=BESOIN: all(p >= b for p, b in zip(presents(x), B))
dit(pr(emp(BESOIN), (46 / 3, 16)) and presents((1, 3, 0, 5, 0, 5, 4)) == (15, 13, 13, 13, 9, 13, 14) and presents(PLAN) == (13, 11, 11, 11, 9, 13, 12) and couvre(PLAN) and pr(A @ [1, 7 / 3, 0, 13 / 3, 0, 13 / 3, 10 / 3] >= np.array(BESOIN) - 1e-9, 1), "magasin")
L12 = (12,) + BESOIN[1:]; dit(emp(L12)[1] == 15 and couvre((0, 3, 0, 4, 0, 4, 4), L12) and emp(BESOIN[:2] + (7,) + BESOIN[3:])[1] == 16, "lundi, mercredi, ex 9")
# exercices
dit([[float(u) for u in apports(dict(zip(("orge", "soja", "son"), m)))[:3]] for m in ((70, 20, 10), (62, 21, 17), (50, 25, 25))] == [[5000, 17.5, 275], [4920, 18.2, 264], [5000, 20, 250]], "ex 1"); w = lambda a, e: 200 * a + 20 * e - 40; dit(pr([w(.22, 2.8), w(.11, 2.6)], [60, 34]) and mel(plus=[55, .22, 2.8])[1] < 4800 and mel(plus=[36, .11, 2.6])[1] == 4800 and mel(plus=[33.9, .11, 2.6])[1] < 4800, "ex 2")
dit(presents((2, 3, 1, 4, 0, 4, 2)) == (12, 11, 12, 12, 10, 12, 11), "ex 4"); dit(all(pr(mel(q)[0], [96 - 2 * q, 3 * q - 34, 38 - q]) for q in (12, 19, 25, 37)), "ex 5")
z, c, p = ate(sup=(30, 30, 0, 30)); dit(c == 4630 and pr(z[4:], [0, 10, 0, 30, 20, 40, 10, 0]) and pr(p, [13, 14, 15, 16]) and 13 * 80 + 14 * 90 + 15 * 130 + 16 * 140 == 6490, "ex 6"); z, c, p = ate(place=25); dit(c == 4630 and pr(z, [95, 100, 100, 100, 0, 0, 15, 30, 15, 25, 10, 0]) and ate(place=26)[1] == 4628, "ex 7")
A6 = np.array([[(i - j) % 6 < 2 for j in range(6)] for i in range(6)], float); B6 = np.array([6, 10, 8, 9, 12, 5]); dit(list(A6 @ [6, 4, 4, 5, 7, 0]) == [6, 10, 8, 9, 12, 7] and round(linprog(np.ones(6), -A6, -B6).fun, 6) == 26, "ex 8")
S = [q for q in combinations(range(7), 4) if all(sum(A[i][j] for i in q) <= 3 for j in range(7))]; T = [q for q in combinations(range(7), 4) if not any(k not in q and (k + 1) % 7 not in q for k in range(7))]; dit(S == T and sorted(sum(BESOIN[k] for k in q) for q in S) == [38, 39, 40, 41, 43, 45, 46], "ex 11")
Af = ((1, 1, 1), (2, 5, 3), (1, 4, 3)); f = lambda g: resoudre((40, 120, 100), g, Af); dit(f((3, 7, 6)) == ((10, 0, 30), 210, (Fr(3, 2), 0, Fr(3, 2))) and [f((Fr(k, 10), 7, 6))[0] == (10, 0, 30) for k in (19, 21, 39, 41)] == [0, 1, 1, 0] and [f((3, 7, Fr(k, 100)))[0] == (10, 0, 30) for k in (566, 567, 899, 901)] == [0, 1, 1, 0], "ex 12"); bilan()
