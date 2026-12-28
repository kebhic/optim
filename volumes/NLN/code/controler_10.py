"""Rejoue les codes du chapitre 10 et recalcule ses nombres.   python volumes/NLN/code/controler_10.py"""
import re, sys
from fractions import Fraction as F
from pathlib import Path
from rejeu import *
from scipy.optimize import minimize
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from niveaux import courbe, courbures, f, np, pentes, petit, portefeuille, risque, successive
rejouer("10-quadratique-successive.qmd"); q = (V / "chapitres/10-quadratique-successive.qmd").read_text(encoding="utf8"); eq = lambda a, b, n=2: abs(float(a) - b) <= .5001 * 10 ** -n; nb = lambda s: float(s.replace(",", ".").replace("−", "-").replace(" ", "")); dec = lambda s: len(s.split(",")[1]) if "," in s else 0; pareil = lambda s, v: abs(nb(s) - v) <= .501 * 10 ** -dec(s); err = lambda p: max(abs(np.array(p) - 2))
def matrice(p): a, b, c = courbures(*p); return np.array([[a, b], [b, c]])
# étape à la main, en fractions
mu = F(9, 28); d = (-F(20, 3) * mu, F(2, 3) * mu); dit(d == (-F(15, 7), F(3, 14)) and (4 + d[0], 2 + d[1]) == (F(13, 7), F(31, 14)) and d[0] / 2 + d[1] / 2 + 3 * mu == 0 and d[0] / 2 + 2 * d[1] + 2 * mu == 0 and 3 * d[0] + 2 * d[1] == -6 and matrice((4, 2)).tolist() == [[.5, .5], [.5, 2]] and pentes(4, 2) == (0, 0) and eq(f(13 / 7, 31 / 14), 14.07), "étape à la main")
S = successive((4, 2), 4, droite=True); T = re.findall(r"\| (\d) \| \(([\d,]+) ; ([\d,]+)\) \| ([\d,]+) \| ([\d,]+) \|(?=\n)", q); A = T[:3]; dit(all(pareil(t[1], S[int(t[0])][0][0]) and pareil(t[2], S[int(t[0])][0][1]) and pareil(t[3], S[int(t[0])][1]) and pareil(t[4], err(S[int(t[0])][0])) for t in A) and eq(err(S[4][0]), 7e-9, 9) and "7\\times10^{-9}" in q, "limite droite : tableau")
C = successive((4, 2), 5); B = T[3:]; dit(len(B) == 4 and all(pareil(t[1], C[int(t[0])][0][0]) and pareil(t[2], C[int(t[0])][0][1]) and pareil(t[3], C[int(t[0])][1]) and pareil(t[4], courbe(C[int(t[0])][0])) for t in B), "limite courbe : tableau"); dit(courbe((4, 2)) == 36 and courbe((2, 2)) == 0 and pentes(2, 2) == (-3, -2) and -3 + 12 / 4 == 0 == -2 + 8 / 4, "limite courbe : équilibre")
N = successive((4, 2), 40, avec=0); T = re.findall(r"\n\| (\d) \| ([\d,]+) \| ([\d,]+) \|(?=\n)", q); dit(len(T) == 5 and all(pareil(t[1], err(C[int(t[0])][0])) and pareil(t[2], err(N[int(t[0])][0])) for t in T), "avec et sans la courbure de la limite"); w = np.array([2, -3.]); dit(w @ matrice((2, 2)) @ w == 28 and w @ np.diag([6, 4]) @ w / 4 == 15 and w @ [12, 8] == 0 and eq(err(N[25][0]) / err(N[24][0]), 15 / 28, 3), "vitesse 15/28")
G = successive((8, 4), 4, M=1.); T = re.findall(r"\n\| \(([\d,]+) ; ([\d,]+)\) \| ([\d,]+) \| ([\d,]+) \| ([\d,]+) \|", q); dit(len(T) == 5 and all(pareil(t[0], p[0]) and pareil(t[1], p[1]) and pareil(t[2], f(*p)) and pareil(t[3], courbe(p)) and pareil(t[4], f(*p) + max(0, courbe(p))) for t, (p, _, _) in zip(T, G)) and [g[2] for g in G] == [None, .25, 1, 1, 1], "départ lointain"); d = petit(np.array(pentes(8, 4)), matrice((8, 4)), np.array([48, 16.]), -204)[0]; dit(eq(8 + d[0], -10.7, 1) and eq(4 + d[1], -5.3, 1), "pas entier refusé")
# portefeuille
l, n = -F(12, 13), F(4, 13); w = [l + 4 * n, (l + 8 * n) / 4, (l + 12 * n) / 9]; dit(w == [F(4, 13), F(5, 13), F(4, 13)] and F(49, 36) * l + F(22, 3) * n == 1 and F(22, 3) * l + 48 * n == 8 and l + 8 * n == F(20, 13) and eq((20 / 13) ** .5, 1.24) and eq(n, .31) and 1 + F(1, 4) + F(1, 9) == F(49, 36) and 4 + 2 + F(12, 9) == F(22, 3) and 16 + 16 + 16 == 48, "portefeuille à 8 %")
def sur(R):
    r = minimize(lambda w: (w * w * [1, 4, 9]).sum() / 2, [(12 - R) / 8, 0, (R - 4) / 8], jac=lambda w: w * [1, 4, 9], method="SLSQP", bounds=[(0, 1)] * 3, constraints=[{"type": "eq", "fun": lambda w: w.sum() - 1}, {"type": "eq", "fun": lambda w: w @ [4, 8, 12] - R}], options={"ftol": 1e-14}); return r.x
