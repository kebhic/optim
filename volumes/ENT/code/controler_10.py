"""Rejoue les codes du chapitre 10 et recalcule ses nombres.   python volumes/ENT/code/controler_10.py"""
import random, re, sys
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from rejeu import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_10 import *
import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
rejouer("10-non-lineaires.qmd"); lire = lambda f: (V / f).read_text(encoding="utf8"); q = lire("chapitres/10-non-lineaires.qmd"); s = lire("exercices/10-enonces.qmd")
def tab(t_, tete):
    L = t_[t_.index("| " + tete):].split("\n\n")[0].split("\n")[2:]; return [[c.replace("**", "").strip() for c in x.strip().strip("|").split("|")] for x in L]
nbr = lambda v: float(re.sub(r"[\s\u00a0]", "", v).replace(",", ".")); cf = lambda x: f"{float(x):g}".replace(".", "{,}")
for t_ in (q, s): dit([[int(r[1]), r[2], int(r[3])] for r in tab(t_, "Centrale | Allumer")] == [[FIXE[i], f"${B[i]}p+{cf(Q[i])}p^2$", MAXI[i]] for i in range(3)], "données")
L = {r[0]: r for r in tab(q, "Centrales | Puissances")}; N = {S: " et ".join([", ".join("ABC"[i] for i in S[:-1])] + ["ABC"[S[-1]]]) if len(S) > 1 else "ABC"[S[0]] for S in CHOIX}
dit(all(plan(S) is None and L[N[S]][2] == "–" or plan(S) and nbr(L[N[S]][2]) == plan(S)[0] and list(map(int, re.findall(r"\d+", L[N[S]][1]))) == plan(S)[1] for S in CHOIX), "les sept choix"); dit(5 * 35 + F(1225, 10) == F(595, 2) and 7 * 25 + F(625, 10) == F(475, 2) and 5 + F(2, 10) * 35 == 7 + F(2, 10) * 25 == 12, "détail de 775")
def modele(b, f, qq, u, D, droites, entier, forte=0):
    """droites : (i, pente, constante) avec w_i >= pente p_i + constante (fois y_i si forte)."""
    n = len(b); A, lo, hi = [np.r_[np.ones(n), np.zeros(2 * n)]], [D], [D]
    for i in range(n): r = np.zeros(3 * n); r[i], r[n + i] = 1, -u[i]; A.append(r); lo.append(-np.inf); hi.append(0)
    for i, a, k in droites:
        r = np.zeros(3 * n); r[i], r[2 * n + i] = float(a), -1
        if forte: r[n + i] = float(k)
        A.append(r); lo.append(-np.inf); hi.append(0 if forte else -float(k))
    r = milp(np.r_[np.array(b, float), np.array(f, float), np.array([float(z) for z in qq])], constraints=LinearConstraint(np.array(A), lo, hi), bounds=Bounds(0, np.r_[np.array(u, float), np.ones(n), np.full(n, np.inf)]), integrality=entier * np.repeat([0, 1, 0], n)); return (r.fun, *np.split(r.x, 3))
def segments(k): return [(i, a + e, -a * e) for i in range(3) for j in range(k) for a, e in [(F(MAXI[i] * j, k), F(MAXI[i] * (j + 1), k))]]
r = tab(q[q.index("| Segments"):].split("\n\n")[0].replace("| Segments", "| Segments |x", 0), "Segments"); K = [int(v) for v in re.findall(r"\d+", q[q.index("| Segments"):].split("\n")[0])]; dit([nbr(v) for v in r[0][1:]] == [round(modele(B, FIXE, Q, MAXI, 60, segments(k), 1)[0], 2) for k in K] and K == [1, 2, 3, 6, 10], "segments")
dit((40 * 10 + 5 * 6, 45 * 6) == (430, 270), "remise"); J, _ = kelley(f_ac, lambda p: F(2, 5) * p - 14, 0, 40); dit([[int(v) for v in r[1:]] for r in tab(q, "Tour | Limite | Trouvée")] == [[a, b, c] for a, b, c in J] and all(f_ac(F(p)) == plan((0, 2))[0] + F(1, 5) * (p - 35) ** 2 == 240 + production(0, p) + production(2, 60 - p) for p in range(41)), "tangentes, une variable")
def tours(b, f, qq, u, D, forte=0):
    T, J, m = [], [], inf
    while 1:
        z, p, y, _ = modele(b, f, qq, u, D, [(i, 2 * t_, -t_ * t_) for i, t_ in T], 1, forte); S = tuple(i for i in range(len(b)) if y[i] > .5); k, r = repartir(S, D, b, qq, u); c = float(k + sum(f[i] for i in S)); m = min(m, c); J.append((round(z, 2), S, c, m))
        if m - z < 1e-5 * max(1, m): return J
        T += list(r.items())
