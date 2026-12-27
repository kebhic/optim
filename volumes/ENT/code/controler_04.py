"""Rejoue les codes du chapitre 4 et recalcule ses nombres.   python volumes/ENT/code/controler_04.py"""
import random, re, sys
from fractions import Fraction as F
from itertools import product
from math import floor
from pathlib import Path
from rejeu import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_04 import *
import numpy as np
from scipy.optimize import linprog
rejouer("04-coupes.qmd"); lire = lambda f: (V / f).read_text(encoding="utf8"); q = lire("chapitres/04-coupes.qmd"); s = lire("exercices/04-enonces.qmd"); x_ = lire("exercices/_04-enonces.qmd")
def tab(t_, tete):
    L = t_[t_.index("| " + tete):].split("\n\n")[0].split("\n")[2:]; return [[c.replace("**", "").strip() for c in x.strip("| ").split("|")] for x in L]
C0 = [["D%d" % (i + 1)] + [str(x) for x in [f] + c] for i, (f, c) in enumerate(zip(OUVRIR, LIVRER))]; dit(tab(q, "Dépôt | Ouvrir") == C0 == tab(s, "Dépôt | Ouvrir"), "tableau des coûts")
fr = lambda v: (f"{float(v):.2f}".rstrip("0").rstrip(".")).replace(".", ","); K = [BOIS, HEURES]; R = [meilleur(K + COUPES[:k]) for k in range(3)]; dit([r[2:] for r in tab(q, "Étape | Coupe")] == [[fr(p[0]), fr(p[1]), fr(g)] for g, p in R] and len(entiers(K)) == 12 and max(2 * x + 5 * y for x, y in entiers(K)) == 12 and all(x + 2 * y <= 5 and y <= 2 for x, y in entiers(K)), "atelier : deux coupes")
def gomory(c, A, b, cap=400):
    """Coupes de Gomory exactes (deux variables, maximum). Ligne choisie : la plus grande partie fractionnaire. Rend les solutions et les coupes g x <= h."""
    m = len(b); T = [[F(v) for v in A[i]] + [F(i == k) for k in range(m)] + [F(b[i])] for i in range(m)] + [[F(-v) for v in c] + [F(0)] * (m + 1)]; B = [2 + i for i in range(m)]; ex = [((1, 0), 0), ((0, 1), 0)] + [((-A[i][0], -A[i][1]), b[i]) for i in range(m)]; S, G = [], []
    while 1:
        while 1:
            N = [i for i in range(len(B)) if T[i][-1] < 0]
            if N: r = min(N, key=lambda i: T[i][-1]); e = min((T[-1][j] / -T[r][j], j) for j in range(len(T[0]) - 1) if T[r][j] < 0)[1]
            else:
                J = [j for j in range(len(T[0]) - 1) if T[-1][j] < 0]
                if not J: break
                e = min(J, key=lambda j: T[-1][j]); r = min((i for i in range(len(B)) if T[i][e] > 0), key=lambda i: T[i][-1] / T[i][e])
            p = T[r][e]; T[r] = [a / p for a in T[r]]
            for i in range(len(T)):
                if i != r and T[i][e]: k = T[i][e]; T[i] = [a - k * z for a, z in zip(T[i], T[r])]
            B[r] = e
        S.append((T[-1][-1], tuple(next((T[i][-1] for i in range(len(B)) if B[i] == v), F(0)) for v in (0, 1)))); L = [i for i in range(len(B)) if T[i][-1].denominator > 1]
        if not L or len(G) >= cap: return S, G
        i = max(L, key=lambda i: T[i][-1] % 1); f = [a % 1 for a in T[i][:-1]]; d = T[i][-1] % 1; g = [sum(f[j] * ex[j][0][k] for j in range(len(f))) for k in (0, 1)]; h = d - sum(f[j] * ex[j][1] for j in range(len(f))); G.append((-g[0], -g[1], -h))
        for l_ in T: l_.insert(-1, F(0))
        T.insert(-1, [-a for a in f] + [F(1), -d]); B.append(len(f)); ex.append(((g[0], g[1]), -h))
