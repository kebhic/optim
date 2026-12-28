"""Rejoue les codes du chapitre 7 et recalcule ses nombres.   python volumes/NLN/code/controler_07.py"""
import re, sys
from fractions import Fraction as F
from math import log, sqrt
from pathlib import Path
from rejeu import *
from scipy.optimize import linprog, minimize, nnls
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from niveaux import c, f, laisser_choisir, limite, np, pentes
rejouer("07-kkt.qmd"); q = (V / "chapitres/07-kkt.qmd").read_text(encoding="utf8"); eq = lambda a, b, n=2: abs(float(a) - b) <= .5001 * 10 ** -n; nb = lambda s: float(s.replace(",", ".").replace("−", "-").replace(" ", "")); dec = lambda s: len(s.split(",")[1]) if "," in s else 0; pareil = lambda s, v: abs(nb(s) - v) <= .501 * 10 ** -dec(s); C = lambda L: f(*limite(L)[:2])
dit(pentes(F(2), F(2)) == (-3, -2) and f(2, 2) == 14 and f(4, 2) == 12 and np.allclose(laisser_choisir(1), (2, 2)) and np.allclose(limite(10), (2, 2, 1)), "réglage (2 ; 2) et prix 1"); g = np.linspace(.01, 3.32, 4000); dit(min(f(x, (10 - 3 * x) / 2) for x in g) >= 14 - 1e-9 and min(f(x, y) for x in g[::20] for y in np.linspace(.01, 5, 400) if 3 * x + 2 * y <= 10) >= 14 - 1e-9, "aucun point permis ne fait mieux")
T = re.findall(r"\| ([\d,]+) \| \(([\d,]+) ; ([\d,]+)\) \| ([\d,]+) \| ([\d,]+) \|", q); dit(len(T) == 7 and all(all(pareil(u, v) for u, v in zip(t[1:], (*limite(nb(t[0]))[:2], C(nb(t[0])), limite(nb(t[0]))[2]))) for t in T), "tableau des limites"); dit(eq(C(10) - C(10.1), .098, 3), "gain de 10 à 10,1"); S = np.linspace(7, 18, 23); dit(all(C(b) >= C(a) - limite(a)[2] * (b - a) - 1e-9 for a in S for b in S) and all(abs((C(a - 1e-4) - C(a + 1e-4)) / 2e-4 - limite(a)[2]) < 1e-3 for a in S), "le prix est une pente")
def deux(A, b):
    """Meilleur point par points de contact : essaie tous les cas, renvoie (point, prix)."""
    R = minimize(lambda p: f(*p), [1, 1], jac=lambda p: np.array(pentes(*p)), method="SLSQP", bounds=[(.1, None)] * 2, constraints={"type": "ineq", "fun": lambda p: b - A @ p, "jac": lambda p: -A}, options={"ftol": 1e-15}).x; k = b - A @ R < 1e-5; m = np.zeros(len(b)); m[k], e = nnls(A[k].T, -np.array(pentes(*R))); return R, m, e
