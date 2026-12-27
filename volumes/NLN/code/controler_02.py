"""Rejoue les codes du chapitre 2 et recalcule ses nombres.   python volumes/NLN/code/controler_02.py"""
import random, re, sys
from fractions import Fraction as F
from math import ceil, log, sqrt
from pathlib import Path
from rejeu import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from niveaux import courbures, descendre, f, np, pentes
rejouer("02-gradient.qmd"); q = (V / "chapitres/02-gradient.qmd").read_text(encoding="utf8")
fr = lambda v, n=2: f"{v:.{n}f}".replace(".", ","); eq = lambda a, b, n=2: round(float(a), n) == b; prop = lambda a, b, c: tuple((a + c + s * sqrt((a - c) ** 2 + 4 * b * b)) / 2 for s in (-1, 1))
P = descendre(pentes, (2, 4), .5, 5); T = re.findall(r"\| (\d) \| \(([\d,]+) ; ([\d,]+)\) \| ([\d,]+) \|", q)[:6]; nb = lambda s: float(s.replace(",", ".")); dit(len(T) == 6 and all(abs(nb(a) - p[0]) < .0051 and abs(nb(b) - p[1]) < .0051 and abs(nb(c) - f(*p)) < .0051 for (_, a, b, c), p in zip(T, P)), "cinq étapes de pas 0,5"); g = pentes(2.5, 3.5); dit((round(g[0], 3), round(g[1], 3)) == (-.463, .955), "pentes à l'étape 2")
def etapes(p, pas, n=400, g=pentes, but=(4, 2), tol=(.01, .01)):
    for k in range(1, n):
        p = tuple(a - pas * b for a, b in zip(p, g(*p)))
        if min(p) <= 0: return "sort"
        if all(abs(a - b) < t for a, b, t in zip(p, but, tol)): return k
    return "non"
dit([etapes((2, 4), a) for a in (.1, .3, .5, .8, .9, 1, 1.2)] == [144, 46, 27, 16, 16, "non", "non"], "étapes selon le pas"); p = descendre(pentes, (1, 1), .8, 1)[1]; dit(pentes(1, 1) == (-31, -30) and eq(p[0], 25.8) and eq(p[1], 25) and eq(f(*p), 76, 0) and f(1, 1) == 35, "saut depuis (1 ; 1)"); dit(descendre(pentes, (2, 4), 2, 1)[1] == (4, 2) and etapes((3, 4), 2) in ("non", "sort"), "coup de chance du pas 2")
a, b, c = courbures(1, 1); dit((a, b, c) == (64, 32, 64) and prop(a, b, c)[1] == 96, "courbures en (1 ; 1)"); l, L = prop(.5, .5, 2); dit(eq(l, .35) and eq(L, 2.15) and eq(2 / (l + L), .8, 9) and eq((L - l) / (L + l), .72) and eq(2 / L, .93) and eq(L / l, 6.2, 1), "courbures extrêmes du séchoir")
E = [np.hypot(x - 4, y - 2) for x, y in descendre(pentes, (2, 4), .8, 16)]; R = [v / u for u, v in zip(E, E[1:])]; dit([round(v, 2) for v in R[:4]] == [.6, .65, .64, .67] and round(R[-1], 2) == .72, "taux observés")
rho = lambda k: (k - 1) / (k + 1); dit([ceil(log(.1) / log(rho(k))) for k in (3, L / l, 9, 100, 1000)] == [4, 8, 11, 116, 1152] and [round(rho(k), 3) for k in (3, 9, 100, 1000)] == [.5, .8, .98, .998], "étapes selon le rapport"); dit([fr((81 * .64 ** k + 9 * .64 ** k) / 2) for k in range(4)] == ["45,00", "28,80", "18,43", "11,80"] and ceil(log(.01) / log(.8)) == 21, "zigzag")
def unite(k): H = prop(.5, .5 / k, 2 / k / k); s = 2 / sum(H); return round(H[1] / H[0], 1), round(s, 1), etapes((2, 4 * k), s, 400, lambda x, v: (pentes(x, v / k)[0], pentes(x, v / k)[1] / k), (4, 2 * k), (.01, .01 * k))
dit([unite(k) for k in (1, 2, 4)] == [(6.2, .8, 16), (3.0, 2.0, 10), (6.2, 3.2, 22)], "trois unités")
def adapte(p, s=2., n=99):
    J = [(None, p, f(*p))]
    while max(abs(p[0] - 4), abs(p[1] - 2)) >= .01 and len(J) < n:
        g = pentes(*p); m = g[0] ** 2 + g[1] ** 2; t = s; e = lambda t: (p[0] - t * g[0], p[1] - t * g[1])
        while min(e(t)) <= 0 or f(*e(t)) > f(*p) - t / 2 * m: t /= 2
        p = e(t); J.append((t, p, f(*p)))
    return J
