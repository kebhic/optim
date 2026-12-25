"""Rejoue les codes du chapitre 10 et recalcule ses nombres.   python volumes/STK/code/controler_10.py"""
from math import ceil, exp, log, sqrt
from statistics import NormalDist
import random, sys
from pathlib import Path
from rejeu import *
import rejeu
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_10 import lot, cout, effort, total, manque, stock, BETA
rejouer("10-juste-a-temps.qmd"); t = (rejeu.V / "chapitres/10-juste-a-temps.qmd").read_text(encoding="utf8")
vg = lambda x, k=1: f"{x:.{k}f}".replace(".", ","); mil = lambda x: f"{x:,.0f}".replace(",", " "); N = NormalDist(); z = N.inv_cdf(.95)
for K in (5000, 1250, 200, 50): dit(f"| {mil(K)} | {mil(lot(K))} | {mil(1200 / lot(K))} | {mil(cout(K))} |" in t, f"lots, K = {K}")
eg(60 * 5000, 300000, "petits lots sans effort, commandes seules")
# le théorème de l'investissement, contre une recherche directe
for b in (500, 2000, 6000, 12000, 29000, 31000, 50000):
    g = min((total(K) - effort(K) + b * log(5000 / K), K) for K in [5000 * exp(-j / 2000) for j in range(24000)]); C0 = 60000
    k = 2 * b * b / 360000 if C0 > 2 * b else 5000; v = 2 * b * (1 + log(C0 / 2 / b)) if C0 > 2 * b else C0
    dit(abs(g[0] - v) < 1e-3 * v and abs(g[1] / k - 1) < .01, f"théorème, effort {b} : K = {k:.0f}, coût {v:.0f}")
eg(total(200), 31313, "coût optimal", 1e-5); eg(60000 - total(200), 28687, "économie", 1e-4); eg(total(50), 33631, "K = 50", 1e-4); eg(BETA * log(2), 4160, "moitié", 1e-3); eg(total(400) - total(200), 812, "K = 400", 1e-3); eg(100 * (total(400) / total(200) - 1), 2.6, "en %", .01)
# délais
R = lambda L, sL=0: z * sqrt(4 * L + 16 * sL * sL)
for L, s, v in ((15, 2, 18.3), (15, 0, 12.7), (5, 0, 7.4), (2, 0, 4.7)): dit(vg(R(L, s)) == vg(v), f"réserve {L} jours, {R(L, s):.2f}")
dit([round(100 + R(15)), round(20 + R(2)), round((100 + R(15)) / 4), round((20 + R(2)) / 4)] == [113, 25, 28, 6], "stocks moyens et durées")
# kanban
eti = lambda d, L, a, c: ceil(round(d * L * (1 + a) / c, 9)); dit([eti(40, 1.5, .2, 20), eti(40, .75, .2, 20)] == [4, 2], "étiquettes")
def atelier(N_, c, L, dem, vide):
    """Pièce par pièce. vide : étiquette envoyée quand le bac est vide. Renvoie le stock maximal et les pièces manquantes."""
    p, o, r, m, h = N_, 0, [], 0, N_ * c
    for i, d in enumerate(dem):
        p += r.count(i); r = [a for a in r if a > i]; h = max(h, p * c + o)
        for _ in range(d):
            if o == 0 and p: p -= 1; o = c; r += [] if vide else [i + L]
            if o: o -= 1; r += [i + L] if vide and o == 0 else []
            else: m += 1
    return h, m
random.seed(1); ok = ok2 = True; trop = 0
for _ in range(1500):
    c, L, M = random.randint(2, 9), random.randint(1, 8), random.randint(1, 6); dem = [random.choice((0, M)) if random.random() < .5 else random.randint(0, M) for _ in range(300)]
    pire = max(sum(dem[j:j + L + 1]) for j in range(300)); n = max(1, ceil(pire / c)); h, m = atelier(n, c, L, dem, False); ok &= m == 0 and h <= (n + 1) * c
    h, m = atelier(n + 1, c, L, dem, True); ok2 &= m == 0 and h <= (n + 1) * c; trop += n > 1 and atelier(n - 1, c, L, dem, False)[1] > 0