J = tours(B, FIXE, Q, MAXI, 60); dit([[int(nbr(r[1])), r[2], int(nbr(r[3])), int(nbr(r[4]))] for r in tab(q, "Tour | Limite | Choix")] == [[a, ", ".join("ABC"[i] for i in S), c, m] for a, S, c, m in J], "tangentes et décisions")
def relax(b, f, qq, u, D, forte, k=240): return modele(b, f, qq, u, D, [(i, 2 * t_, -t_ * t_) for i in range(len(b)) for t_ in [F(u[i] * j, k) for j in range(k + 1)]], 0, forte)
z0, z1 = relax(B, FIXE, Q, MAXI, 60, 0), relax(B, FIXE, Q, MAXI, 60, 1); dit((round(z0[0], 2), round(z1[0], 2)) == (690.44, 770) and np.allclose(z1[2], [.75, 0, 1], atol=.02) and np.allclose(z1[1], [30, 0, 30], atol=.3) and 160 * F(3, 4) + 5 * 30 + F(1, 10) * 900 / F(3, 4) + 80 + production(2, 30) == 770 and round(z0[2][0], 2) == .63 and round(z0[1][0]) == 25, "deux écritures")
def gain(i, lam, b=B, qq=Q, f=FIXE, u=MAXI): p = max(F(0), min(F(u[i]), (lam - b[i]) / (2 * qq[i]))); return p, lam * p - f[i] - b[i] * p - qq[i] * p * p
def limite(lam, D=60, *a): return lam * D - sum(max(0, gain(i, F(lam), *a)[1]) for i in range(len(a[0]) if a else 3))
dit([gain(i, F(13)) for i in range(3)] == [(40, 0), (15, -235), (30, 10)] and [(int(r[1]), int(r[2].split("= ")[1].replace("−", "-"))) for r in tab(q, "Centrale | Puissance")] == [(40, 0), (15, -235), (30, 10)] and limite(13) == 770 == max(limite(F(k, 10)) for k in range(50, 200)), "prix 13"); dit((round(100 * (1 - 690.44 / 775)), round(100 * 5 / 775, 1)) == (11, .6), "écarts")
C, G = [4, 5, 6], [10, 12, 14]; M = lambda sup: max((sum(g * y for g, y in zip(G, Y)) + sup(Y), Y) for Y in product((0, 1), repeat=3) if sum(c * y for c, y in zip(C, Y)) <= 10); dit(M(lambda Y: 0) == (24, (1, 0, 1)) and M(lambda Y: 6 * Y[0] * Y[1]) == (28, (1, 1, 0)), "produit de décisions"); dit(all([w for w in np.linspace(0, 1, 11) if w <= a and w <= b and w >= a + b - 1] == [a * b] for a in (0, 1) for b in (0, 1)), "trois inégalités")
g = lambda x: (x - 1) ** 2 * (x - 5) ** 2 / 8 + x; x = np.linspace(0, 6, 600001); y = g(x); a, m = x[y.argmin()], x > 3.5; b = x[m][y[m].argmin()]; h = 1e-5; pente = (g(4 + h) - g(4 - h)) / 2 / h; dit((round(a, 2), round(g(a), 2), round(b, 2), round(g(b), 2), round(g(4) + pente * (a - 4), 2)) == (.79, .89, 4.68, 4.85, 6.73), "deux creux")
ob = list(map(float, re.search(r"12 centrales : limites ([\d.]+) et ([\d.]+)\n.*?minimum ([\d.]+)", q, re.S).groups())); dit(round(100 * (1 - ob[0] / ob[2])) == 12 and 1 - ob[1] / ob[2] < .001, "12 centrales")
ok = dict(partage=1, tours=1, prix=1, ordre=1, erreur=1); N_ = 40
for z_ in range(N_):
    r = random.Random(z_); n = r.randint(2, 4); b, f, qq, u = [r.randint(1, 9) for _ in range(n)], [r.randint(10, 300) for _ in range(n)], [F(r.randint(1, 30), 100) for _ in range(n)], [r.choice([20, 40, 60, 80]) for _ in range(n)]; D = r.randint(10, sum(u)); P = [(repartir(S, D, b, qq, u), S) for k in range(1, n + 1) for S in combinations(range(n), k)]; P = [(p[0] + sum(f[i] for i in S), S, p) for p, S in P if p]; m = float(min(p[0] for p in P))
    S, p = P[-1][1], P[-1][2]
    for _ in range(20):
        i, j = r.choice(S), r.choice(S); e = F(r.randint(1, 40), 4)
        if i != j and p[1][i] - e >= 0 and p[1][j] + e <= u[j]: k = dict(p[1]); k[i] -= e; k[j] += e; ok["partage"] &= sum(b[i] * v + qq[i] * v * v for i, v in k.items()) >= p[0]
    J = tours(b, f, qq, u, D, z_ % 2); ok["tours"] &= abs(J[-1][3] - m) < 1e-6 * m and len({x[1] for x in J[:-1]}) == len(J) - 1; lam = F(r.randint(0, 60), 2); ok["prix"] &= float(limite(lam, D, b, qq, f, u)) <= m + 1e-9; a0, a1 = relax(b, f, qq, u, D, 0, 40)[0], relax(b, f, qq, u, D, 1, 40)[0]; ok["ordre"] &= a0 <= a1 + 1e-6 <= m + 2e-6
    a, e = sorted(r.sample(range(60), 2)); c = [qq[0] * ((a + e) * p - a * e - p * p) for p in [a + F((e - a) * k, 20) for k in range(21)]]; ok["erreur"] &= min(c) >= 0 and max(c) == qq[0] * F((e - a) ** 2, 4)
