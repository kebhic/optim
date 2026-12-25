"""Rejoue les codes du chapitre 5 et recalcule ses nombres.   python volumes/LIN/code/controler_05.py"""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from rejeu import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_05 import *
from figures_03 import simplexe
rejouer("05-simplexe-revise.qmd"); H = Fr(1, 2); I3 = [[1, 2, 1, 1, 0, 0], [1, 3, 2, 0, 1, 0], [1, 3, 1, 0, 0, 1]]
mul = lambda P, Q: [[sum(p * q for p, q in zip(r, k)) for k in zip(*Q)] for r in P]; vec = lambda P, v: [sum(p * q for p, q in zip(r, v)) for r in P]; prix = lambda c, V: vec(list(zip(*V)), c); net = lambda g, y, a: g - sum(p * q for p, q in zip(y, a)); Id = lambda m: [[int(i == j) for j in range(m)] for i in range(m)]
L = revise(A, B, G); T, _ = simplexe(A, B, G); V3 = [[2, -1, 0], [-1, 1, 0], [-1, 0, 1]]
dit(len(L) == len(T) == 4 and all(e[0] == list(t[0]) and [r[3:6] for r in t[4][:3]] == e[1] and [-v for v in t[4][3][3:6]] == e[3] and t[2] == e[4] for e, t in zip(L, T)), "l'inverse et les prix sont sous les écarts, à chaque pas")
dit([e[6] for e in L[:3]] == [[2, 3, 3], [H, H, -H], [1, -1, -1]] and [e[7] for e in L[:3]] == [0, 1, 0] and L[2][1] == [[2, -1, 0], [-3, 2, 0], [-3, 1, 1]] and L[3][1] == V3 and L[3][2] == [10, 30, 40], "trois pas")
def E(d, s): M = [[Fr(v) for v in r] for r in Id(len(d))]; [M[i].__setitem__(s, Fr(1) / d[s] if i == s else -Fr(d[i]) / d[s]) for i in range(len(d))]; return M
E1, E2, E3 = (E(e[6], e[7]) for e in L[:3]); dit(E1 == L[1][1] and E2 == [[1, -1, 0], [0, 2, 0], [0, 1, 1]] and E3 == [[1, 0, 0], [1, 1, 0], [1, 0, 1]] and mul(E2, E1) == L[2][1] and mul(E3, mul(E2, E1)) == V3, "ex 5, produit E3 E2 E1")
dit((tableau(3, 3), compte(3, 3, 3), tableau(50, 5000), compte(50, 5000, 4), compte(50, 5000, 50)) == (28, 34, 257601, 22801, 255101) and 11 < 257601 / 22801 < 11.5, "comptes"); y = [2, 2, 0]
dit(net(5, y, (1, 2, 1)) == -1 and net(7, y, (2, 1, 2)) == 1 and vec(V3, (2, 1, 2)) == [3, -1, 0] and abs(-linprog([-4, -9, -6, -7], [[1, 2, 1, 2], [1, 3, 2, 1], [1, 3, 1, 2]], B).fun - 220 - 10 / 3) < 1e-9, "compote et soupe"); dit(mul([[1, 0, 0], [1, 1, 0], [1, 0, 1]], [[1, 1, 0], [0, 1, 0], [0, 0, 1]]) == [[1, 1, 0], [1, 2, 0], [1, 1, 1]], "LU du cours")
h = np.random.default_rng(6); ok = 0 # le théorème de mise à jour, au hasard
for _ in range(300):
    M = [[Fr(int(v)) for v in r] for r in h.integers(-4, 5, (4, 4))]
    if abs(np.linalg.det(np.array(M, float))) < .5: ok += 1; continue
    V = [[Fr(v) for v in r] for r in Id(4)]; C = [r[:] for r in V]; dt = Fr(1)
    for k in range(4): # on remplace les colonnes de l'identité une à une
        d = vec(V, [r[k] for r in M]); s = k
        if d[s] == 0: break
        V = mul(E(d, s), V); dt *= d[s]; [C[i].__setitem__(s, M[i][k]) for i in range(4)]
        if mul(V, C) != Id(4) or abs(float(dt) - np.linalg.det(np.array(C, float))) > 1e-6: break
    else: ok += 1; continue
    ok += d[s] == 0
