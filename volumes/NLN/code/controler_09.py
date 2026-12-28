"""Rejoue les codes du chapitre 9 et recalcule ses nombres.   python volumes/NLN/code/controler_09.py"""
import re, sys
from fractions import Fraction as F
from math import log, sqrt
from pathlib import Path
from rejeu import *
from scipy.optimize import linprog, minimize
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from niveaux import DEUX, UNE, barriere, conserverie2, f, limite, np, pentes
rejouer("09-barrieres.qmd"); q = (V / "chapitres/09-barrieres.qmd").read_text(encoding="utf8"); eq = lambda a, b, n=2: abs(float(a) - b) <= .5001 * 10 ** -n; nb = lambda s: float(s.replace(",", ".").replace("−", "-").replace(" ", "")); dec = lambda s: len(s.split(",")[1]) if "," in s else 0; pareil = lambda s, v: abs(nb(s) - v) <= .501 * 10 ** -dec(s)
T = re.findall(r"\| ([\d,]+) \| \(([\d,]+) ; ([\d,]+)\) \| ([\d,]+) \| ([\d,]+) \| ([\d,]+) \|", q); ok = len(T) == 4
for t in T: p, m, _, _ = barriere(nb(t[0])); ok &= pareil(t[1], p[0]) and pareil(t[2], p[1]) and pareil(t[3], 10 - 3 * p[0] - 2 * p[1]) and pareil(t[4], m[0]) and pareil(t[5], f(*p))
dit(ok, "tableau du chemin central"); S = np.geomspace(10, 1e-4, 20); dit(all(0 < f(*barriere(t)[0]) - 14 <= t for t in S) and eq(f(*barriere(.1)[0]) - 14, .098, 3), "garantie, une limite"); dit(eq(barriere(10)[3], 6, 0) and eq(barriere(.001)[3], 6042, 0), "rapport des courbures"); p, K = (1., 1.), []
for t in (10, 1, .1, .01, .001, 1e-4): p, _, k, _ = barriere(t, p=p, tol=1e-8); K.append(k)
dit(min(K) == 3 and max(K) == 7, f"étapes de Newton : {K}")
T = re.findall(r"\| ([\d,]+) \| \(([\d,]+) ; ([\d,]+)\) \| ([\d,]+) ; ([\d,]+) \| ([\d,]+) \| ([\d,]+) \|", q); ok = len(T) == 4; b = f(1.6, 2.6)
for t in T: p, m, _, _ = barriere(nb(t[0]), DEUX); ok &= pareil(t[1], p[0]) and pareil(t[2], p[1]) and pareil(t[3], m[0]) and pareil(t[4], m[1]) and pareil(t[5], f(*p) - b) and nb(t[6]) == 2 * nb(t[0]) and f(*p) - b <= 2 * nb(t[0])
dit(ok, "tableau à deux limites"); X = lambda t: (1 + sqrt(1 + 2 * t)) / 2; T = re.findall(r"\n\| ([\d,]+) \| ([\d,]+) \| ([\d,]+) \| ([\d,]+) \| ([\d,]+) \|(?=\n)", q); dit(len(T) == 3 and all((nb(t[1]), nb(t[2]), nb(t[3]), nb(t[4])) == (X(nb(t[0])), X(nb(t[0])) - 1, 2 * X(nb(t[0])), X(nb(t[0])) ** 2 - 1) for t in T), "chemin à la main")
g = lambda x, t: 2 * x - t / (x - 1); h = lambda x, t: 2 + t / (x - 1) ** 2; dit(eq(g(1.25, .01), 2.46) and eq(h(1.25, .01), 2.16) and eq(1.25 - g(1.25, .01) / h(1.25, .01), .11) and eq(g(1.25, .3) / h(1.25, .3), .19) and eq(1.25 - g(1.25, .3) / h(1.25, .3), 1.06), "saut de Newton")
def pd(x, m, s, t, k, r): d = (t - m * s) / (r * m + k * s); return d, x + d, m + k * d, s + r * d
d, x, m, s = pd(2, 4, 1, .4, 2, 1); dit(eq(d, -.6, 9) and eq(x, 1.4, 9) and eq(m, 2.8, 9) and eq(m * s, 1.12, 9), "premier pas"); d, x, m, s = pd(x, m, s, .112, 2, 1); dit(eq(d, -.28, 9) and eq(x, 1.12, 9) and eq(m, 2.24, 9) and eq(m * s, .27), "deuxième pas")
A = np.array([[1, 2, 1], [1, 3, 2], [1, 3, 1.]]); c = np.array([4, 9, 6.]); b = np.array([40, 70, 80.]); r = linprog(-c, A, b); dit(np.allclose(r.x, [10, 0, 30]) and eq(-r.fun, 220, 6) and np.allclose(r.ineqlin.marginals, [-2, -2, 0]), "la conserverie"); L = {a: ([float(v) for v in p.split()], [float(v) for v in y.split()], float(w)) for a, p, y, w in re.findall(r"\n(\d+) plan \[([\d. ]+)\] prix \[([\d. ]+)\] gain ([\d.]+)", q)}; T = re.findall(r"\| (\d) \| \(([\d,]+) ; ([\d,]+) ; ([\d,]+)\) \| \(([\d,]+) ; ([\d,]+) ; ([\d,]+)\) \| ([\d,]+) \|", q); dit(len(T) == 6 and all([nb(v) for v in t[1:4]] == L[t[0]][0] and [nb(v) for v in t[4:7]] == L[t[0]][1] and nb(t[7]) == L[t[0]][2] for t in T), "tableau de la conserverie"); N = dict(re.findall(r"(\d+) variables : (\d+) étapes", q)); T = re.findall(r"\n\| (\d+) \| (\d+) \|(?=\n)", q); dit(dict(T) == N and len(N) == 4, "tableau des grands problèmes"); dit(np.allclose(conserverie2(.001), [10, 30], atol=.01), "chemin à deux produits")
# théorèmes sur des cas au hasard : quadratique convexe, limites linéaires
ok = dict(garantie=1, produit=1, monotone=1)
for n in range(60):
    r = np.random.default_rng(n); d, k = 3, int(r.integers(1, 5)); M = r.normal(size=(d, d)); H = M @ M.T + np.eye(d); h_ = r.normal(size=d) * 4; A = r.normal(size=(k, d)); b = r.uniform(.05, 1, k); val = lambda p: p @ H @ p / 2 + h_ @ p; best = minimize(val, np.zeros(d), jac=lambda p: H @ p + h_, method="SLSQP", constraints={"type": "ineq", "fun": lambda p: b - A @ p, "jac": lambda p: -A}, options={"ftol": 1e-15, "maxiter": 500}).fun; p = np.zeros(d); avant = np.inf
    for t in (3, .3, .03):
        B = lambda p: val(p) - t * np.log(b - A @ p).sum() if (b - A @ p).min() > 0 else np.inf
        for _ in range(200):
            s = b - A @ p; g_ = H @ p + h_ + A.T @ (t / s); D = -np.linalg.solve(H + (A.T * (t / s ** 2)) @ A, g_); u = 1.
            if -g_ @ D < 1e-12: break
            while B(p + u * D) > B(p) + 1e-4 * u * (g_ @ D) + 1e-13: u /= 2
            p = p + u * D
        s = b - A @ p; ok["garantie"] &= -1e-7 <= val(p) - best <= k * t + 1e-7; ok["produit"] &= np.allclose(H @ p + h_ + A.T @ (t / s), 0, atol=1e-4); ok["monotone"] &= val(p) <= avant + 1e-9; avant = val(p)
