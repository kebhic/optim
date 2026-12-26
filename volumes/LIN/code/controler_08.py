"""Rejoue les codes du chapitre 8 et recalcule ses nombres.   python volumes/LIN/code/controler_08.py"""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from rejeu import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_08 import *
rejouer("08-parametrique.qmd"); F = Fr; pt = lambda x: tuple(x)
def lp(c=G, b=B, A=A): return round(-linprog([-float(v) for v in c], A, [float(v) for v in b]).fun, 6)
rés = lambda L: [(e[0], e[1], e[4]) for e in L]
dit(rés(balayer([2, 4, 5], (0, 70, 80), (1, 0, 0), F(0), None)) == [(0, 35, (0, 6)), (35, 70, (140, 2)), (70, None, (280, 0))] and all(resoudre((u, 70, 80))[0] == ((0, 0, u) if u <= 35 else (2 * u - 70, 0, 70 - u) if u <= 70 else (70, 0, 0)) for u in range(101)), "tomates")
dit(all(abs(lp(b=(u, 70, 80)) - min(6 * u, 140 + 2 * u, 280)) < 1e-5 for u in range(0, 101, 3)) and all(abs(lp((4, 9, s / 4)) - max(180, 90 + 5 * s, 40 + 7.5 * s, 35 * s / 4)) < 1e-5 for s in range(49)), "les deux courbes, autre solveur")
V, x, y, r, T = etat([0, 3, 5], b=(100, 70, 80)); dit(T == [[1, 3, 2, 0, 1, 0], [0, -1, -1, 1, -1, 0], [0, 0, -1, 0, -1, 1]] and r == [0, -3, -2, 0, -4, 0] and x == [70, 30, 10], "tableau après 70 tonnes")
s = F(47, 10); dit(etat(FIN := [0, 2, 5], c=(4, 9, s))[3] == [0, 5 - s, 0, s - 8, 4 - s, 0] and etat([1, 2, 5], c=(4, 9, s))[3] == [s - 5, 0, 0, 3 * s - 18, 9 - 2 * s, 0] and resoudre(c=(4, 9, s))[0] == (0, 10, 20), "gains nets, gain de la sauce")
E_ = balayer(FIN, B, (1, -1, 0), F(0), None); D_ = balayer(FIN, B, (1, -1, 0), F(0), None, G, A, -1); dit(rés(E_)[:2] == [(0, 15, (220, 0)), (15, 70, (280, -4))] and rés(D_)[:2] == [(0, F(-10, 3), (220, 0)), (F(-10, 3), -40, (240, 6))] and resoudre((55, 55, 80))[0] == (55, 0, 0) and lp(b=(50, 65, 80)) == 230, "échanges")
eau = lambda x: sum(p * q for p, q in zip(EAU, x)); gn = lambda x: sum(p * q for p, q in zip(G, x)); tx = lambda l: resoudre(c=tuple(g - F(l) * u for g, u in zip(G, EAU)))[0]; PL = [tx(l) for l in (F(1, 2), F(6, 5), 3, 5)]; dit(PL == [(10, 0, 30), (0, 10, 20), (0, 20, 0), (0, 0, 0)] and [(eau(p), gn(p)) for p in PL] == [(70, 220), (60, 210), (40, 180), (0, 0)] and tx(F(99, 100)) == PL[0] and tx(F(101, 100)) == PL[1] == tx(F(149, 100)) and tx(F(151, 100)) == PL[2] == tx(F(449, 100)), "taxe sur l'eau")
A4 = A + (EAU,); dit([(resoudre((40, 70, 80, w), G, A4)[1], resoudre((40, 70, 80, w), G, A4)[2][3]) for w in (20, 50, 65, 90)] == [(90, F(9, 2)), (195, F(3, 2)), (215, 1), (220, 0)] and eau((5, 5, 25)) == 65 and gn((5, 5, 25)) == 215 and (eau((40, 0, 0)), gn((40, 0, 0))) == (40, 160), "quota d'eau")
h = np.random.default_rng(9); ok = [0, 0] # la forme, sur des problèmes au hasard
for _ in range(150):
    a = h.integers(1, 9, (4, 4)); b = h.integers(20, 90, 4).astype(float); c = h.integers(2, 12, 4).astype(float); d = h.integers(-1, 2, 4).astype(float) * 2; f = h.integers(-2, 3, 4).astype(float) / 4; u = [lp(c, b + k * d, a) for k in range(9)]; v = [lp(c + k * f, b, a) for k in range(9)]; ok[0] += all(p + q <= 2 * m + 1e-5 for p, m, q in zip(u, u[1:], u[2:])); ok[1] += all(p + q >= 2 * m - 1e-5 for p, m, q in zip(v, v[1:], v[2:]))
dit(ok == [150, 150], "concave puis convexe, 150 problèmes")
ach = lambda p: max((resoudre((q, 70, 80))[1] - F(p) * q, q) for q in range(101)); dit([ach(p) for p in (F(3, 2), 3)] == [(175, 70), (105, 35)], "achats du cours")
# exercices
dit([resoudre((u, 70, 80))[1] for u in (20, 50, 90, 30, 45)] == [120, 240, 280, 180, 230], "ex 1"); H = lambda k: resoudre((40, k, 80)); dit(all(H(k)[:2] == (((k, 0, 0), 4 * k) if k <= 40 else ((80 - k, 0, k - 40), 80 + 2 * k) if k <= 80 else ((0, 0, 40), 240)) for k in range(0, 121, 4)), "ex 2 et 5")
dit(all(resoudre(c=(F(k, 2), 9, 6))[1] == max(210, 180 + 5 * k, 20 * k) for k in range(25)), "ex 3"); dit((eau((0, 15, 10)), gn((0, 15, 10))) == (50, 195) and (eau((0, 0, 35)), gn((0, 0, 35))) == (70, 210), "ex 4"); dit(all(resoudre(c=(4, F(k, 2), 6))[1] == max(220, 120 + 5 * k, 10 * k) for k in range(41)) and etat([1, 2, 5], c=(4, 11, 6))[2] == [4, 1, 0], "ex 6")
L = balayer(FIN, B, (1, 2, 0), F(0), None); dit(rés(L)[0] == (0, 40, (220, 6)) and L[0][3] == [(10, 0), (30, 1), (40, -1)], "ex 7"); dit([ach(p) for p in (1, 4)] == [(210, 70), (70, 35)] and max(resoudre((q, 70, 80))[1] - 7 * q for q in range(101)) == 0 and all(resoudre((q, 70, 80))[1] - 2 * q == 140 for q in range(35, 71)), "ex 8")
Q = [(10, 0), (9, 4), (7, 7), (4, 9), (0, 10)]; dit([F(p[0] - q[0], q[1] - p[1]) for p, q in zip(Q, Q[1:])] == [F(1, 4), F(2, 3), F(3, 2), 4], "ex 10"); dit(all(resoudre((u, k, 80))[1] == min(6 * u, 2 * u + 2 * k, 4 * k, 2 * k + 160, 480) for u in range(0, 161, 20) for k in range(0, 261, 20)) and resoudre((100, 120, 80))[1] == 400 and gn((40, 0, 40)) == 400, "ex 12"); bilan()
