"""Rejoue les codes du chapitre 7 et recalcule ses nombres.   python volumes/STK/code/controler_07.py"""
from math import sqrt, exp, factorial
from statistics import NormalDist
import random
from rejeu import *
import rejeu
rejouer("07-vendeur-de-journaux.qmd"); t = (rejeu.V / "chapitres/07-vendeur-de-journaux.qmd").read_text(encoding="utf8"); u = (rejeu.V / "exercices/07-corriges.qmd").read_text(encoding="utf8")
N = NormalDist(); Z = N.inv_cdf; F = N.cdf; G = lambda z: N.pdf(z) - z * (1 - F(z)); mil = lambda x: f"{x:,.0f}".replace(",", " ")
V = lambda q: 100 - 20 * G((q - 100) / 20); pi = lambda q: 40 * V(q) - 10 * q
P = {60: .1, 80: .2, 100: .4, 120: .2, 140: .1}; g = {q: sum(p * (30 * d - 10 * (q - d) if d < q else 30 * q) for d, p in P.items()) for q in P}
dit([round(x) for x in g.values()] == [1800, 2320, 2680, 2720, 2600], "paquets, profits"); eg(sum(p * min(d, 120) for d, p in P.items()), 98, "vente moyenne"); dit(max(range(0, 200), key=lambda q: sum(p * (40 * min(d, q) - 10 * q) for d, p in P.items())) == 120, "paquets, optimum à l'unité")
z = Z(.75); eg(z, .674, "z", 1e-3); eg(100 + 20 * z, 113.5, "optimum", 1e-3); eg(800 * N.pdf(z), 254, "coût des erreurs", 2e-3); eg(pi(113), pi(114), "113 ou 114", 1e-4); eg(100 + 20 * Z(.25), 87, "faible marge", 1e-2)
for q, s in ((80, 16), (100, 50), (113, 74), (147, 99)): dit(f"| {s} % | {mil(pi(q))} DA |" in t and round(100 * F((q - 100) / 20)) == s, f"tableau du kiosque, {q}")
m = pi(100 + 20 * z); dit([q for q in range(60, 161) if pi(q) >= .99 * m] == list(range(105, 124)), "moins de 1 % entre 105 et 123")
random.seed(7); d = [random.gauss(100, 20) for _ in range(200000)]; eg(sum(30 * min(x, 113) - 10 * max(113 - x, 0) for x in d) / len(d), pi(113), "profit simulé", 3e-3)
dit([round(40 * s * N.pdf(z)) for s in (0, 5, 10, 20, 30)] == [0, 64, 127, 254, 381], "prix de l'incertitude")
s = sqrt(60); n = lambda r: s * G((r - 60) / s)
for a, p in (("60", .5), ("69,9", .9), ("72,7", .95), ("78,0", .99)):
    r = 60 + Z(p) * s; A, B = 300 * (r - 60), 6000 * n(r); dit(f"| {a} | {mil(A)} | {mil(B)} | {mil(A + B)} |" in t, f"magasin, r = {a} : {A:.0f} {B:.0f} {A + B:.0f}")
eg(300 * 200 / 1200, 50, "garde pendant un cycle"); C = lambda r: 300 * (r - 60) + 6000 * n(r); eg(min(range(6000, 9000), key=lambda k: C(k / 100)) / 100, 60 + Z(.95) * s, "r optimal, balayage", 1e-3)
c = [113.49]
for _ in range(7): c.append(V(c[-1]))
dit([round(x) for x in c] == [113, 97, 90, 86, 83, 81, 79, 78], "spirale"); dit([round(pi(x)) for x in c[:6]] == [2746, 2647, 2549, 2473, 2411, 2360], "spirale, profits")
# exercices
eg(200 + 30 * Z(.4), 192, "ex 1", 5e-3); p = [.05, .15, .25, .25, .2, .1]; h = lambda q: sum(b * (200 * min(a, q) - 300 * max(q - a, 0)) for a, b in enumerate(p)); dit(max(range(6), key=h) == 2, "ex 2"); eg(h(2) - h(1), 100, "ex 2, deuxième"); eg(h(3) - h(2), -25, "ex 2, troisième")
for a, co in ((0, 20), (10, 10), (15, 5)):
    r = 30 / (30 + co); q, k = 100 + 20 * Z(r), (30 + co) * 20 * N.pdf(Z(r)); e = f"{100 * r:.1f}".replace(".0", "").replace(".", ","); dit(f"| {a} DA | {co} | {e} % | {int(q)} | {k:.0f} DA |" in u, f"ex 3, reprise {a} : {q:.1f} {k:.0f}")
eg(10 * F(1) / (1 - F(1)), 53, "ex 4", 1e-3); k = 200000; e = lambda q: sum(10 * max(q - x, 0) + 30 * max(x - q, 0) for x in ((40 + 120 * (i + .5) / 2000) for i in range(2000))) / 2000; eg(e(130), 450, "ex 5", 1e-5); dit(min(range(40, 161), key=e) == 130, "ex 5 optimum")
eg(300 * 400 / 1.2e6, .1, "ex 6"); dit(300 * 200 >= 40 * 1200, "ex 6 condition"); w = [92, 100, 100, 85, 100, 97, 100, 78, 100, 88]; dit(sum(w) == 940 and w.count(100) == 5, "ex 7")
o = [exp(-4) * 4**k / factorial(k) for k in range(60)]; dit([round(sum(o[:k + 1]), 3) for k in (1, 2, 3)] == [.092, .238, .433], "ex 8 loi"); dit(min(range(12), key=lambda q: sum(b * (8 * max(a - q, 0) + 24 * max(q - a, 0)) for a, b in enumerate(o))) == 3, "ex 8 optimum")
eg(sum(sum(b for a, b in P.items() if a > k) for k in range(120)), 98, "ex 9"); T = lambda q: 1 - F(((2400 + 10 * q) / 40 - 100) / 20) if 30 * q >= 2400 else 0; eg(T(80), .841, "ex 10", 1e-3); eg(T(113.49), .72, "ex 10 Q*", 1e-3); dit(max(range(60, 150), key=T) == 80, "ex 10 optimum")
x = 10 * (sqrt(3) - 1 / sqrt(3)); b = lambda x: 10 * x + 20 * (sqrt(400 + x * x) - x); eg(x, 11.5, "ex 11", 5e-3); eg(min(range(-3000, 5000), key=lambda k: b(k / 100)) / 100, x, "ex 11 borne", 1e-3); eg(pi(100 + x), 2744.6, "ex 11 profit", 2e-5); eg(m, 2745.8, "profit maximal", 1e-5)
dit(all(b(k) >= 10 * k + 40 * 20 * G(k / 20) for k in range(-60, 61)), "ex 11 borne valable pour la loi normale")
D = lambda q, r: 6e6 / q + 300 * (q / 2 + r - 60) + 1.2e6 / q * n(r); r = 60 + Z(.95) * s; eg(n(r), .162, "ex 12 n", 2e-3); q = sqrt(2400 * (5000 + 1000 * n(r)) / 300); eg(q, 203.2, "ex 12 Q", 1e-3); a = 300 * q / 1.2e6; eg(a, .0508, "ex 12 risque", 1e-3); eg(D(200, r), 64793, "ex 12 coût", 1e-5); eg(D(q, 60 + Z(1 - a) * s), 64785, "ex 12 coût joint", 1e-5)
bilan()
