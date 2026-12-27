"""Rejoue les codes du chapitre 1 et recalcule ses nombres.   python volumes/NLN/code/controler_01.py"""
import random, re, sys
from fractions import Fraction as F
from pathlib import Path
from rejeu import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from niveaux import c, courbures, f, np, pentes
rejouer("01-conditions.qmd"); lire = lambda n: (V / n).read_text(encoding="utf8"); q = lire("chapitres/01-conditions.qmd"); s = lire("exercices/_01-enonces.qmd"); k = lire("exercices/01-corriges.qmd")
fr = lambda v, n=2: f"{v:.{n}f}".rstrip("0").rstrip(".").replace(".", ","); E = F
dit((f(E(2), E(4)), pentes(E(2), E(4)), f(E(4), E(2)), pentes(E(4), E(2))) == (14, (-1, 1), 12, (0, 0)), "départ et meilleur réglage")
for x, y, v in ((1.9, 4.1, "14,21"), (2.1, 3.9, "13,81"), (4.4, 2, "12,04"), (4.4, 2.2, "12,11"), (8, 4, "17")): dit(fr(f(x, y)) == v and v in q, f"coût en ({x} ; {y})")
dit([round(100 * (f(*p) / 12 - 1), 1) for p in ((4.4, 2), (4.4, 2.2))] == [.3, .9] and round(100 * (17 / 12 - 1)) == 42, "pertes en pour cent")
H = lambda a, b, d: (a * d - b * b, a); a, b, d = courbures(E(4), E(2)); dit((a, b, d) == (F(1, 2), F(1, 2), 2) and H(a, b, d)[0] == F(3, 4), "hessienne du séchoir")
P = [(E(i, 3), E(j, 3)) for i in range(1, 25) for j in range(1, 25)]; dit(all((lambda A, B, D: A > 0 and A * D - B * B == E(3072) / (x * y) ** 4)(*courbures(x, y)) for x, y in P), "déterminant 3 072 / (xy)^4, donc convexe"); dit(all(x * 2 * y * (32 / (x * y)) == 64 and f(x, y) >= 12 for x, y in P), "produit des trois parts et minimum 12")
h = 1e-4; dit(all(abs((f(x + h, y) - f(x - h, y)) / 2 / h - pentes(x, y)[0]) < 1e-5 and abs((f(x, y + h) - f(x, y - h)) / 2 / h - pentes(x, y)[1]) < 1e-5 and abs((pentes(x + h, y)[0] - pentes(x - h, y)[0]) / 2 / h - courbures(x, y)[0]) < 1e-4 and abs((pentes(x, y + h)[0] - pentes(x, y - h)[0]) / 2 / h - courbures(x, y)[1]) < 1e-4 and abs((pentes(x, y + h)[1] - pentes(x, y - h)[1]) / 2 / h - courbures(x, y)[2]) < 1e-4 for x, y in ((2., 4.), (4., 2.), (3., 5.))), "formules des pentes et des courbures")
S = [E(i, 7) for i in range(-7, 8)]; dit(c(1, 1) == 5 and all(c(1 + z, 1) == 5 + z * z and c(1 + z, 1 - z) == 5 - z * z for z in S) and c(2, 0) == 4 and c(E(5, 2), 0) == E(15, 4) and 3 * E(5, 2) - 5 == E(5, 2) and 2 * 2 - 3 * 3 == -5, "les deux machines"); G = [E(i, 10) for i in range(61)]; dit(min(c(x, y) for x in G for y in G) == E(15, 4), "3,75 est le minimum des machines")
g = 3 * 128 ** (1 / 3); x = 128 ** (1 / 3) / 2; dit((round(g, 2), round(x, 2), round(16 - g, 2)) == (15.12, 2.52, .88) and abs(f(x, x, a=2) - g) < 1e-12 and f(4, 2, a=2) == 16, "chauffage deux fois plus cher")
# les propositions, sur des cas au hasard
ok = dict(identite=1, carres=1, nature=1, moyennes=1)
for n in range(300):
    r = random.Random(n); A, B, C = [E(r.randint(1, 30), r.randint(1, 9)) for _ in range(3)]; ok["identite"] &= A ** 3 + B ** 3 + C ** 3 - 3 * A * B * C == (A + B + C) * ((A - B) ** 2 + (B - C) ** 2 + (C - A) ** 2) / 2; ok["moyennes"] &= float(A + B + C) >= 3 * float(A * B * C) ** (1 / 3) - 1e-9
    a, b, d, u, v = [E(r.randint(-6, 6)) for _ in range(5)]
    if a: ok["carres"] &= a * u * u + 2 * b * u * v + d * v * v == a * (u + b / a * v) ** 2 + (a * d - b * b) / a * v * v
    w = np.linalg.eigvalsh(np.array([[a, b], [b, d]], float)); D = a * d - b * b; ok["nature"] &= not D or (D < 0) == (w[0] < 0 < w[1]) and (D > 0 and a > 0) == (w[0] > 0)