for a, u in ok.items(): dit(bool(u), f"résultat « {a} » sur des cas au hasard")
# exercices
dit((X(12), 2 * X(12), X(12) ** 2 - 1) == (3, 6, 8) and eq(X(.22), 1.1, 9) and eq(1.1 ** 2 - 1, .21, 9) and 6 * 2 == 12 and eq(2.2 * .1, .22, 9), "ex 2"); dit(5 * 1e-4 <= .001 < 5 * 1e-3, "ex 3"); dit(.95 * .25 == .2375 and eq(X(.01), 1.005, 3) and eq(1.0125 - X(.01), .0075, 4) and eq(1.25 - X(.01), .245, 3), "ex 5"); d, x, m, s = pd(0, 6, 1, .6, -2, -1); dit(eq(d, .675, 9) and eq(m, 4.65, 9) and eq(s, .325, 9) and eq(m * s, 1.511, 3), "ex 6, premier pas"); d, x, m, s = pd(x, m, s, m * s / 10, -2, -1); dit(eq(d, .257, 3) and eq(x, .932, 3) and eq(m, 4.137, 3) and eq(s, .068, 3) and eq(m * s, .28), "ex 6, deuxième pas"); dit(eq(.01 / .488, .0205, 4) and eq(.01 / 2.377, .0042, 4), "ex 7")
p, y = (9, 1, 28), (F(21, 10), 2, F(1, 20)); A = [[1, 2, 1], [1, 3, 2], [1, 3, 1]]; dit([sum(a * v for a, v in zip(l, p)) for l in A] == [39, 68, 40] and 36 + 9 + 168 == 213 and [sum(y[i] * A[i][j] for i in range(3)) for j in range(3)] == [F(415, 100), F(1035, 100), F(615, 100)] and 40 * y[0] + 140 + 80 * y[2] == 228, "ex 8"); u = F(1, 6); dit(3 * (3 - u) + 2 * (1 - u) - 10 == 1 - 5 * u == u, "ex 9"); Z = lambda t: (1 - 2 * t + sqrt(1 + 4 * t * t)) / 2; dit(eq(Z(.1), .910, 3) and eq(1 - Z(.1), .090, 3) and abs(Z(1e5) - .5) < 1e-4 and all(abs(-1 - t / Z(t) + t / (1 - Z(t))) < 1e-9 for t in (.1, 1, 5)), "ex 12")
js = (V.parents[1] / "commun/essai-barriere.js").read_text(encoding="utf8"); dit("MURS = [[3, 2, 10], [1, 0, 1.6]]" in js and eq(1.6 + 5.2 + 32 / 4.16, f(1.6, 2.6), 9), "données de l'essai interactif"); bilan()
