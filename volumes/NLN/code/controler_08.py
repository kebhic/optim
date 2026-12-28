"""Rejoue les codes du chapitre 8 et recalcule ses nombres.   python volumes/NLN/code/controler_08.py"""
import re, sys
from fractions import Fraction as F
from math import log
from pathlib import Path
from rejeu import *
from scipy.optimize import minimize, nnls
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from niveaux import courbures, f, laisser_choisir, limite, np, penalite, pentes
rejouer("08-penalites.qmd"); q = (V / "chapitres/08-penalites.qmd").read_text(encoding="utf8"); eq = lambda a, b, n=2: abs(float(a) - b) <= .5001 * 10 ** -n; nb = lambda s: float(s.replace(",", ".").replace("−", "-").replace(" ", "")); dec = lambda s: len(s.split(",")[1]) if "," in s else 0; pareil = lambda s, v: abs(nb(s) - v) <= .501 * 10 ** -dec(s); P = lambda p: 3 * p[0] + 2 * p[1] - 10
T = re.findall(r"\| ([\d ]+) \| \(([\d,]+) ; ([\d,]+)\) \| ([\d,]+) \| ([\d,]+) \|\n", q)[:5]; dit([nb(t[0]) for t in T] == [0, 1, 10, 100, 1000] and all(all(pareil(u, v) for u, v in zip(t[1:], (*penalite(nb(t[0]))[:2], P(penalite(nb(t[0]))), nb(t[0]) * P(penalite(nb(t[0])))))) for t in T), "tableau de l'amende au carré"); dit(all(P(penalite(M)) <= 2 / M and f(*penalite(M)[:2]) <= 14 and np.allclose(penalite(M), limite(10 + P(penalite(M))), atol=1e-6) for M in (.1, 1, 5, 10, 200)), "théorème du dépassement et limite relâchée")
def kappa(M): a, b, c = courbures(*penalite(M)[:2]); w = np.linalg.eigvalsh(np.array([[a, b], [b, c]]) + M * np.outer([3, 2], [3, 2])); return w[1] / w[0]
T = re.findall(r"\n\| ([\d ]+) \| ([\d ]+) \| ([\d ]+) \|(?=\n)", q)[:4]; E = dict(re.findall(r"amende (\d+) : (\d+) étapes", q)); dit(len(T) == 4 and all(abs(kappa(nb(t[0])) - nb(t[1])) < .6 and E[t[0].replace(" ", "")] == t[2].replace(" ", "") for t in T), "rapport des courbures et étapes de gradient")
T = re.findall(r"\| ([\d,]+) \| \(([\d,]+) ; ([\d,]+)\) \| \*{0,2}([\d,]+)\*{0,2} \|\n", q); R = {M: laisser_choisir(M) if M < 1 else (2, 2) for M in (.5, .9, 1.1, 2)}; dit(len(T) == 4 and all(pareil(t[1], R[nb(t[0])][0]) and pareil(t[2], R[nb(t[0])][1]) and pareil(t[3], P(R[nb(t[0])])) for t in T), "tableau de l'amende proportionnelle"); g = [(a, b) for a in np.linspace(.2, 6, 150) for b in np.linspace(.2, 5, 150)]; dit(all(min(f(*p) + M * max(0, P(p)) for p in g) >= f(*R[M]) + M * max(0, P(R[M])) - 1e-9 for M in R), "ces points sont les minimums")
def suite(M, n): m = 0.; L = []; [L.append(penalite(M, L[-1][2] if L else 0.)) for _ in range(n)]; return L
A, B = suite(1, 6), suite(10, 5); T = re.findall(r"\| (\d) \| \(([\d,]+) ; ([\d,]+)\) \| ([\d,]+) \| ([\d,]+) \|", q)
T = [t for t in T if dec(t[1]) == dec(t[4]) == 4]; dit(len(T) == 4 and all(pareil(t[1], b[0]) and pareil(t[2], b[1]) and pareil(t[3], a[2]) and pareil(t[4], b[2]) for t, a, b in zip(T, A, B)), "tableau du lagrangien augmenté"); dit(all(abs((1 - S[k + 1][2]) / (1 - S[k][2]) - 3 / (3 + 7 * M)) < .001 for M, S, k in ((1, A, 4), (10, B, 1))) and eq(73 / 3, 24, 0), "vitesse 3/(3 + 7M)"); h = 1e-5; s = (P(laisser_choisir(1 + h)) - P(laisser_choisir(1 - h))) / 2 / h; dit(abs(s + 7 / 3) < 1e-6 and -2 / 3 * 3 - 1 / 6 * 2 == -7 / 3, "pente de S")
G = re.findall(r"tour (\d) \[([\d. ]+)\] prix \[([\d. ]+)\]", q); T = re.findall(r"\| (\d) \| \((1,\d{4}) ; ([\d,]+)\) \| ([\d,]+) \| ([\d,]+) \|", q); G = {a: [float(v) for v in (b + " " + c).split()] for a, b, c in G}; dit(len(T) == 4 and all(all(pareil(u, v) for u, v in zip(t[1:], G[t[0]])) for t in T) and abs(G["6"][2] - .4793) < .01 and abs(G["6"][3] - 2.3698) < .01, "tableau à deux limites")
D = lambda m: 100 - F(11, 6) * m; m = F(0); T = re.findall(r"\| (\d) \| ([\d,]+) \| ([\d,]+) \| ([\d,]+) \|\n", q)[-4:]; ok = True
for t in T: ok &= pareil(t[1], float(m)) and pareil(t[2], float(D(m))) and pareil(t[3], float(D(m) - 56)); m += (D(m) - 56) / 2
dit(ok and D(24) == 56 and (40 - 24, F(60 - 24, 2), F(90 - 24, 3)) == (16, 18, 22) and F(3, 2) * 44 == 66 and 66 + F(3, 2) * (D(66) - 56) < 0 and 66 + 1.5 * (8 - 56) < 0, "les ateliers")
# théorèmes sur des cas au hasard : quadratique convexe, limites linéaires
ok = dict(depassement=1, exacte=1, contraction=1)
for n in range(60):
    r = np.random.default_rng(n); d, k = 3, int(r.integers(1, 4)); M_ = r.normal(size=(d, d)); H = M_ @ M_.T + np.eye(d); c = r.normal(size=d) * 4; A_ = r.normal(size=(k, d)); b = r.uniform(.05, 1, k); val = lambda p: p @ H @ p / 2 + c @ p; gr = lambda p: H @ p + c
    p = minimize(val, np.zeros(d), jac=gr, method="SLSQP", constraints={"type": "ineq", "fun": lambda p: b - A_ @ p, "jac": lambda p: -A_}, options={"ftol": 1e-15, "maxiter": 500}).x; t = b - A_ @ p < 1e-6; mu = np.zeros(k)
    if t.any(): mu[t] = nnls(A_[t].T, -gr(p))[0]
    e = lambda p: np.maximum(0, A_ @ p - b); M = mu.max() * 1.1 + .1; Z = p + r.normal(size=(300, d)) * r.uniform(0, 1, (300, 1)); ok["exacte"] &= all(val(z) + M * e(z).sum() >= val(p) - 1e-6 for z in Z)
    M = 7.; w = lambda m, p: np.maximum(0, m + M * (A_ @ p - b)); T = lambda m: minimize(lambda p: val(p) + w(m, p) @ w(m, p) / 2 / M, p, jac=lambda p: gr(p) + A_.T @ w(m, p), method="BFGS", options={"gtol": 1e-9}).x; x = T(np.zeros(k)); ok["depassement"] &= np.linalg.norm(e(x)) <= 2 * np.linalg.norm(mu) / M + 1e-6 and val(x) <= val(p) + 1e-7; m1 = r.uniform(0, 3, k); ok["contraction"] &= np.linalg.norm(w(m1, T(m1)) - mu) <= np.linalg.norm(m1 - mu) + 1e-5
