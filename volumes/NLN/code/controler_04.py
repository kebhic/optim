"""Rejoue les codes du chapitre 4 et recalcule ses nombres.   python volumes/NLN/code/controler_04.py"""
import re, sys
from fractions import Fraction as F
from math import exp, log, sqrt
from pathlib import Path
from rejeu import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from niveaux import VENTES, bfgs, courbures, f, gauss_newton, newton, np, pentes
rejouer("04-quasi-newton.qmd"); q = (V / "chapitres/04-quasi-newton.qmd").read_text(encoding="utf8"); eq = lambda a, b, n=2: round(float(a), n) == b; nb = lambda s: float(s.replace(",", ".").replace("−", "-").replace(" ", "")); err = lambda p: max(abs(p[0] - 4), abs(p[1] - 2))
g = lambda x: 1 - 16 / x ** 2; a, b = 3., 3.5; L = [b]
for _ in range(4): a, b = b, b - g(b) * (b - a) / (g(b) - g(a)); L.append(b)
dit(eq(g(3), -.778, 3) and eq(g(3.5), -.306, 3) and eq((g(3.5) - g(3)) / .5, .943, 3) and [round(v, 4) for v in L[1:4]] == [3.8245, 3.968, 3.9979] and eq(L[4], 3.999975, 6), "sécante"); E = [abs(v - 4) for v in L]; dit([f"{v:.2g}" for v in E] == ["0.5", "0.18", "0.032", "0.0021", "2.5e-05"] and all(abs(E[k + 1] / E[k] / E[k - 1] - .375) < .02 for k in (2, 3)), "erreurs de la sécante, 3/8 du produit")
def maj(B, s, y):
    r = s[0] * y[0] + s[1] * y[1]; M = [[(i == j) - s[i] * y[j] / r for j in (0, 1)] for i in (0, 1)]; N = [[sum(M[i][k] * B[k][j] for k in (0, 1)) for j in (0, 1)] for i in (0, 1)]
    return [[sum(N[i][k] * M[j][k] for k in (0, 1)) + s[i] * s[j] / r for j in (0, 1)] for i in (0, 1)], M, r
fois = lambda B, v: tuple(B[i][0] * v[0] + B[i][1] * v[1] for i in (0, 1)); I = [[F(1), F(0)], [F(0), F(1)]]
s = (F(1), F(-1)); g0 = pentes(F(2), F(4)); g1 = pentes(F(3), F(3)); y = (g1[0] - g0[0], g1[1] - g0[1]); B, M, r = maj(I, s, y); dit(g1 == (F(-5, 27), F(22, 27)) and y == (F(22, 27), F(-5, 27)) and r == 1 and M == [[F(5, 27)] * 2, [F(22, 27)] * 2] and B == [[F(779, 729), F(-509, 729)], [F(-509, 729), F(1697, 729)]] and fois(B, y) == s, "mise à jour à la main"); d = fois(B, g1); dit((eq(-d[0], .77), eq(-d[1], -2.03), 779 * 22 + 509 * 5, 729 * 27) == (True, True, 19683, 19683) and eq(f(3, 3), 12.56), "direction suivante")
T = re.findall(r"\| (\d) \| \(([\d,]+) ; ([\d,]+)\) \| ([\d,]+) \| ([\d,−]+) ; ([\d,−]+) ; ([\d,−]+) \|", q); P = bfgs((2, 4)); dit(len(T) == len(P) == 6 and all(abs(nb(t[1]) - p[0]) < .0051 and abs(nb(t[2]) - p[1]) < .0051 and abs(nb(t[3]) - f(*p)) < 6e-5 and all(abs(nb(u) - v) < .0051 for u, v in zip(t[4:], (B[0, 0], B[0, 1], B[1, 1]))) for t, (p, B, _) in zip(T, P)), "tableau de BFGS"); dit(np.allclose(np.linalg.inv([[.5, .5], [.5, 2]]), [[8 / 3, -2 / 3], [-2 / 3, 2 / 3]]), "inverse de la hessienne")
dit([len(bfgs(z)) - 1 for z in ((8, 4), (1, 1), (9, .5))] == [9, 11, 8] and [len(newton(z, 40, True)) - 1 for z in ((8, 4), (1, 1), (9, .5))] == [4, 7, 6], "étapes de BFGS")
G = gauss_newton(); T = re.findall(r"\| (\d) \| ([\d,]+) \| ([\d,]+) \| ([\d, ]+) \|", q)[1:]; dit(len(T) == 5 and all(abs(nb(t[1]) - a) < .0051 and abs(nb(t[2]) - b) < 6e-4 and abs(nb(t[3]) - c) < .0051 for t, (a, b, c) in zip(T, G)), "tableau de Gauss-Newton"); a, b, c = G[-1]; X, Y = np.array(VENTES, float).T; J = np.c_[1 - np.exp(-b * X), a * X * np.exp(-b * X)]; se = np.sqrt(np.diag(np.linalg.inv(J.T @ J)) * c / 3); dit(eq(se[0], 1.6, 1) and eq(log(2) / b, 1.4, 1) and eq(a, 101, 0), "erreur type et demi-chemin")
dit(min(np.sum((A * (1 - np.exp(-B_ * X)) - Y) ** 2) for A in np.arange(60, 140, .5) for B_ in np.arange(.1, 1.2, .005)) >= c - 1e-9, "4,14 est le minimum, sur une grille")
ok = dict(secante=1, courbures=1, signe=1, wolfe=1, lbfgs=1, inverse=1, gauss=1)
for n in range(300):
    r = np.random.default_rng(n); d = int(r.integers(2, 6)); Q = np.linalg.qr(r.normal(size=(d, d)))[0]; B = Q @ np.diag(r.uniform(.1, 9, d)) @ Q.T; s, y, h = r.normal(size=(3, d)); m = s @ y; I = np.eye(d); U = lambda B: (I - np.outer(s, y) / m) @ B @ (I - np.outer(y, s) / m) + np.outer(s, s) / m
    C = U(B); ok["secante"] &= np.allclose(C @ y, s); ok["signe"] &= (np.linalg.eigvalsh(C)[0] > 0) == (m > 0); ok["courbures"] &= m < 0 or np.linalg.eigvalsh(C)[0] > 0; a = s @ h / m; w = h - a * y; ok["lbfgs"] &= np.allclose(U(I) @ h, w + (a - y @ w / m) * s); A = np.linalg.inv(B); ok["inverse"] &= np.allclose((A + np.outer(y, y) / m - A @ np.outer(s, s) @ A / (s @ A @ s)) @ C, I, atol=1e-6 * (1 + np.abs(C).max()))
    J = r.normal(size=(d + 2, d)); e = r.normal(size=d + 2); u = np.linalg.solve(J.T @ J, -J.T @ e); ok["gauss"] &= np.isclose(J.T @ e @ u, -(J @ u) @ (J @ u))