for a, x in ok.items(): dit(bool(x), f"résultat « {a} » sur {N_} cas au hasard")
# exercices
dit(240 + production(0, 30) + production(2, 30) == 780, "ex 1"); dit(plan((0, 2), 80) == (1040, [40, 40]), "ex 2"); dit(all(p * p - 20 * p + 100 == (p - 10) ** 2 for p in range(30)), "ex 3"); dit(F(1, 10) * 900 / 4 == F(45, 2) and 60 / 40 ** .5 > 9 and F(1, 10) * 36 / 4 == F(9, 10), "ex 5"); f1 = lambda x: 10 * min(x, 40) + 6 * max(0, x - 40); dit((f1(60), 540, f1(30) + 270) == (520, 540, 570) and min(f1(x) + 9 * (60 - x) for x in range(61)) == 520 and 6 * 20 + 9 * 40 == 480, "ex 6")
dit([gain(i, F(12)) for i in range(3)] == [(35, F(-75, 2)), (F(25, 2), F(-995, 4)), (25, F(-35, 2))] and limite(12) == 720 and [gain(i, F(14))[1] for i in range(3)] == [40, F(-875, 4), F(85, 2)] and limite(14) == F(1515, 2), "ex 7"); J = tours(B, FIXE, Q, MAXI, 50); dit([(a, S, c) for a, S, c, _ in J] == [(430, (2,), 680), (510, (0, 2), 660), (630, (1,), 1130), (660, (0, 2), 660)], "ex 8")
dit(M(lambda Y: -5 * Y[0] * Y[2]) == (22, (1, 1, 0)), "ex 9"); dit(900 / .75 == 1200 == 2 * 40 * 30 - 1600 * .75, "ex 10"); v = [1, 2, 4]; W = lambda S: 1 / sum(F(1, v[i]) for i in S); dit(W((0, 1, 2)) == F(4, 7) and [round(float(W(S)), 3) for S in ((0, 1), (0, 2), (1, 2))] == [.667, .8, 1.333], "ex 11"); dit(all(x * y <= y / 2 and x * y >= x + y / 2 - .5 - 1e-12 for x in np.linspace(0, .5, 11) for y in np.linspace(0, 1, 11)), "ex 12")
js = (V.parents[1] / "commun/essai-centrales.js").read_text(encoding="utf8"); dit(all(str(w) in js for w in (FIXE, B, MAXI, [.1, .2, .1])), "données de l'essai interactif"); bilan()
