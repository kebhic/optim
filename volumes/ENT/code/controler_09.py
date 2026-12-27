"""Rejoue les codes du chapitre 9 et recalcule ses nombres.   python volumes/ENT/code/controler_09.py"""
import random, re, sys
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from rejeu import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_09 import *
import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
rejouer("09-mixtes.qmd"); lire = lambda f: (V / f).read_text(encoding="utf8"); q = lire("chapitres/09-mixtes.qmd"); s = lire("exercices/09-enonces.qmd"); sp = lambda v: re.sub(r"[\s*]", "", v)
def tab(t_, tete):
    L = t_[t_.index("| " + tete):].split("\n\n")[0].split("\n")[2:]; return [[c.replace("**", "").strip() for c in x.strip().strip("|").split("|")] for x in L]
def modele(d=VENTE, f=LANCER, h=GARDER, M=None, mini=0, entier=0, coupes=()):
    """Variables x, s, y. Rend (coût, x, s, y)."""
    n = len(d); M = [sum(d)] * n if M is None else [M] * n if isinstance(M, (int, float)) else M; A, lo, hi = [], [], []; f = [f] * n if not isinstance(f, list) else f
    def l_(r, a, b): A.append(r); lo.append(a); hi.append(b)
    for k in range(n):
        r = np.zeros(3 * n); r[k], r[n + k] = 1, -1
        if k: r[n + k - 1] = 1
        l_(r, d[k], d[k]); r = np.zeros(3 * n); r[k], r[2 * n + k] = 1, -M[k]; l_(r, -np.inf, 0); r = np.zeros(3 * n); r[k], r[2 * n + k] = 1, -mini; l_(r, 0, np.inf)
    for S, b in coupes:
        r = np.zeros(3 * n); r[n + b] = -1
        for k in S: r[k] = 1; r[2 * n + k] = -sum(d[k:b + 1])
        l_(r, -np.inf, 0)
    r = milp(np.r_[np.zeros(n), np.full(n, float(h)), np.array(f, float)], constraints=LinearConstraint(np.array(A), lo, hi), bounds=Bounds(0, np.r_[np.full(2 * n, np.inf), np.ones(n)]), integrality=np.r_[np.zeros(2 * n), np.full(n, entier)]); return (r.fun, *np.split(r.x, 3))
def fort(d=VENTE, f=LANCER, h=GARDER):
    """Limite du modèle avec une part par semaine."""
    n = len(d); P = [(a, k) for a in range(n) for k in range(a, n)]; c = np.r_[np.full(n, float(f)), [h * (k - a) * d[k] for a, k in P]]; A, lo, hi = [], [], []
    for k in range(n): A.append(np.r_[np.zeros(n), [float(b == k) for _, b in P]]); lo.append(1); hi.append(1)
    for i, (a, k) in enumerate(P): r = np.zeros(n + len(P)); r[a] = -1; r[n + i] = 1; A.append(r); lo.append(-np.inf); hi.append(0)
    return milp(c, constraints=LinearConstraint(np.array(A), lo, hi), bounds=Bounds(0, 1)).fun