for x in ((2., 4.), (8., 4.), (1., 1.)):
    g0 = np.array(pentes(*x)); v = -g0
    for t in np.linspace(.001, .05, 30):
        g1 = np.array(pentes(x[0] + t * v[0], x[1] + t * v[1])); ok["wolfe"] &= g1 @ v < .9 * (g0 @ v) or t * v @ (g1 - g0) > 0
for a, z in ok.items(): dit(bool(z), f"résultat « {a} » sur des cas au hasard")
# exercices
h = lambda x: x * x - 10; u = 3.5 - h(3.5) * .5 / (h(3.5) - h(3)); w = u - h(u) * (u - 3.5) / (h(u) - h(3.5)); dit(eq(u, 3.1538, 4) and eq(w, 3.1618, 4) and eq(sqrt(10) - u, .0084, 4) and eq(sqrt(10) - w, .0004, 4) and eq(-h(u), .0533, 4) and eq((h(3.5) - h(u)) / (3.5 - u), 6.654, 3), "ex 1"); dit(fois([[2, 1], [1, 3]], (1, 1)) == (3, 4) and fois([[2, 1], [1, 3]], (1, 0)) == (2, 1), "ex 2"); dit(5000 ** 2 * 8 == 2e8 and 2 * 10 * 5000 * 8 == 8e5 and 200000 ** 2 == 4e10, "ex 3 et 4")
s = (F(-9, 5), F(-9, 5)); y = (F(-9, 5), F(-81, 5)); B, M, r = maj(I if False else [[F(1), F(0)], [F(0), F(1)]], s, y); d = tuple(-v for v in fois(B, (F(36, 5), F(-36, 5)))); dit(r == F(324, 10) and M == [[F(9, 10), F(-9, 10)], [F(-1, 10), F(1, 10)]] and B == [[F(172, 100), F(-8, 100)], [F(-8, 100), F(12, 100)]] and d == (F(-1296, 100), F(144, 100)) and (F(36, 5) + F(5, 9) * d[0], F(-4, 5) + F(5, 9) * d[1]) == (0, 0), "ex 5"); t = F(17, 27); c = -1 - t * t; dit(eq(t * t, .396, 3) and eq(t + c, -.767, 3) and eq(t - c, 2.026, 3), "ex 6")
p = np.array([1, 2, 4.]); z = np.array([100, 52, 24.]); k = np.polyfit(np.log(p), np.log(z), 1); v = np.array([exp(k[1]), -k[0]]); dit(eq(v[0], 102.0, 1) and eq(v[1], 1.03), "ex 7, logarithmes")
for _ in range(9): m = v[0] * p ** -v[1]; J = np.c_[p ** -v[1], -m * np.log(p)]; v = v - np.linalg.solve(J.T @ J, J.T @ (m - z))
dit(eq(v[0], 100.4, 1) and eq(v[1], .99), "ex 7, Gauss-Newton"); dit((1 + 4 + 9, 2 + 6 + 15) == (14, 23) and eq(23 / 14, 1.64), "ex 8"); s = (F(1), F(0)); y = (F(-1, 2), F(1, 5)); B, _, r = maj([[F(1), F(0)], [F(0), F(1)]], s, y); w = fois(B, y); dit(w == s and y[0] * w[0] + y[1] * w[1] == F(-1, 2) and np.linalg.eigvalsh(np.array(B, float))[0] < 0, "ex 9"); dit(1697 * 779 - 509 ** 2 == 1458 * 729 == 1062882 and 1 + F(22, 27) ** 2 - F(1, 2) == F(1697, 1458) and F(-110, 729) + F(1, 2) == F(509, 1458) and 1 + F(25, 729) - F(1, 2) == F(779, 1458), "ex 10"); dit(-96 / 4 ** 4 / 2 / (32 / 64) == -.375 and eq(.375 * E[1] * E[2], .0021, 4) and eq((1 + sqrt(5)) / 2, 1.62), "ex 11")
js = (V.parents[1] / "commun/essai-ventes.js").read_text(encoding="utf8"); dit("V = [40, 62, 79, 86, 96]" in js and "T = [1, 2, 3, 4, 6]" in js and "DEPART = [80, 0.3]" in js and abs(G[-1][2] - 4.1406) < 5e-5, "données de l'essai interactif"); bilan()