J = adapte((1., 1.)); dit(len(J) - 1 == 12 and [z[0] for z in J[1:6]] == [1 / 64, 1 / 16, 1 / 8, 1 / 4, 1] and [fr(z[2]) for z in J[1:6]] == ["19,10", "13,95", "12,84", "12,38", "12,11"] and all(f"({fr(z[1][0])} ; {fr(z[1][1])})" in q for z in J[1:6]), "pas adaptatif depuis (1 ; 1)"); dit(all(etapes((1, 1), a) != "non" and etapes((1, 1), a) > 12 or etapes((1, 1), a) in ("non", "sort") for a in np.arange(.01, .93, .01)), "aucun pas fixe ne fait mieux depuis (1 ; 1)"); dit(eq(2e-6 / .7 * 1e6, 3, 0), "garantie d'arrêt")
# les théorèmes, sur des creux au hasard
ok = dict(baisse=1, vitesse=1, meilleur=1, test=1, garantie=1)
for n in range(200):
    r = np.random.default_rng(n); d = int(r.integers(2, 6)); Q = np.linalg.qr(r.normal(size=(d, d)))[0]; w = np.sort(r.uniform(.1, 9, d)); H = Q @ np.diag(w) @ Q.T; h = lambda p: p @ H @ p / 2; p = r.normal(size=d) * 5; g = H @ p; a = r.uniform(.01, 1.99) / w[-1]; m = g @ g
    ok["baisse"] &= h(p - a * g) <= h(p) - a * (1 - a * w[-1] / 2) * m + 1e-9; ro = max(abs(1 - a * w[0]), abs(1 - a * w[-1])); ok["vitesse"] &= ro < 1 and np.linalg.norm(p - a * g) <= ro * np.linalg.norm(p) + 1e-9; b = 2 / (w[0] + w[-1]); ok["meilleur"] &= max(abs(1 - b * w[0]), abs(1 - b * w[-1])) <= ro + 1e-12; t = r.uniform(0, 1) / w[-1]; ok["test"] &= h(p - t * g) <= h(p) - t / 2 * m + 1e-9; ok["garantie"] &= h(p) <= m / 2 / w[0] + 1e-9
for a, z in ok.items(): dit(bool(z), f"résultat « {a} » sur 200 creux au hasard")
# exercices
D = descendre(lambda x: (2 * (x - 3),), (0,), .25, 3); dit([z[0] for z in D] == [0, 1.5, 2.25, 2.625] and [z[0] for z in descendre(lambda x: (2 * (x - 3),), (0,), 1, 3)] == [0, 6, 0, 6], "ex 1"); dit(descendre(lambda x, y: (2 * x, 4 * y), (4, 2), .25, 2) == [(4, 2), (2, 0), (1, 0)], "ex 2"); p = descendre(pentes, (2, 4), .25, 1)[1]; dit(p == (2.25, 3.75) and eq(f(*p), 13.54), "ex 3"); dit(.6 ** 9 > .01 > .6 ** 10 and rho(4) == .6, "ex 4"); dit(eq(9 * (8 / 9) ** 10, 2.77) and eq(9 * .8 ** 10, .97) and eq(.8 ** 10, .11), "ex 5")
u = prop(6, 12, 28); dit(eq(u[0], .72) and eq(u[1], 33.28) and eq(u[1] / u[0], 46, 0) and ceil(log(.1) / log(rho(u[1] / u[0]))) == 54 and ceil(log(.1) / log(.2)) == 2 and eq(rho(u[1] / u[0]), .96), "ex 7"); dit([(1 - 2 * t) ** 2 <= 1 - 2 * t for t in (2, 1, .5)] == [False, False, True], "ex 8"); a, b, c = courbures(F(6), F(3), 108); u = prop(a, b, c); dit((a, b, c) == (F(1, 3), F(1, 3), F(4, 3)) and eq(u[0], .23) and eq(u[1], 1.43) and eq(2 / sum(u), 1.2, 9) and eq(u[1] / u[0], 6.2, 1), "ex 9"); dit(162 / (81 + 729) == .2, "ex 10")
x = 1.; k = 0; v = [x]
while x > .01: y = x * (1 - x * x / 2); assert 1 / y ** 2 >= 1 / x ** 2 + 1 - 1e-9; x = y; k += 1; v.append(x)
dit(v[1:3] == [.5, .4375] and k <= 9999, "ex 12")
js = (V.parents[1] / "commun/essai-descente.js").read_text(encoding="utf8"); dit("1 - 32 / (x * x * y), 2 - 32 / (x * y * y)" in js and "P = [[2, 4]]" in js and all(z == "sort" or z == "non" or z >= 16 for z in [etapes((2, 4), k / 10) for k in range(1, 16)]), "données de l'essai interactif"); bilan()
