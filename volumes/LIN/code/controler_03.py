"""Rejoue les codes du chapitre 3 et recalcule ses nombres.   python volumes/LIN/code/controler_03.py"""
import sys
from math import comb
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from rejeu import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_03 import *
rejouer("03-simplexe.qmd")
H = Fr(1, 2); L, s = simplexe(A, B, G); tab = lambda e: [[str(v) for v in t_] for t_ in e[4]]; F = lambda *l_: [[str(Fr(v)) for v in t_] for t_ in l_]
dit(tab(L[1]) == F((H, 1, H, H, 0, 0, 20), (-H, 0, H, -3 * H, 1, 0, 10), (-H, 0, -H, -3 * H, 0, 1, 20), (-H, 0, 3 * H, -9 * H, 0, 0, -180)), "tableau 2")
dit(tab(L[2]) == F((1, 1, 0, 2, -1, 0, 10), (-1, 0, 1, -3, 2, 0, 20), (-1, 0, 0, -3, 1, 1, 30), (1, 0, 0, 0, -3, 0, -210)), "tableau 3"); dit(tab(L[3]) == F((1, 1, 0, 2, -1, 0, 10), (0, 1, 1, -1, 1, 0, 30), (0, 1, 0, -1, 0, 1, 40), (0, -1, 0, -2, -2, 0, -220)), "tableau 4")
dit([plan(e, 3) for e in L] == [(0, 0, 0), (0, 20, 0), (0, 10, 20), (10, 0, 30)] and s == "optimal" and len(L) == 4, "trois pas"); D, _ = simplexe(A, (40, 60, 80), G); dit([e[3] for e in D] == [0, 180, 180, 200] and plan(D[-1], 3) == (20, 0, 20), "60 heures : 0, 180, 180, 200")
C, s = simplexe(*CYC); bl, sb = simplexe(*CYC, regle="bland"); dit(s == "cycle" and len(C) == 7 and all(e[3] == 0 for e in C) and sb == "optimal" and len(bl) == 8 and plan(bl[-1], 4) == (1, 0, 1, 0) and bl[-1][3] == 1, "six pas pour tourner en rond, sept pas avec Bland"); entre = [(set(b[0]) - set(a[0])).pop() for a, b in zip(C, C[1:])]; eb = [(set(b[0]) - set(a[0])).pop() for a, b in zip(bl, bl[1:])]; dit(entre[:5] == eb[:5] and entre[5] == 5 and eb[5] == 0 and all(6 in e[0] for e in C), "cinq pas communs, puis x1 au lieu de e2")
K, _ = simplexe(*KM); dit([int(e[3]) for e in K] == [0, 20, 30, 50, 75, 95, 105, 125] and len(simplexe(*KM, premier=2)[0]) == 2 and 1.1e15 < 2**50 < 1.2e15, "le cube : huit sommets"); km = lambda n: ([[2**(i - j + 1) if j < i else int(i == j) for j in range(n)] for i in range(n)], [5**(i + 1) for i in range(n)], [2**(n - j - 1) for j in range(n)]); dit(all(len(simplexe(*km(n), borne=300)[0]) == 2**n for n in range(1, 8)), "2^n - 1 pas, n de 1 à 7")
def pas(A, b, c):
    m, n = A.shape; T = np.zeros((m + 1, n + m + 1)); T[:m, :n] = A; T[:m, n:n + m] = np.eye(m); T[:m, -1] = b; T[m, :n] = c; k = 0
    while True:
        j = T[m, :-1].argmax()
        if T[m, j] < 1e-9: return k, -T[m, -1]
        r = np.where(T[:m, j] > 1e-9, T[:m, -1] / np.where(T[:m, j] > 1e-9, T[:m, j], 1), np.inf); i = r.argmin(); T[i] /= T[i, j]; f = T[:, j].copy(); f[i] = 0; T -= np.outer(f, T[i]); k += 1
g = np.random.default_rng(3); R = []; ok = 0
for n in (3, 10, 30, 50, 100):
    Q = []
    for _ in range(100): M = g.integers(1, 10, (n, n)).astype(float); b = g.integers(50, 200, n).astype(float); c = g.integers(1, 10, n).astype(float); k, v = pas(M, b, c); Q.append(k); ok += abs(v + linprog(-c, M, b).fun) < 1e-6
    R.append((n, round(np.mean(Q), 1), max(Q)))
dit([r for r in R if r[0] != 50] == [(3, 1.7, 4), (10, 3.8, 11), (30, 9.4, 18), (100, 26.9, 59)] and ok == 500, f"nombre de pas, 500 problèmes {R}"); dit(f"{comb(60, 30):.1e}" == "1.2e+17" and f"{comb(200, 100):.1e}" == "9.1e+58", "nombre de bases")
# exercices
S2, _ = simplexe(A, B, G, premier=2); dit(tab(S2[1]) == F((H, H, 0, 1, -H, 0, 5), (H, 3 * H, 1, 0, H, 0, 35), (H, 3 * H, 0, 0, -H, 1, 45), (1, 0, 0, 0, -3, 0, -210)) and len(S2) == 3, "ex 2"); X, _ = simplexe([[1, 2], [3, 14]], [40, 168], [300, 800]); dit(tab(X[1]) == F((Fr(4, 7), 0, 1, Fr(-1, 7), 16), (Fr(3, 14), 1, 0, Fr(1, 14), 12), (Fr(900, 7), 0, 0, Fr(-400, 7), -9600)) and tab(X[2]) == F((1, 0, Fr(7, 4), Fr(-1, 4), 28), (0, 1, Fr(-3, 8), Fr(1, 8), 6), (0, 0, -225, -25, -13200)), "ex 3 et 5")
X, s = simplexe([[-1, 1], [1, -2]], [2, 4], [1, 1]); dit(s == "sans limite" and X[-1][3] == 4 and X[-1][2][1] == 3, "ex 4"); r = linprog([-4, -9, -6, -7], [[1, 2, 1, 2], [1, 3, 2, 1], [1, 3, 1, 2]], B); dit(abs(-r.fun - 220 - 10 / 3) < 1e-9 and abs(r.x[3] - 10 / 3) < 1e-9 and abs(r.x[2] - 100 / 3) < 1e-9, "ex 6")
Y = [Fr(-v) for v in (0, 1, 0, 2, 2, 0)]; lig = [Fr(v, 3) for v in (1, 1, 0, 2, -1, 0)]; dit([y - v for y, v in zip(Y, lig)] == [Fr(-1, 3), Fr(-4, 3), 0, Fr(-8, 3), Fr(-5, 3), 0], "ex 6, gains nets"); X, _ = simplexe(A, B, (4, 10, 6)); dit(X[-1][3] == 220 and simplexe(A, B, (4, 10, 6), premier=2)[0][-1][3] == 220, "ex 7")
X, _ = simplexe([[1, 0], [4, 1]], [5, 25], [2, 1]); dit([plan(e, 2) for e in X] == [(0, 0), (5, 0), (5, 5), (0, 25)] and [e[3] for e in X] == [0, 10, 15, 25] and len(simplexe([[1, 0], [4, 1]], [5, 25], [2, 1], premier=1)[0]) == 2, "ex 9"); X, _ = simplexe([[2, 1]], [2], [3, 2]); dit([plan(e, 2) for e in X] == [(0, 0), (1, 0), (0, 2)] and X[-1][3] == 4, "ex 11")
y = (0, 18, 1); dit([sum(q * r[j] for q, r in zip(y, CYC[0])) for j in range(4)] == [10, -27, -9, 18], "ex 12"); bilan()
