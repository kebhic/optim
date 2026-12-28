"""Rejoue les codes du chapitre 3 et recalcule ses nombres.   python volumes/NLN/code/controler_03.py"""
import re, sys
from fractions import Fraction as F
from math import ceil, exp, log, sqrt
from pathlib import Path
from rejeu import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from niveaux import c, courbures, descendre, f, newton, np, pentes, resoudre
rejouer("03-newton.qmd"); q = (V / "chapitres/03-newton.qmd").read_text(encoding="utf8"); eq = lambda a, b, n=2: round(float(a), n) == b; err = lambda p: max(abs(p[0] - 4), abs(p[1] - 2))
u = lambda x: x - (1 - 16 / x ** 2) / (32 / x ** 3); x = F(3); L = [x]
for _ in range(4): x = u(x); L.append(x)
dit(L[1] == F(117, 32) == F("3.65625") and all(u(F(k, 7)) == F(3, 2) * F(k, 7) - F(k, 7) ** 3 / 32 for k in range(7, 60)), "étape de Newton, un réglage"); dit([f"{float(abs(v - 4)):.2g}" for v in L] == ["1", "0.34", "0.043", "0.00069", "1.8e-07"] and eq(L[4], 3.99999982, 8), "erreurs du tableau")
dit(resoudre(1, 0, 9, -9, -9) == (-9, -1), "creux allongé en une étape"); P = newton((3, 2.5), 4, tol=0); T = re.findall(r"\| \d \| \(([\d,]+) ; ([\d,]+)\) \| ([\d,]+) \|", q)[:5]; nb = lambda s: float(s.replace(",", ".")); dit(len(T) == 5 and all(abs(nb(a) - p[0]) < 6e-5 and abs(nb(b) - p[1]) < 6e-5 for (a, b, _), p in zip(T, P)) and [f"{err(p):.2g}" for p in P] == ["1", "0.23", "0.024", "0.00025", "2.3e-08"], "séchoir depuis (3 ; 2,5)")
et = lambda p, **k: len(newton(p, 40, **k)) - 1; dit(et((3, 2.5)) == 3 and [k for k, p in enumerate(descendre(pentes, (3, 2.5), .8, 40)) if err(p) < .01][0] == 14, "3 étapes contre 14")
a, b, d = courbures(F(2), F(4)); s = resoudre(a, b, d, 1, -1); dit((a, b, d) == (2, F(1, 2), F(1, 2)) and s == (F(4, 3), F(-10, 3)) and eq(f(F(10, 3), F(2, 3)), 19.07), "le coût monte à 19,07"); a, b, d = courbures(F(8), F(4)); g = pentes(F(8), F(4)); s = resoudre(a, b, d, -g[0], -g[1]); dit((32 * a, 32 * b, 32 * d, -32 * g[0], -32 * g[1]) == (1, 1, 4, -28, -56) and s == (F(-56, 3), F(-28, 3)), "sortie du domaine")
dit(all(tuple(p + v for p, v in zip(z, resoudre(2, 3, 2, 5 - 2 * z[0] - 3 * z[1], 5 - 2 * z[1] - 3 * z[0]))) == (1, 1) for z in ((F(3, 2), F(1)), (F(5), F(0)), (F(1, 7), F(9)))), "Newton va sur la selle"); dit((et((2, 4)), et((1, 1)), et((9, .5))) == (6, 7, 6) and [et(z, prudent=True) for z in ((2, 4), (8, 4), (1, 1), (9, .5))] == [4, 4, 7, 6], "étapes de Newton pur et prudent")
def grad(p):
    k = 0
    while err(p) >= .01:
        g = pentes(*p); m = g[0] ** 2 + g[1] ** 2; t = 2.; e = lambda t: (p[0] - t * g[0], p[1] - t * g[1])
        while min(e(t)) <= 0 or f(*e(t)) > f(*p) - t / 2 * m: t /= 2
        p = e(t); k += 1
    return k
dit([grad(z) for z in ((8., 4.), (1., 1.), (9., .5))] == [16, 12, 18], "étapes du gradient adaptatif"); p = (2 + 2 / 3, 4 - 5 / 3); dit(eq(p[0], 2.67) and eq(p[1], 2.33) and eq(f(*p), 12.48) and eq(14 - 14 / 3 / 8, 13.42), "premier pas prudent")
s = resoudre(4, 3, 4, -1, F(-3, 2)); z = (F(3, 2) + s[0], 1 + s[1]); dit(s == (F(1, 14), F(-3, 7)) and eq(c(*z), 4.78) and c(1.5, 1) == 5.25, "selle corrigée"); w = resoudre(4, 3, 4, 5 - 2 * z[0] - 3 * z[1], 5 - 2 * z[1] - 3 * z[0]); w = (z[0] + w[0], z[1] + w[1]); dit(eq(w[0], 2.02) and eq(w[1], .02) and eq(c(*w), 4.0), "deuxième étape corrigée")
def lg(p, n=1):
    for _ in range(n): A, B, C = p[0], 2 * p[1], 32 / p[0] / p[1]; d = resoudre(A + C, C, B + C, C - A, C - B); p = (p[0] * exp(d[0]), p[1] * exp(d[1]))
    return p