for a, u in ok.items(): dit(bool(u), f"résultat « {a} » sur des cas au hasard")
# exercices
dit([F(M, 2 + M) for M in (2, 8, 98)] == [F(1, 2), F(4, 5), F(98, 100)], "ex 1"); x = np.linspace(-1, 3, 40001); w = lambda M: x[np.argmin(x * x + M * np.maximum(0, 1 - x))]; dit(abs(w(1) - .5) < 1e-3 and abs(w(3) - 1) < 1e-3, "ex 2"); dit(eq(P(penalite(40)), .025, 3), "ex 3"); m, L = F(0), []
for _ in range(3): x_ = (m + 2) / 4; m = 2 * x_; L.append((x_, m))
dit(L == [(F(1, 2), 1), (F(3, 4), F(3, 2)), (F(7, 8), F(7, 4))], "ex 5"); x_ = 16 ** (1 / 3); dit(eq(x_, 2.52) and eq(2 * x_, 5.04) and eq(x_ / 2, 1.26) and limite(4, 1, 2)[2] > 6.99, "ex 6"); dit(eq(log(100) / -log(99 / 101), 230, 0) and eq(log(100) / -log(999 / 1001), 2303, 0) and eq(99 / 101, .9802, 4), "ex 7"); dit(D(12) == 78 and (28, F(48, 2), F(78, 3)) == (28, 24, 26) and 24 - 11 == 13 and eq(D(13), 76.17) and eq(13 + (D(13) - 78) / 2, 12.08), "ex 8"); M = F(7); x_ = 2 * M / (1 + M); dit(2 * x_ + M * (2 * x_ - 4) == 0 and M * (2 * x_ - 4) == -4 * M / (1 + M), "ex 9"); dit(all(abs(P(penalite(M)) - e) < .01 for M, e in ((9.58, .1), (.209, 2), (.036, 4))), "ex 12")
js = (V.parents[1] / "commun/essai-penalite.js").read_text(encoding="utf8"); dit("a = 1 + 3 * m, b = 2 + 2 * m" in js and "3 * x + 2 * y - 10" in js, "données de l'essai interactif"); bilan()