dit(ok, "1 500 ateliers, règle du chapitre : aucune rupture, stock sous la limite"); dit(ok2, "règle du bac vide, une étiquette de plus"); dit(trop > 0, f"avec une étiquette de moins, rupture dans {trop} cas sur 1 500 : la règle suffit, sans être toujours nécessaire")
# blocage
a, b = R(15), R(2)
for j in (5, 10, 20, 30): dit(f"| {j} jours | {vg(manque(a, 200, 4 * j))} | {vg(manque(b, 40, 4 * j))} |" in t, f"blocage {j} jours")
random.seed(2)
for s, Q in ((a, 200), (b, 40)): eg(sum(max(80 - s - Q * random.random(), 0) for _ in range(400000)) / 4e5, manque(s, Q, 80), "simulation du manque", .01)
E = 63822 - total(200) - 300 * b; d = manque(b, 40, 80) - manque(a, 200, 80); eg(60000 + 300 * a, 63822, "ancienne", 1e-4); eg(total(200) + 300 * b, 32700, "petits lots", 1e-3); eg(E, 31113, "gain", 1e-3); eg(d, 44, "sacs de plus", 1e-2); eg(12 * 1000 * d / E, 17, "mois", .01); dit(5000 * d / E > 7, "plus de sept ans")
f = lambda s, Q, L: L + 300 * s + 500 * manque(s, Q, 80); L = [(60000, a, 200), (total(200), b, 40), (total(200), 56, 40)]
dit("| Réserve | " + " | ".join(mil(300 * s) for _, s, _ in L) + " |" in t, "réserves"); dit("| Blocages, en moyenne | " + " | ".join(mil(500 * manque(s, Q, 80)) for _, s, Q in L) + " |" in t, "blocages " + str([round(500 * manque(s, Q, 80)) for _, s, Q in L])); dit(f"{mil(f(a, 200, 60000))} | {mil(f(b, 40, total(200)))} | [{mil(f(56, 40, total(200)))}]" in t, "totaux " + str([round(f(s, Q, c)) for c, s, Q in L]))
def meilleure(h, fr, pi, Q, m): return min((h * s / 100 + fr * pi * manque(s / 100, Q, m), s / 100) for s in range(0, 20001))[1]
eg(meilleure(300, .5, 1000, 40, 80), 56, "réserve par balayage", 1e-3)
for h, fr, pi, Q, m in ((300, .2, 2000, 40, 80), (300, .1, 1000, 40, 80), (300, .5, 1000, 200, 80), (100, 1, 900, 60, 50)): eg(meilleure(h, fr, pi, Q, m) + 1, (max(m - Q * h / fr / pi, 0) if h < fr * pi else 0) + 1, "théorème de la réserve", 1e-3)
# exercices
q = lambda K: sqrt(2 * K * 1000 / 200); dit([q(4000), q(40), round(q(250), 9)] == [200, 20, 50], "ex 1"); dit([vg(1.645 * 3 * sqrt(L_)) for L_ in (16, 4, 1)] == ["19,7", "9,9", "4,9"], "ex 2")
dit([eti(60, 2, .1, 25), eti(60, 1, .1, 25)] == [6, 3], "ex 3"); eg(8000 * (1 + 1.609), 20900, "ex 4", 2e-3); eg(2 * 4000**2 / 2e5, 160, "ex 4 K"); eg(2400 / 20, 120, "ex 5"); eg(240 / 20, 12, "ex 5")
eg((212.7 - 40) / 200, .86, "ex 6", .01); eg((44.7 - 40) / 40, .12, "ex 6", .03); eg(manque(12.7, 200, 80) / manque(12.7, 200, 40), 6, "ex 6 rapport", .02)
eg(120 + 1.96 * 12, 143.5, "ex 8", 1e-3); dit(ceil(143.52 / 20) == 8, "ex 8 étiquettes"); eg(N.cdf(40 / 12), .9996, "ex 8 service", 1e-4)
for x in (10, 15): g = min((cout(K) + x * (5000 - K), K) for K in range(0, 5001, 5)); dit(g[1] == (0 if x == 10 else 5000), f"ex 9, a = {x}")
g = min((cout(K) + 169706 / sqrt(K), K) for K in range(1, 5001)); eg(g[1], 200, "ex 11", .01); eg(2**.25, 1.19, "ex 11 ventes doublées", 1e-3); dit([vg(p / (31113 / 44)) for p in (1000, 2000, 5000)] == ["1,4", "2,8", "7,1"], "ex 12"); bilan()