s = resoudre(F(6), F(4), F(12), F(2), F(-4)); p = lg((2, 4)); dit(s == (F(5, 7), F(-4, 7)) and eq(p[0], 4.09) and eq(p[1], 2.26), "étape en logarithmes"); dit([min(k for k in range(9) if err(lg(z, k)) < .01) for z in ((2, 4), (8, 4), (1, 1), (9, .5))] == [3, 2, 4, 2], "étapes en logarithmes")
dit([round(n ** 3 / 3) for n in (2, 100, 1000)] == [3, 333333, 333333333], "prix d'une étape")
# les théorèmes, sur des cas au hasard
ok = dict(quadratique=1, unites=1, descente=1, demi=1, correction=1, ex12=1)
for n in range(200):
    r = np.random.default_rng(n); d = int(r.integers(2, 6)); Q = np.linalg.qr(r.normal(size=(d, d)))[0]; w = r.uniform(.1, 9, d); H = Q @ np.diag(w) @ Q.T; v = r.normal(size=d); p = r.normal(size=d) * 5; g = H @ p + v; s = np.linalg.solve(H, -g); h = lambda p: p @ H @ p / 2 + v @ p
    ok["quadratique"] &= np.allclose(H @ (p + s) + v, 0); D = np.diag(r.uniform(.1, 9, d)); I = np.linalg.inv(D); ok["unites"] &= np.allclose(np.linalg.solve(I @ H @ I, -I @ g), D @ s); ok["descente"] &= g @ s < 0; ok["demi"] &= np.isclose(h(p + s) - h(p), g @ s / 2)
    w = r.uniform(-5, 5, d); G = Q @ np.diag(w) @ Q.T; m = max(0, -w.min()) + r.uniform(.01, 3); ok["correction"] &= g @ np.linalg.solve(G + m * np.eye(d), -g) < 0; m = r.uniform(.1, 50); s = np.linalg.solve(H + m * np.eye(d), -g); L_ = np.linalg.eigvalsh(H)[-1]; ok["ex12"] &= np.linalg.norm(s) <= np.linalg.norm(g) / m + 1e-9 and g @ s <= -(g @ g) / (L_ + m) + 1e-9
for a, z in ok.items(): dit(bool(z), f"résultat « {a} » sur 200 cas au hasard")
r = np.random.default_rng(0); M = 0; l = 9; B = [(4 + .2 * np.cos(t) * s, 2 + .2 * np.sin(t) * s) for t in np.linspace(0, 6.28, 24) for s in (.3, .7, 1)]; mat = lambda p: (lambda a, b, d: np.array([[a, b], [b, d]]))(*courbures(*p)); l = min(np.linalg.eigvalsh(mat(p))[0] for p in B); M = max(np.linalg.norm(mat(p) - mat(z), 2) / np.hypot(p[0] - z[0], p[1] - z[1]) for p in B for z in B if p != z); dit(all((lambda n: np.hypot(n[0] - 4, n[1] - 2))(newton(p, 1, tol=0)[1]) <= M / 2 / l * ((p[0] - 4) ** 2 + (p[1] - 2) ** 2) for p in B), "théorème de l'erreur au carré, autour de (4 ; 2)")
# exercices
z = lambda x, n=10: (x + n / x) / 2; dit(eq(z(3), 3.16667, 5) and eq(z(z(3)), 3.162281, 6) and eq(z(3) - sqrt(10), .004, 3) and eq((z(z(3)) - sqrt(10)) * 1e6, 3, 0), "ex 1"); dit(8 * 1.5 - 512 / 32 == -4 and g is not None and 5 + 4 + 16 / 5 == 12.2 <= 14 - 9 / 16 and 2 + 4 + 8 > 14 - 9 / 8 and eq(sqrt(48), 6.93), "ex 3"); dit(.5 ** 30 <= 1e-9 < .5 ** 29, "ex 4"); dit(resoudre(F(6), F(12), F(28), F(20), F(46)) == (F(1, 3), F(3, 2)), "ex 5"); y = lambda x: x - (3 * x * x - 3) / (6 * x); dit(y(.5) == 1.25 and y(1.25) == 1.025 and y(-.5) == -1.25 and y(-1.25) == -1.025 and eq(2.25 * .75, 1.69), "ex 6"); p = lg((8, 4)); dit(resoudre(9, 1, 9, -7, -7) == (-.7, -.7) and eq(p[0], 3.97) and eq(p[1], 1.99), "ex 7"); dit((800 * .01, 20000 * .01, 6 * 1000 > 5400) == (8, 200, True), "ex 8"); s = resoudre(F(7), F(3), F(7), F(-1), F(-3, 2)); dit(s == (F(-1, 16), F(-3, 16)) and eq(c(F(23, 16), F(13, 16)), 4.98), "ex 9")
P_ = lambda u: 1 / (1 + exp(-u)); st = lambda u: u - (10 * P_(u) - 8) / (10 * P_(u) * (1 - P_(u))); dit(st(0) == 1.2 and eq(P_(1.2), .7685, 4) and eq(st(1.2), 1.377, 3) and abs(st(1.2) - log(4)) < .01 and eq(10 * P_(4) - 8, 1.82) and eq(10 * P_(4) * (1 - P_(4)), .177, 3) and eq(st(4), -6.3, 1), "ex 10"); e = [1.]
for _ in range(3): e.append(13 / 32 * e[-1] ** 2)
dit(e[1] <= .407 and e[2] <= .068 and e[3] <= .0019 and all(u(4 + F(k, 9)) - 4 == -F(3, 8) * F(k, 9) ** 2 - F(k, 9) ** 3 / 32 for k in range(-9, 10)), "ex 11")
js = (V.parents[1] / "commun/essai-newton.js").read_text(encoding="utf8"); dit("a = 64 / (x ** 3 * y), b = 32 / (x * y) ** 2, c = 64 / (x * y ** 3)" in js and "t * s / 4" in js and all(len(newton((i / 2, j / 2), 40, True)) < 40 for i in range(2, 19) for j in range(1, 12)), "données de l'essai interactif"); bilan()
