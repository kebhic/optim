"""Rejoue les codes du chapitre 6 et recalcule ses nombres.   python volumes/STK/code/controler_06.py"""
from math import sqrt, exp, log, lgamma, comb
from statistics import NormalDist
import random, re
from rejeu import *
import rejeu
rejouer("06-stock-de-securite.qmd"); t = (rejeu.V / "chapitres/06-stock-de-securite.qmd").read_text(encoding="utf8")
N = NormalDist(); Z = N.inv_cdf; F = N.cdf; G = lambda z: N.pdf(z) - z * (1 - F(z)); s = sqrt(60); vg = lambda x, k: f"{x:.{k}f}".replace(".", ",")
mil = lambda x: f"{x:,.0f}".replace(",", " ")
po = lambda m, n=400: [exp(-m + k * log(m) - lgamma(k + 1)) for k in range(n)]
eg(90 * 300, 27000, "pire cas"); eg(s, 7.75, "écart-type", 1e-3)
for p, z, g in re.findall(r"^\| ([\d,]+) % \| ([\d,]+) \| (0,\d+) \|$", t, re.M):
    q = float(p.replace(",", ".")) / 100; dit(abs(Z(q) - float(z.replace(",", "."))) < 6e-4 and vg(G(Z(q)), 4) == g, f"table normale, {p} %")
for p, a in ((90, "69,9"), (95, "72,7"), (99, "78,0"), (99.9, "83,9")):
    k = Z(p / 100) * s; e = vg(p, 1).replace(",0", ""); dit(f"| {e} % | {vg(k, 1)} sacs | {a} | {mil(300 * k)} DA |" in t and vg(60 + k, 1) == a, f"tableau du prix, {e} %")
eg(300 * s * .01 / N.pdf(Z(.9)), 132, "un point à 90 %", 5e-3); eg(300 * s * .01 / N.pdf(Z(.99)), 870, "un point à 99 %", 5e-3); e = 1e-6; eg((Z(.9 + e) - Z(.9 - e)) / 2 / e, 1 / N.pdf(Z(.9)), "dérivée", 1e-5)
v = sum((a - 15)**2 for a in range(12, 19)) / 7; eg(v, 4, "variance du délai"); eg(sqrt(60 + 16 * v), 11.14, "écart-type, délai aléatoire", 1e-3)
for w, a in ((124, "18,3"), (104, "16,8"), (76, "14,3"), (60, "12,7")): dit(vg(Z(.95) * sqrt(w), 1) == a and f"| {a} sacs |" in t, f"transporteur, variance {w}")
for a, b, c, d in ((0, "3,1", "98,5", 60), (Z(.9), "0,37", "99,8", 69.9), (Z(.95), "0,16", "99,9", 72.7), (Z(.99), "0,03", "99,99", 78)):
    dit(vg(s * G(a), len(b) - 2) == b and vg(100 * (1 - s * G(a) / 200), len(c) - 3) == c and abs(60 + a * s - d) < .06, f"service, r = {d}")
eg(1 - s * G(0) / 50, .938, "commandes de 50", 1e-3); eg(sum(max(0, 60 + s * (N.inv_cdf((k + .5) / 200000)) - 72.7) for k in range(200000)) / 200000, s * G(12.7 / s), "manque moyen, par intégration", 1e-3)
eg(4 * Z(.95) * s, 51, "quatre réserves", 1e-2); eg(2 * Z(.95) * s, 25.5, "réserve commune", 1e-2); eg(2 * Z(.95) * s * 300, 7600, "économie", 1e-2)
B = lambda k: sum(comb(15, j) * .1**j * .9**(15 - j) for j in range(k + 1)); w = 12 * sqrt(15); eg(60 + Z(.95) * w, 136.4, "gros clients", 1e-3); eg(B(3), .944, "service réel", 1e-3); eg(60 + Z(.99) * w, 168, "gros clients, 99 %", 1e-2); eg(B(4), .987, "service réel", 1e-3)
random.seed(6); L = exp(-4)  # comptage le soir : dépassement du point de commande
def tire():
    k, p = 0, random.random()
    while p > L: k += 1; p *= random.random()
    return k
x, u, ok, n = 273, 0, 0, 30000
for _ in range(n):
    while x > 73: x -= tire()
    u += 73 - x; x -= sum(tire() for _ in range(15)); ok += x >= 0; x += 200
eg(u / n, 2, "passage sous le point", .03); eg(ok / n, .923, "service réel", 5e-3)
# exercices
eg(90 + Z(.95) * 9, 104.8, "ex 1", 1e-3); eg(90 + Z(.99) * 9, 110.9, "ex 1", 1e-3); eg(Z(.95) * 18, 29.6, "ex 2", 1e-3); eg(Z(.95) * 18 * 50, 1480, "ex 2 coût", 1e-3); eg(.95**12, .54, "ex 3", 1e-3); eg(.9**(1 / 12), .9913, "ex 3 taux", 1e-4); eg(180 / 3, 60, "ex 4")
eg(G(1), .0833, "ex 5", 1e-3); eg(1 - 40 * G(1) / 400, .992, "ex 5", 1e-3); eg(1 - 40 * G(1) / 100, .967, "ex 5", 1e-3); eg(Z(.975) * 12, 23.5, "ex 6 A", 1e-3); eg(Z(.975) * sqrt(481), 43, "ex 6 B", 1e-3)
for z, g in ((.3, .2668), (.32, .2592), (.35, .2481)): eg(G(z), g, "ex 7", 3e-4)
eg(s * G(.32267), 2, "ex 7 manque", 1e-4); eg(F(.32), .626, "ex 7 taux", 1e-3)
y = [52, 61, 70, 58, 49, 66, 63, 61]; dit(sum(y) == 480 and sum((a - 60)**2 for a in y) == 336, "ex 8"); eg(60 + Z(.95) * sqrt(48), 71.4, "ex 8 r", 1e-3)
eg(sqrt(.75), .87, "ex 9", 5e-3); m = 10**6; eg(sqrt(m + m * (m - 1) * .3) / m, sqrt(.3), "ex 9 limite", 1e-4)
W = 1000 * Z(.975) + 4000 * Z(.9); eg(W, 7086, "ex 10 W", 1e-4); a = 60 * (G(Z(.975)) + G(Z(.9))); eg(a, 3.41, "ex 10", 1e-3); eg(120 * G(W / 5000), 4.24, "ex 10 unique", 1e-3); eg(F(W / 5000), .922, "ex 10 taux", 1e-3)
dit(all(60 * (G(k / 1000) + G((W - k) / 4000)) >= a - 1e-9 for k in range(-2000, 6000, 5)), "ex 10 minimum, par balayage")
eg(sqrt(19) * s, 33.8, "ex 11", 2e-3); h = sqrt(19); dit(abs(.05 * h - .95 / h) < 1e-12 and abs(.05 * h * h + .95 / h / h - 1) < 1e-12, "ex 11, borne atteinte par une loi à deux valeurs")
for k, p in ((2, .816), (3, .944), (4, .987), (5, .998)): eg(B(k), p, "ex 12", 1e-3)
dit(B(3) < .95 <= B(4) < .99 <= B(5), "ex 12 seuils"); bilan()