for a, z in ok.items(): dit(bool(z), f"résultat « {a} » sur 300 cas au hasard")
# exercices
dit(max((p - 10) * (100 - 2 * p) for p in range(51)) == 20 * 40 == 800, "ex 1"); e2 = lambda x, y: x * x + 2 * y * y - 4 * x - 8 * y; dit(e2(2, 2) == -12 and min(e2(x, y) for x in G for y in G) == -12, "ex 2"); dit([H(*z)[0] for z in ((2, 1, 2), (1, 3, 2), (-2, 0, -1), (1, 2, 4))] == [3, -7, 2, 0], "ex 3"); dit(min((60000 / z + 6 * z, z) for z in range(1, 400)) == (1200, 100), "ex 4"); dit(f(E(6), E(3), K=108) == 18 and pentes(E(6), E(3), K=108) == (0, 0) and f(4, 2, K=108) == 21.5 and round(350 / 18) == 19, "ex 5")
m = [(1, 2), (2, 3), (3, 5)]; Q = lambda u, v: sum((u + v * t - y) ** 2 for t, y in m); dit(Q(E(1, 3), E(3, 2)) == E(1, 6) and all(sum(z * (E(1, 3) + E(3, 2) * t - y) for t, y in m) == 0 for z in (1,)) and sum(t * (E(1, 3) + E(3, 2) * t - y) for t, y in m) == 0, "ex 6"); dit((1 - 3, -1 + 3, -1000 + 30) == (-2, 2, -970), "ex 7"); e8 = lambda x, y: 20 * x + 16 * y - x * x - y * y - x * y; dit((e8(8, 4), e8(10, 8)) == (112, 84) and max(e8(x, y) for x in range(20) for y in range(20)) == 112, "ex 8"); e9 = lambda x, y: x * x + y * y - 4 * x + 2 * y; dit(e9(2, 0) == -4 == min(e9(x, y) for x in G for y in G), "ex 9")
dit(courbures(2, 4)[0] == 2 and round(2 * (1e-15) ** .5, 8) == 6e-8 and round(2 * (4e-15) ** .5, 8) == 1.3e-7, "ex 10"); dit(round(2 ** (1 / 3), 2) == 1.26, "ex 11"); e12 = lambda x, y: (y - x * x) * (y - 3 * x * x); dit(all(e12(z, 2 * z * z) == -z ** 4 for z in S) and all(e12(E(u, 10 ** 4), E(v, 10 ** 4)) > 0 for u in range(-9, 10) for v in range(-9, 10) if (u, v) != (0, 0)), "ex 12")
js = (V.parents[1] / "commun/essai-sechoir.js").read_text(encoding="utf8"); dit("32 / (x * y)]" in js and "1 - 32 / (x * x * y), 2 - 32 / (x * y * y)" in js and "DEPART = [2, 4], BON = [4, 2]" in js, "données de l'essai interactif"); bilan()
