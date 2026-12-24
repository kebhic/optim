"""Rejoue les codes du chapitre 8 et recalcule ses nombres.   python volumes/STK/code/controler_08.py"""
from math import sqrt, exp
from statistics import NormalDist
import random
from rejeu import *
import rejeu
rejouer("08-suivi-continu-periodique.qmd"); t = (rejeu.V / "chapitres/08-suivi-continu-periodique.qmd").read_text(encoding="utf8")
N = NormalDist(); z = N.inv_cdf(.95); G = lambda x: N.pdf(x) - x * (1 - N.cdf(x)); mil = lambda x: f"{x:,.0f}".replace(",", " "); vg = lambda x, k=1: f"{x:.{k}f}".replace(".", ",")
s = lambda R, L=15, sd=2: z * sd * sqrt(R + L); C = lambda R, m=1, K=5000: K * 300 / R + m * 300 * (2 * R + s(R))
for nom, R in (("Continu", 0), ("Tous les 50 jours", 50)): dit(f"| {nom} | {15 + R} | {vg(s(R))} | {mil(300 * s(R))} |" in t, f"tableau du prix, {nom}")
eg(2 * sqrt(50), 14, "écart-type des commandes", .02); eg(260 + s(50), 286.5, "niveau", 1e-3); eg(300 * (s(50) - s(0)), 4135, "surcoût", 2e-4); dit(13 < 4135 / 300 < 14, "moins de 14 DA par jour")
eg(s(0, 120), 36, "délai long, continu", 2e-3); eg(s(50, 120), 42.9, "délai long, périodique", 1e-3); eg(s(50, 120) - s(0, 120), 6.9, "écart", 1e-2)
b = min((k / 100 for k in range(1000, 9000)), key=C); eg(b, 47.6, "meilleure période", 1e-3); eg(C(b), 67881, "coût minimal", 1e-5); eg(C(50), 67957, "coût à 50 jours", 1e-5); dit(max(C(40), C(55)) < 1.015 * C(b), "de 40 à 55 jours, moins de 1,5 %")
f = lambda R: 4 * (15 + R / 2) + z * sqrt(4 * (15 + R / 2) + 16 * R * R / 12)
for R, a in ((1, 75.1), (5, 86.7), (10, 104)): eg(f(R), a, f"point de commande, comptage tous les {R} jours", 1e-3)
random.seed(8); T = []; k, p, q = 0, exp(-4), exp(-4)
for i in range(4096):
    while (i + .5) / 4096 > q: k += 1; p *= 4 / k; q += p
    T.append(k)
def simuler(R, regle, depart, J=1500000):
    """Service par livraison et stock moyen ; contrôle au début du jour, tous les R jours."""
    st = pos = depart; recu = [0] * 16; n = ok = 0; tot = 0; v = random.choices(T, k=J)
    for j in range(J):
        i = j & 15; x = v[j]; c = recu[i]
        if c: n += 1; ok += st >= 0; st += c; recu[i] = 0
        if j % R == 0:
            c = regle(pos)
            if c: pos += c; recu[(i + 15) & 15] = c
        tot += st - x / 2; st -= x; pos -= x
    return ok / n, tot / J
for R, a, sv, stk in ((1, 75, .952, 113.5), (5, 87, .953, 117.5), (10, 104, .95, 124.5)):
    u, w = simuler(R, lambda p: 200 if p <= a else 0, a + 200); dit(abs(u - sv) < .006, f"simulation, tous les {R} jours, service {u:.4f}"); eg(w, stk, "stock moyen", 5e-3)
u, w = simuler(50, lambda p: 287 - p, 287, 3000000); dit(abs(u - .954) < .006, f"simulation, 50 jours, service {u:.4f}"); eg(w, 127, "stock moyen", 5e-3)
c = (1.5e6 / 35, 600 * 70, 600 * s(35)); dit(all(mil(x) in t for x in (*c, sum(c), 600 * s(0), 120000 + 600 * s(0))), f"camion commun : {[round(x) for x in c]}, {sum(c):.0f} et {120000 + 600 * s(0):.0f}"); eg(50 / sqrt(2), 35, "période commune", .02); eg(1 - sum(c) / (120000 + 600 * s(0)), .23, "économie", .03); eg(s(35), 23.3, "réserve, 35 jours", 2e-3)
eg(600 * (s(35) - s(0)), 6300, "réserves en plus", 3e-3); eg(120000 - c[0] - c[1], 35000, "camion et demi-lots en moins", 5e-3)
# exercices
eg(250 + z * 15, 274.7, "ex 1", 1e-3); eg(z * 9, 14.8, "ex 1 continu", 1e-3); dit((287 - 40, 287 - 130, 287 + 12) == (247, 157, 299), "ex 2"); dit(6000 - 4135 == 1865 and 4135 - 3000 == 1135, "ex 3"); eg(1 - s(0, 120) / s(50, 120), .16, "ex 4", .01)
eg(z * sqrt(124), 18.3, "ex 5 continu", 2e-3); eg(z * sqrt(65 * 4 + 64), 29.6, "ex 5 périodique", 1e-3); eg(50 / sqrt(3), 28.9, "ex 6", 2e-3); eg(60000 * sqrt(3), 103923, "ex 6 coût", 1e-5); eg(s(29), 21.8, "ex 6 réserve", 1e-3); eg(C(29, 3), 123563, "ex 6 total", 1e-5); eg(3 * (60000 + 300 * s(0)), 191467, "ex 6 séparé", 1e-5); eg(1 - C(29, 3) / 191467, .35, "ex 6 économie", .02)
e = lambda K, m: sqrt(2 * K * 1200 * 300 * m); eg(e(4000, 1), 53666, "ex 7", 1e-5); eg(e(5000, 2), 84853, "ex 7 commun", 1e-5); eg(1 - e(5000, 2) / 2 / e(4000, 1), .21, "ex 7 économie", .01); eg(e(8000, 2), 2 * e(4000, 1), "ex 7 aucun coût commun")
eg(100 + s(10), 116.4, "ex 8", 1e-3); eg(300 * (100 + s(10) - f(10)), 3700, "ex 8 économie", 1e-2); R = 50
for _ in range(2): R = sqrt(1.5e6 / (600 + 300 * z / sqrt(R + 15))); eg(R, 47.6, "ex 9", 1e-3)
h = [r * r * (-1.5e6 / r / r + 600 + 300 * z / sqrt(r + 15)) for r in range(1, 300)]; dit(all(a < b for a, b in zip(h, h[1:])), "ex 9 fonction croissante")
o = 2 * sqrt(65); eg(1 - o * G(z) / 200, .998, "ex 10", 1e-3); eg(G(.78), .1245, "ex 10 G", 1e-3); eg(G(.78) * o, 2, "ex 10 manque", 5e-3); eg(260 + .78 * o, 272.6, "ex 10 S", 1e-4)
for n_, a in ((3, 5), (12, 1.625)):
    d = [random.gauss(0, 1) for _ in range(300000)]; l = 3 / n_; q = [d[i - 1] + l * sum(d[i - n_:i]) - l * sum(d[i - 1 - n_:i - 1]) for i in range(n_ + 1, len(d))]; eg(sum(x * x for x in q) / len(q), a, f"ex 11, n = {n_}", .015)
eg(sqrt(3e6 * 1500), 67082, "ex 12", 1e-5); eg(sqrt(3e6 * 1200) + sqrt(3e6 * 300), 90000, "ex 12 séparé"); bilan()