dit(all(np.allclose(sur(R), portefeuille(R), atol=1e-4) for R in np.arange(4, 12.01, .25)), "la formule des parts et le logiciel"); T = re.findall(r"\| (\d+) % \| ([\d,]+) \| ([\d,]+) \| ([\d,]+) \| ([\d,]+) \|", q); T = [t for t in T if nb(t[1]) <= 1]; dit(len(T) == 4 and all(pareil(t[1 + i], portefeuille(int(t[0]))[i]) for t in T for i in range(3)) and all(pareil(t[4], risque(portefeuille(int(t[0])))) for t in T), "tableau de la frontière"); dit(eq(risque(portefeuille(11)), 2.30) and np.allclose(portefeuille(11), [0, .25, .75]) and eq(risque(portefeuille(264 / 49)), .857, 3) and eq(264 / 49, 5.39) and eq(168 / 17, 9.88) and abs(portefeuille(168 / 17 - 1e-9)[0]) < 1e-6, "11 %, moins risqué, disparition"); v = lambda R: risque(portefeuille(R)) ** 2 / 2; dit(eq(v(8.1) - v(8), .031, 3) and eq((v(8.0001) - v(7.9999)) / .0002, 4 / 13, 3), "prix du rendement"); dit("  [0.125 0.    0.875] zéros [1] but [0.125 0.    0.875] prix [-4.]" in q and "zéros [] but [-0.183  0.615  0.567]" in q and "prix [4.75]" in q, "limites actives à 11 %"); dit(.25 + (1 - .0625) / .5 == 2.125, "limites contradictoires")
# théorèmes sur des cas au hasard
ok = dict(newton=1, unique=1, mérite=1); vus = 0
for k in range(300):
    r = np.random.default_rng(k); M = r.normal(size=(2, 2)); H = M @ M.T + .1 * np.eye(2); u, a, g = r.normal(size=2), r.normal(size=2), r.normal(); d, m = petit(u, H, a, -g)
    if m > 0:
        vus += 1; m0 = r.uniform(0, 2); J = np.block([[H, a[:, None]], [a[None], np.zeros((1, 1))]]); z = np.linalg.solve(J, -np.r_[u + m0 * a, g]); ok["newton"] &= np.allclose(np.r_[d, m - m0], z)
    A = max(m, .01) * r.uniform(1, 3); h = 1e-7; P = lambda s: s * (u @ d) + s * s * d @ H @ d / 2 + A * (max(0, g + s * a @ d) - max(0, g)); ok["mérite"] &= P(h) < 0
    t = np.array([-a[1], a[0]]); K = r.normal(size=(2, 2)); K = K + K.T
    if t @ K @ t > .01: ok["unique"] &= abs(np.linalg.det(np.block([[K, a[:, None]], [a[None], np.zeros((1, 1))]]))) > 1e-9
for a, u in ok.items(): dit(bool(u) and vus > 50, f"résultat « {a} » sur des cas au hasard")
# exercices
dit(1.25 + .1875 * 0 - .5625 / 2.5 == 1.025 and -.75 + 4 * .1875 == 0 and 1.25 ** 2 - 1 == .5625 and 1 - 4 + 2 * 1.5 == 0, "ex 1"); dit(.8 ** 2 + 4 * .2 ** 2 == .8000000000000002 or eq(.8 ** 2 + .16, .8, 9), "ex 5, moins risqué"); dit(eq(1.25 ** .5, 1.118, 3) and .25 + 4 * .25 == 1.25, "ex 5, 6 %"); dit(np.allclose(portefeuille(264 / 49), [36 / 49, 9 / 49, 4 / 49]) and all(eq(a, b, 3) for a, b in ((36 / 49, .735), (9 / 49, .184), (4 / 49, .082))), "ex 6"); dit(courbe((3, 1)) == 9 and 18 * 3 + 4 - 9 == 49 and 18 * 2 + 4 * 2 == 44, "ex 7"); dit(.5 + 3.75 == 4.25 and (4.25 - 3) / 2 == .625 and eq(4 - 3.625 ** 2, -9.14) and eq(3.625 - (3.625 ** 2 - 4) / 7.25, 2.36), "ex 8"); dit(eq((f(13 / 7, 31 / 14) - 12) / 6, .345, 3), "ex 9")
m = F(45, 100); d = (-1 + 2 * m, -1 + 4 * m); dit(-2 * d[0] - 4 * d[1] == -3 and d == (-F(1, 10), F(8, 10)), "ex 10"); ok = 1
for a, b, x in ((2., 1., .3), (1., 3., .5)):
    for K, but in ((np.diag([b, 1e-9]), -a / b * x), (np.diag([a + b, 1e-9]), 0)): d, m = petit(np.array([b * x, 1.]), K, np.array([a * x, -1.]), 0); ok &= abs(x + d[0] - but) < 1e-6 and abs(m - 1) < 1e-6
dit(bool(ok), "ex 11"); dit(all(eq((49 * R * R - 528 * R + 1728) / 416, risque(portefeuille(R)) ** 2, 9) for R in (5.5, 7, 8, 9.5)) and F(49, 36) * 48 - F(22, 3) ** 2 == F(104, 9) and F(56, 3) / F(17, 9) == F(168, 17), "ex 12")
js = (V.parents[1] / "commun/essai-parts.js").read_text(encoding="utf8"); dit("RENDEMENTS = [4, 8, 12], VARIANCES = [1, 4, 9]" in js, "données de l'essai interactif"); bilan()
