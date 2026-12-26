"""Rejoue les codes du chapitre 6 et recalcule ses nombres.   python volumes/PRJ/code/controler_06.py"""
import random, re, sys
from pathlib import Path
from scipy.optimize import linprog
from rejeu import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_06 import *
rejouer("06-temps-cout.qmd"); q = (V / "chapitres/06-temps-cout.qmd").read_text(encoding="utf8"); C = total()
def pl(h=0, F=None, av=AVANT, d=DUREE, g=GAIN, c=PRIX):
    X = list(av); n = len(X); A, b = [], []
    for x in X:
        for p in list(av[x]): r = [0] * (2 * n + 1); r[X.index(p)] = 1; r[X.index(x)] = -1; r[n + X.index(p)] = -1; A.append(r); b.append(-d[p])
        r = [0] * (2 * n + 1); r[X.index(x)] = 1; r[n + X.index(x)] = -1; r[-1] = -1; A.append(r); b.append(-d[x])
    r = linprog([0] * n + [c[x] for x in X] + [h], A, b, bounds=[(0, None)] * n + [(0, g[x]) for x in X] + [(0, F)]); return round(r.x[-1], 5), round(r.fun, 4), {x: round(r.x[n + i], 4) for i, x in enumerate(X) if r.x[n + i] > 1e-6}, -round(r.upper.marginals[-1], 4), len(A), 2 * n + 1
N = lambda s: int(re.sub(r"\D", "", s))
dit([tuple(map(N, r)) for r in re.findall(r"^\| (\d+) \| (\d+) \| (\d+) \| ([*\d]+) \|$", q, re.M)][:6] == [(D, G6[D], 48 * D, C[D]) for D in range(18, 12, -1)], "tableau du coût total")
A = {D: k + 40 * max(0, D - 14) for D, k in C.items()}; B = {D: k - 20 * max(0, 15 - D) for D, k in C.items()}
dit([tuple(map(N, r)) for r in re.findall(r"^\| (\d+) \| ([*\d]+) \| ([*\d ]+) \| ([*\d]+) \|$", q, re.M)][-6:] == [(D, C[D], A[D], B[D]) for D in range(18, 12, -1)] and (min(A, key=A.get), min(B, key=B.get)) == (14, 13), "prime et pénalité")
r = pl(48); dit(r[:3] == (15, 825, {"C": 3, "G": 1}) and r[4] == 21, "programme linéaire : 825, 21 contraintes"); dit([pl(h)[0] for h in (20, 35, 47, 55, 70)] == [18, 16, 15, 14, 13], "tableau des loyers")
dit(all(pl(F=F)[1] == G6[F] for F in range(13, 18)) and all(abs(pl(F=F)[1] - prix_moindre(F)) < 1e-4 for F in (13.3, 14.5, 15.5, 16.2, 17.7)) and [pl(F=F)[3] for F in (17, 15.5, 14.5, 13.5)][1:] == [45, 50, 60] and pl(F=17.5)[3] == pl(F=16.5)[3] == 30, "courbe des prix et prix fictifs"); dit(pl(0, 8, P5, D5, G5, C5)[1] == 40, "petit exemple : 40")
lim = lambda y: 834 + 2 * y["A"] - 3 * y["C"] + 7 * y["H"] + 5 * y["F"]; dit(33 * 18 + 15 * 16 == 834 and all(lim(dict(zip("ACFGH", z))) <= 48 * tot(d=court(DUREE, dict(zip("ACFGH", z))))[1] + sum(PRIX[x] * k for x, k in zip("ACFGH", z)) for z in product(range(2), range(4), range(3), range(2), range(2))), "preuve à la main")
o1 = o2 = o3 = True
for g in range(60):
    r = random.Random(g); L = "PQRST"[:r.randint(2, 5)]; av = {x: "".join(p for p in L[:i] if r.random() < .5) for i, x in enumerate(L)}; d = {x: r.randint(2, 6) for x in L}; ga = {x: r.randint(0, 2) for x in L}; pr = {x: r.randint(1, 9) for x in L}; m = {k: v[0] for k, v in meilleur(av, d, ga, pr).items()}; K = sorted(m, reverse=True)
    e = {D: min(m[k] for k in K if k <= D) for D in range(K[-1], K[0] + 1)}; u = [e[D] - e[D + 1] for D in range(K[0] - 1, K[-1] - 1, -1)]; o1 &= u == sorted(u) and all(abs(pl(0, D, av, d, ga, pr)[1] - e[D]) < 1e-3 for D in e); av0 = 99
    for h in range(0, 30, 3):
        D = K[0]
        while D - 1 in e and e[D - 1] - e[D] <= h: D -= 1
        o2 &= h * D + e[D] == min(h * k + e[k] for k in e); o3 &= D <= av0; av0 = D
dit(o1, "convexité et solutions entières, 60 réseaux au hasard"); dit(o2, "règle d'arrêt, 60 réseaux"); dit(o3, "plus une semaine coûte, plus on se presse")
# exercices
c = lambda h, g: {D: h * D + k for D, k in g.items()}; m = lambda x: min(x, key=x.get)
LY = {8: 0, 7: 9, 6: 18, 5: 37}; SA = {9: 0, 8: 6, 7: 19, 6: 34}; dit(list(c(12, LY).values()) == [96, 93, 90, 97], "ex 1"); dit(list(c(14, SA).values()) == [126, 118, 117, 118], "ex 2"); dit(m(c(40, G6)) == 16 and c(40, G6)[16] == 700 and c(40, G6)[15] == 705, "ex 3"); dit(len({c(9, LY)[k] for k in (8, 7, 6)}) == 1 and [m(c(h, LY)) for h in (8, 15, 20)] == [8, 6, 5], "ex 4")
dit(825 + 30 < 864 < 825 + 45, "ex 5"); e = {D: 20 * D + G6[D] + 35 * max(0, D - 16) for D in G6}; dit([e[k] for k in (18, 17, 16, 15)] == [430, 405, 380, 405] == [430, 405, 380, 405] and m(e) == 16, "ex 6"); r = pl(25, None, P5, D5, G5, C5); dit(r[:2] == (9, 235) and r[4] == 9 and [25 * D + k for D, k in ((10, 0), (9, 10), (8, 40))] == [250, 235, 240], "ex 7")
dit((48 * 15.5 + prix_moindre(15.5), 48 * 14.5 + prix_moindre(14.5)) == (826.5, 826), "ex 8"); dit(30 * 18 + 5 * 16 == 620 == pl(35)[1] and [PRIX[x] - k for x, k in zip("ACHFG", (35, 30, 30, 5, 5))] == [15, 0, 10, 15, 10], "ex 9"); dit([27 * D + k for D, k in ((18, 0), (17, 30), (16, 60), (15, 80), (14, 130))] == [486, 489, 492, 485, 508], "ex 10")
dit([min(c(h, G6).values()) for h in (0, 30, 45, 48, 50, 60, 70)] == [0, 540, 780, 825, 855, 995, 1125] and all(c(h, G6)[D] == min(c(h, G6).values()) for h, D in ((30, 16), (45, 15), (50, 15), (60, 14))), "ex 11"); dit(abs(prix_moindre(16 - 40 / 45) - 100) < 1e-9 and round(16 - 40 / 45, 2) == 15.11, "ex 12"); bilan()