R, m, e = deux(np.array([[3, 2.], [1, 0]]), np.array([10, 1.6])); dit(np.allclose(R, [1.6, 2.6], atol=1e-5) and eq(m[0], .48) and eq(m[1], 2.37) and e < 1e-5 and eq(f(*R), 14.49), "deux limites"); y = sqrt(16 / 1.6); dit(eq(y, 3.16) and eq(4.8 + 2 * y, 11.1, 1), "le chauffage seul"); R, m, e = deux(np.array([[3, 2.], [1, 0]]), np.array([10, 3.])); dit(np.allclose(m, [1, 0], atol=1e-4), "chauffage au plus 3")
dit(c(1, 1) == 5 and c(0, 2.5) == 3.75 and 3 * 2.5 - 5 == 2.5 and 2 * 2.5 - 5 == 0, "les deux machines"); x = np.linspace(-3, 3, 601); dit(max(a for a in x for b in (0, .01, .5) if b <= (1 - a) ** 3) <= 1 + 1e-12, "la pointe"); dit(20 * 100 + 50 * 20 == 3000 and F(2, 100) / 20 == F(1, 20) / 50 == F(1, 1000), "la famille")
E3 = [F(30), F(15), F(10)]; co = lambda E: sum(k * e * e / 2 for k, e in zip((1, 2, 3, 6), E)); dit(sum(E3) == 55 and co(E3) == 825 and eq(co([F(55, 3)] * 3), 1008, 0) and [k * e for k, e in zip((1, 2, 3), E3)] == [30] * 3 and 2 ** 20 > 1e6, "les trois usines")
# théorèmes, sur des cas au hasard : quadratique convexe et limites linéaires
ok = dict(suffit=1, necessaire=1, prix=1, farkas=1)
for n in range(120):
    r = np.random.default_rng(n); d, k = int(r.integers(2, 5)), int(r.integers(1, 5)); M = r.normal(size=(d, d)); H = M @ M.T + np.eye(d); h = r.normal(size=d) * 4; A = r.normal(size=(k, d)); b = r.uniform(.05, 1, k); val = lambda p: p @ H @ p / 2 + h @ p; G = lambda p: H @ p + h
    p = minimize(val, np.zeros(d), jac=G, method="SLSQP", constraints={"type": "ineq", "fun": lambda p: b - A @ p, "jac": lambda p: -A}, options={"ftol": 1e-15, "maxiter": 500}).x; t = b - A @ p < 1e-6; mu = np.zeros(k); e = np.linalg.norm(G(p))
    if t.any(): mu[t], e = nnls(A[t].T, -G(p))
    ok["necessaire"] &= e < 1e-4; Z = r.normal(size=(500, d)); Z = Z[(Z @ A.T <= b).all(1)]; ok["suffit"] &= all(val(z) >= val(p) - 1e-7 for z in Z); b2 = b + r.uniform(0, .5, k); p2 = minimize(val, np.zeros(d), jac=G, method="SLSQP", constraints={"type": "ineq", "fun": lambda p: b2 - A @ p, "jac": lambda p: -A}, options={"ftol": 1e-15, "maxiter": 500}).x; ok["prix"] &= val(p2) >= val(p) - mu @ (b2 - b) - 1e-6
    s = linprog(np.zeros(d), A_ub=np.vstack([A, h]), b_ub=np.r_[np.zeros(k), -1], bounds=[(None, None)] * d); ok["farkas"] &= (s.status == 2) == (nnls(A.T, -h)[1] < 1e-9)
for a, u in ok.items(): dit(bool(u), f"résultat « {a} » sur des cas au hasard")
# exercices
dit(2 * 2.05 ** 2 == 8.405 or eq(2 * 2.05 ** 2, 8.405, 6), "ex 1"); dit(pentes(1, 1) == (-31, -30), "ex 4"); x, y, m = limite(4, 1, 2); dit(np.allclose((x, y, m, f(x, y)), (2, 1, 7, 20)), "ex 5"); R, m, e = deux(np.array([[3, 2.], [0, 1]]), np.array([10, 1.5])); dit(np.allclose(R, [7 / 3, 1.5], atol=1e-5) and eq(f(*R), 14.48) and eq(m[0], .973, 3) and eq(m[1], 2.15) and eq(sqrt(32 / 1.5), 4.62) and eq(3 * sqrt(32 / 1.5) + 3, 16.9, 1) and eq(pentes(*R)[0], -2.918, 3) and eq(pentes(*R)[1], -4.095, 3), "ex 6"); dit(eq(3 * log(3001 / 3000), .001, 6) and 40 * 100 + 100 * 20 == 6000 and 20 * 200 + 50 * 40 == 6000, "ex 7")
E4 = [F(55, 2) / k for k in (1, 2, 3, 6)]; dit(sum(E4) == 55 and co(E4) == F(75625, 100) and 825 - co(E4) == F(6875, 100) and eq(E4[2], 9.17) and eq(E4[3], 4.58), "ex 8"); dit(f(8, 4) == 17 and F(32, 256) - 1 == F(-7, 8) and pentes(8., 4.)[0] == 7 / 8 and pentes(8., 4.)[1] == 7 / 4, "ex 9"); dit(eq((C(8) + C(12)) / 2, 14.92) and all(C((a + b) / 2) <= (C(a) + C(b)) / 2 + 1e-9 for a in S for b in S) and all(limite(a)[2] >= limite(b)[2] for a, b in zip(S, S[1:])), "ex 11")
js = (V.parents[1] / "commun/essai-limite-kkt.js").read_text(encoding="utf8"); dit("a = 1 + 3 * m, b = 2 + 2 * m" in js and "3 * x + 2 * y" in js, "données de l'essai interactif"); bilan()