dit(ok == 300, "mise à jour et déterminant, 300 matrices")
# exercices
V = [[1, 0, 0], [-1, 1, 0], [-1, 0, 1]]; y = prix([4, 0, 0], V); dit(mul(V, [[1, 0, 0], [1, 1, 0], [1, 0, 1]]) == Id(3) and vec(V, B) == [40, 30, 40] and y == [4, 0, 0] and net(9, y, (2, 3, 3)) == 1 and net(6, y, (1, 2, 1)) == 2 and vec(V, (1, 2, 1)) == [1, 1, 0] and pivoter([[Fr(v) for v in r] for r in V], [1, 1, 0], 1) == V3, "ex 1 et 2")
y = [2, 2, 0]; dit([net(g, y, a) for g, a in ((5, (1, 1, 2)), (5, (1, 2, 1)), (8, (3, 1, 1)))] == [1, -1, 0], "ex 3"); K = revise([[1, 2], [3, 14]], [40, 168], [300, 800]); F7 = lambda a, b: Fr(a, b)
dit(K[1][1] == [[1, F7(-1, 7)], [0, F7(1, 14)]] and K[1][2] == [16, 12] and K[1][3] == [0, F7(400, 7)] and K[1][4][0] == F7(900, 7) and K[1][6] == [F7(4, 7), F7(3, 14)] and K[2][1] == [[F7(7, 4), F7(-1, 4)], [F7(-3, 8), F7(1, 8)]] and K[2][2] == [28, 6] and K[2][3] == [225, 25] and len(K) == 3, "ex 4")
d = vec(V3, (1, 1, 2)); W = pivoter([[Fr(v) for v in r] for r in V3], d, 0); y = prix([5, 6, 0], W); dit(d == [1, 0, 1] and W == [[2, -1, 0], [-1, 1, 0], [-3, 1, 1]] and vec(W, B) == [10, 30, 30] and y == [4, 1, 0] and [net(4, y, (1, 1, 1)), net(9, y, (2, 3, 3))] == [-1, -2], "ex 6")
dit(tableau(20, 1000) == 21441 and compte(20, 1000, 3) == 3501 and compte(20, 1000, 10) * 2 < 21441 < compte(20, 1000, 11) * 2, "ex 7"); dit(vec(V3, (45, 70, 80)) == [20, 25, 35] and vec(V3, (35, 70, 80))[0] == 0 and vec(V3, (70, 70, 80))[1:] == [0, 10] and abs(-linprog([-4, -9, -6], A, [45, 70, 80]).fun - 230) < 1e-9, "ex 8")
dit(mul([[1, 0, 0], [3 * H, 1, 0], [3 * H, -1, 1]], [[2, 1, 0], [0, H, 0], [0, 0, 1]]) == [[2, 1, 0], [3, 2, 0], [3, 1, 1]], "ex 9"); dit([round(np.linalg.det(np.array([[I3[i][j] for j in e[0]] for i in range(3)], float))) for e in L] == [1, 2, 1, 1], "ex 11")
RC = [(u, w) for u in (1, 2, 3) for w in (1, 2, 3)]; g = lambda u, w: 2 + u + 2 * w; y1, y2, y3 = [2, 2, 0], prix([4, 7, 0], V3), prix([5, 7, 0], V3); dit(y2 == [1, 3, 0] and y3 == [3, 2, 0] and all(net(g(*q), y1, (*q, 1)) == 2 - q[0] and net(g(*q), y2, (*q, 1)) == 2 - q[1] and net(g(*q), y3, (*q, 1)) == 2 - 2 * q[0] for q in RC) and vec(V3, (1, 2, 1)) == [0, 1, 0] and vec(V3, (1, 1, 1)) == [1, 0, 0], "ex 12, les prix")
r = linprog([-v for v in G] + [-g(*q) for q in RC], [list(A[0]) + [q[0] for q in RC], list(A[1]) + [q[1] for q in RC], list(A[2]) + [1] * 9], B); dit(abs(-r.fun - 260) < 1e-9 and [net(4, y3, (1, 1, 1)), net(9, y3, (2, 3, 3)), net(6, y3, (1, 2, 1))] == [-1, -3, -1], "ex 12, gain 260"); bilan()