def gains(v, d=VENTE, h=GARDER): return [[max(0, v[k] - h * (k - a) * d[k]) for k in range(a, len(d))] for a in range(len(d))]
val = lambda *a, **k: round(modele(*a, **k)[0], 2)
dit([int(v) for v in tab(q, "Semaine | 1")[0][1:]] == VENTE + [230] and [int(v) for v in tab(s, "Semaine | 1")[0][1:]] == VENTE, "données"); dit((cout((1, 2, 3, 4, 5)), cout((1,)), cout((1, 2, 4))) == (600, 1060, 520) and sorted(cout(S) for S in plans())[:2] == [520, 540] and len(plans()) == 16 and val(entier=1) == 520, "le meilleur plan"); G, T = exacte()
dit([[int(sp(v)) if v else None for v in r[1:]] for r in tab(q, "Jusqu'à | 1")] == [r + [None] * (5 - len(r)) + [min(r)] for r in T] and G == [0, 120, 220, 320, 440, 520], "le tableau de la méthode exacte"); dit(52 * 53 // 2 == 1378 and round(2 ** 51 / 1e15, 1) == 2.3, "nombre de cases et de plans"); dit(pressee() == (1, 3, 5) and cout((1, 3, 5)) == 580 and round(100 * 60 / 520) == 12, "règle pressée")
dit((val(M=2300), val(), val(M=[230, 190, 140, 100, 40])) == (12, 120, 278.73) and abs(fort() - 520) < 1e-6, "limites 12, 120, 278,73 et 520"); v = [b - a for a, b in zip(G, G[1:])]; dit(v == [120, 100, 100, 120, 80] and [sum(g) for g in gains(v)] == [120, 120, 100, 120, 80] == [int(r[2]) for r in tab(q, "Production | Gains")], "prix et gains")
def boucle(d=VENTE, f=LANCER, h=GARDER):
    K, J = [], []
    while 1:
        z, x, s_, y = modele(d, f, h, coupes=K); N = []
        for b in range(len(d)):
            S = [k for k in range(b + 1) if x[k] > sum(d[k:b + 1]) * y[k] + 1e-7]
            if sum(x[k] - sum(d[k:b + 1]) * y[k] for k in S) > s_[b] + 1e-6: N.append((S, b))
        J.append((round(z, 2), len(N)));
        if not N: return J, z
        K += N
J, z = boucle(); L = [[r[1], float(r[2].replace(",", "."))] for r in tab(q, "Tour | Coupes")]; dit([a[1] for a in L] == [round(a[0], 1) if a[0] != 459.13 else a[0] for a in J] and [int(a[0]) for a in L[1:]] == [a[1] for a in J[:-1]] and sum(a[1] for a in J) == 16, "tours de coupes")
dit([[int(r[0]), int(r[1])] for r in tab(q, "Lot maximum")] == [[C, val(M=C, entier=1)] for C in (100, 90, 80, 60)] and all(tuple(map(int, r[2].split(", "))) == tuple(modele(M=int(r[0]), entier=1)[1].round().astype(int)) for r in tab(q, "Lot maximum")), "lot maximum"); dit(val(mini=60, entier=1) == 560 and list(modele(mini=60, entier=1)[1].round()) == [60, 70, 0, 100, 0], "lot minimum")
ok = dict(exacte=1, limite_M=1, parfait=1, prix=1, coupes=1, boucle=1); N = 60
for z_ in range(N):
    r = random.Random(z_); n = r.randint(3, 6); d = [r.randint(1, 60) for _ in range(n)]; f, h = r.randint(20, 200), r.randint(1, 4); G_, _ = exacte(d, f, h); m = modele(d, f, h, entier=1); ok["exacte"] &= abs(m[0] - G_[-1]) < 1e-5 and G_[-1] == min(cout(S, d, f, h) for S in plans(n)); M = r.randint(max(d), 3 * sum(d)); ok["limite_M"] &= abs(modele(d, f, h, M=M)[0] - f * sum(d) / M) < 1e-5; ok["parfait"] &= abs(fort(d, f, h) - G_[-1]) < 1e-5; v = [b - a for a, b in zip(G_, G_[1:])]; ok["prix"] &= all(sum(g) <= f for g in gains(v, d, h)) and all(F(v[k], d[k]) - h * k >= F(v[k + 1], d[k + 1]) - h * (k + 1) for k in range(n - 1))
    x, y = [0] * n, [r.random() < .5 for _ in range(n)]; y[0] = 1; st, S_ = 0, []   # plan au hasard, qui livre tout
    for k in range(n):
        reste = sum(d[k + 1:next((i for i in range(k + 1, n) if y[i]), n)]) if y[k] else 0
        if y[k]: x[k] = max(0, d[k] + reste - st) + r.choice([0, r.randint(0, 30)])
        st += x[k] - d[k]; S_.append(st)
    assert min(S_) >= 0; ok["coupes"] &= all(sum(x[k] for k in range(b + 1) if g[k]) <= sum(sum(d[k:b + 1]) * y[k] for k in range(b + 1) if g[k]) + S_[b] for b in range(n) for g in product((0, 1), repeat=b + 1)); ok["boucle"] &= abs(boucle(d, f, h)[1] - G_[-1]) < 1e-4
for a, x in ok.items(): dit(bool(x), f"résultat « {a} » sur {N} cas au hasard")
# exercices
dit(cout((1, 3, 4)) == 540, "ex 1"); dit([cout(S, VENTE[:3]) for S in ((1,), (1, 2), (1, 3), (1, 2, 3))] == [380, 320, 340, 360], "ex 2"); dit(exacte([20, 30, 10], 50, 1) == ([0, 50, 80, 100], [[50], [80, 100], [100, 110, 130]]), "ex 3"); dit([round(120 * 230 / M, 1) for M in (460, 1000, 100)] == [60, 27.6, 276] and val(M=460) == 60 and val(M=100, entier=1) == 520, "ex 4")
A, B, C, D = (1, 4), (1, 2, 4), (1, 2, 3, 4), (1, 2, 3, 4, 5); dit([cout(S, h=1) for S in (A, B, C, D)] == [410, 440, 520, 600] and [cout(S, h=2) for S in (A, B, C, D)] == [580, 520, 560, 600] and [cout(S, h=3) for S in (B, C, D)] == [600] * 3 and cout(A, h=F(4, 3)) == cout(B, h=F(4, 3)) and all(cout(S, h=k) == a + b * k for S, a, b in ((A, 240, 170), (B, 360, 80), (C, 480, 40)) for k in (1, 5)), "ex 5")
f6 = [120, 120, 60, 120, 120]; dit(exacte(f=f6) == ([0, 120, 220, 280, 400, 480], [[120], [220, 240], [380, 320, 280], [740, 560, 400, 400], [1060, 800, 560, 480, 520]]) and cout((1, 3, 4), f=f6) == 480, "ex 6"); v = [120, 80, 120, 120, 80]; dit([sum(g) for g in gains(v)] == [120, 120, 120, 120, 80] and sum(v) == 520 and sum(gains([120, 100, 120, 120, 80])[1]) == 140, "ex 7"); dit(90 * 40 + 50 * 50 == 6100 and round(6100 / 230, 1) == 26.5, "ex 8")
dit([cout(S) for S in ((1, 3), (1, 4), (1, 5), (1, 3, 4), (1, 3, 5), (1, 4, 5), (1, 3, 4, 5))] == [620, 580, 860, 540, 580, 620, 580] and min(cout(S) for S in plans() if 2 not in S) == 540, "ex 9"); dit((-(-90 // 80), -(-190 // 80), 90 / 80, 190 / 80) == (2, 3, 1.125, 2.375), "ex 10"); dit(val(mini=120, entier=1) == 660 and 240 + 2 * (90 + 40 + 0 + 60 + 20) == 660, "ex 11"); m = lambda k: F(120, k) + 20 * F(k - 1, 2); dit(m(3) == m(4) == 60 and m(5) > 60 and pressee([1] * 12, 120, 20) == (1, 5, 9), "ex 12")
js = (V.parents[1] / "commun/essai-lots.js").read_text(encoding="utf8"); dit(str(VENTE) in js and "F = 120, H = 2" in js, "données de l'essai interactif"); bilan()