S, G = gomory((2, 5), [(1, 3), (2, 4)], [8, 11]); dit([(g, p) for g, p in S] == R and G == COUPES, "coupes de Gomory de l'atelier")
P = [[int(z) for z in r] for r in tab(q, "$k$")]; dit(P == [[k, len(gomory((0, 1), [(-2 * k, 1), (2 * k, 1)], [0, 2 * k])[1]), 3] for k in (1, 2, 4, 8)], f"triangle pointu : {P}")
ok = dict(valable=1, fraction=1, arrondi=1, entier=1); N = 200
for z in range(N):
    r = random.Random(z); A = [(r.randint(1, 5), r.randint(1, 5)) for _ in range(2)]; b = [r.randint(5, 14) for _ in A]; c = (r.randint(1, 5), r.randint(1, 5)); E_ = [(x, y) for x in range(16) for y in range(16) if all(a[0] * x + a[1] * y <= d for a, d in zip(A, b))]; S, G = gomory(c, A, b, 12)
    ok["valable"] &= all(g[0] * x + g[1] * y <= g[2] for g in G for x, y in E_); ok["fraction"] &= all(g[0] * p[0] + g[1] * p[1] > g[2] for g, (_, p) in zip(G, S)); u = [F(r.randint(0, 6), r.randint(1, 6)) for _ in A]; w = [floor(sum(k * a[j] for k, a in zip(u, A))) for j in (0, 1)]; ok["arrondi"] &= all(w[0] * x + w[1] * y <= floor(sum(k * d for k, d in zip(u, b))) for x, y in E_)
    if len(G) < 12: ok["entier"] &= S[-1][0] == max(c[0] * x + c[1] * y for x, y in E_)
for a, x in ok.items(): dit(bool(x), f"résultat « {a} » sur {N} cas au hasard")
def tours(f, C, plus=()):
    """Liens violés, tour par tour : liste (liens violés, total, limite, y, x)."""
    f = np.array(f); C = np.array(C); m, n = C.shape; X = lambda i, j: m + i * n + j; E = np.hstack([np.zeros((n, m)), np.tile(np.eye(n), m)]); A = [np.r_[-n * (np.arange(m) == i), np.kron(np.arange(m) == i, np.ones(n))] for i in range(m)]; b = [0] * m; R = []; k = 0
    for a in plus: A.append(a); b.append(1)
    while 1:
        z = linprog(np.r_[f, C.ravel()], np.array(A), b, E, np.ones(n), bounds=(0, 1)); L = [(i, j) for i in range(m) for j in range(n) if z.x[X(i, j)] > z.x[i] + 1e-7]; R.append((L, k, z.fun, z.x[:m], z.x[m:].reshape(m, n)))
        if not L: return R
        for i, j in L: a = np.zeros(m + m * n); a[i] = -1; a[X(i, j)] = 1; A.append(a); b.append(0); k += 1
def tri(js):
    a = np.zeros(28); a[[0, 2, 3]] = -1
    for (p, r), j in zip(((0, 2), (0, 3), (2, 3)), js): a[4 + 6 * p + j] = a[4 + 6 * r + j] = 1
    return a
W = tours(OUVRIR, LIVRER); dit(tab(q, "Tour | Liens")[:3] == [[str(k), ", ".join(f"D{i + 1}C{j + 1}" for i, j in w[0]), str(w[1]), fr(w[2])] for k, w in enumerate(W[:3])] and tab(q, "Tour | Liens")[3] == ["3", "aucun", "12", "36"] and len(W) == 4 and abs(W[3][2] - 36) < 1e-7 and np.allclose(W[3][3], [.5, 0, .5, .5]), "liens violés, tour par tour")
x = np.r_[W[3][3], W[3][4].ravel()]; T_ = [tours(OUVRIR, LIVRER, [tri(j)])[-1] for j in ((0, 3, 5), (0, 1, 5))]; dit(abs(tri((0, 3, 5)) @ x - 1.5) < 1e-7 and abs(T_[0][2] - 37) < 1e-7 and np.allclose(T_[0][3], [0, 0, 1, 1]) and abs(T_[1][2] - 36.5) < 1e-7, "coupe du triangle : 37, et 36,5 avec C2")
def hasard(m, n, g): r = np.random.default_rng(g); f = r.integers(20, 41, m); w = tours(f, r.integers(1, 31, (m, n))); return w[-1][1], len(w) - 1
for r in tab(q, "Dépôts | Liens"):
    m = int(r[0]); H = [hasard(m, 2 * m, g) for g in range(3)]; z = lambda k: f"{min(h[k] for h in H)} à {max(h[k] for h in H)}"; dit(r[1:] == [str(2 * m * m), z(0), z(1)] and max(h[0] for h in H) * 3 < 2 * m * m, f"{m} dépôts au hasard : {H}")
# exercices
Z = entiers(K); v = lambda a, b, c: all(a * x + b * y <= c for x, y in Z); dit([v(0, 1, 2), v(1, 0, 5), v(1, 2, 4), v(1, 1, 4)] == [True, True, False, False], "ex 1"); dit([[floor(F(k) * u) for k in l_] for l_, u in (((3, 6, 14), F(1, 3)), ((4, 2, 9), F(1, 2)), ((2, 3, 7), F(1, 2)))] == [[1, 2, 4], [2, 1, 4], [1, 1, 3]], "ex 2"); dit([F(5, 3) % 1, F(-1, 4) % 1, F(7, 2) % 1] == [F(2, 3), F(3, 4), F(1, 2)], "ex 3")
L4 = [[float(z.replace(",", ".")) for z in r[1:]] for r in tab(x_, "Dépôt | C1")]; dit([sum(r[j] for r in L4) for j in range(6)] == [1] * 6 and [(d, j + 1) for d, y, r in zip((1, 3, 4), (.5, .25, 1), L4) for j in range(6) if r[j] > y] == [(1, 5), (3, 1)] and all(sum(r) <= 6 * y for y, r in zip((.5, .25, 1), L4)), "ex 4")
S, G = gomory((2, 5), [(1, 3), (2, 4)], [11, 15]); dit([(float(g), tuple(map(float, p))) for g, p in S] == [(18.5, (.5, 3.5)), (17.5, (0, 3.5)), (17, (1, 3))] and G == [(1, 2, 7), (0, 1, 3)], "ex 5")
p, g = [4, 2, 6, 5], [20, 8, 18, 10]; lp = lambda A, b: -linprog([-a for a in g], A, b, bounds=(0, 1)).fun; dit(abs(lp([p], [8]) - 34) < 1e-7 and abs(lp([p, [1, 0, 1, 1]], [8, 1]) - 28) < 1e-7 and lp([p, [1, 0, 1, 0]], [8, 1]) > 28.1, "ex 8")
best = lambda h: max((2 * x + 5 * y, x, y) for x, y in entiers([BOIS, (2, 4, h)])); dit([best(h) for h in (10, 11, 12)] == [(12, 1, 2), (12, 1, 2), (14, 2, 2)] and meilleur([BOIS, (2, 4, 12)])[0] == 14, "ex 9")
ce = lambda n: (linprog([1] * n, [[-(k in (i, (i + 1) % n)) for k in range(n)] for i in range(n)], [-1] * n, bounds=(0, 1)).fun, min(sum(z) for z in product((0, 1), repeat=n) if all(z[i] or z[(i + 1) % n] for i in range(n)))); dit(all(abs(ce(n)[0] - n / 2) < 1e-9 and ce(n)[1] == (n + 1) // 2 for n in range(3, 10)), "ex 6 et 10")
w, u = 4, (7, 9, 4, 6, 7, 8); cp = {(i, j) for j, d in ((0, (0, 2)), (3, (0, 3)), (5, (2, 3))) for i in d}; gn = [sum(max(0, u[j] - LIVRER[i][j] - w * ((i, j) in cp)) for j in range(6)) for i in range(4)]; dit(gn == [5, 3, 5, 8] and all(a <= f - w * (i != 1) for i, (a, f) in enumerate(zip(gn, OUVRIR))) and sum(u) - w == 37, "ex 11")
S, G = gomory((0, 1), [(-2, 1), (2, 1)], [0, 2]); dit(S[0][1] == (F(1, 2), 1) and G[0][0] == -G[0][1] and G[0][2] == 0 and S[1][1] == (F(2, 3), F(2, 3)) and S[-1][0] == 0 and len(G) == 2, "ex 12")
js = (V.parents[1] / "commun/essai-coupe.js").read_text(encoding="utf8"); dit("[[1, 3, 8], [2, 4, 11]]" in js, "données de l'essai interactif"); bilan()
