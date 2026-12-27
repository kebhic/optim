"""Figures du chapitre 10 : les coûts, les segments, les tangentes, les tours, les deux creux.   python volumes/ENT/figures/figures_10.py"""
from fractions import Fraction as F
from itertools import combinations, product
from math import inf
from traits import *
from figures_03 import fr
FIXE, B, Q, MAXI, BESOIN = [160, 280, 80], [5, 7, 7], [F(1, 10), F(1, 5), F(1, 10)], [40, 60, 60], 60
def production(i, p): return B[i] * p + Q[i] * p * p
def repartir(S, D=BESOIN, b=B, q=Q, u=MAXI):
    """Meilleur partage exact entre les centrales S : (coût de production, puissances), ou None."""
    M = None
    for e in product("0lm", repeat=len(S)):
        p = {i: F(u[i] if k == "m" else 0) for i, k in zip(S, e)}; L = [i for i, k in zip(S, e) if k == "l"]; r = D - sum(p.values())
        if L:
            lam = (r + sum(F(b[i]) / (2 * q[i]) for i in L)) / sum(1 / (2 * q[i]) for i in L)
            for i in L: p[i] = (lam - b[i]) / (2 * q[i])
        if sum(p.values()) != D or any(v < 0 or v > u[i] for i, v in p.items()): continue
        z = sum(b[i] * v + q[i] * v * v for i, v in p.items())
        if M is None or z < M[0]: M = (z, p)
    return M
def plan(S, D=BESOIN): r = repartir(S, D); return r and (r[0] + sum(FIXE[i] for i in S), [r[1][i] for i in S])
CHOIX = [S for k in (1, 2, 3) for S in combinations(range(3), k)]
f_ac = lambda p: 1020 - 14 * p + F(1, 5) * p * p
def kelley(f, df, a, e, t_=0, tours=5):
    """Tangentes successives d'une courbe convexe sur [a, e] : (limite, point, vrai coût)."""
    T, J = [t_], []
    for _ in range(tours):
        L = lambda x: max(f(t) + df(t) * (x - t) for t in T); C = {F(a), F(e)} | {x for s in T for r in T if df(s) != df(r) for x in [(f(r) - df(r) * r - f(s) + df(s) * s) / (df(s) - df(r))] if a <= x <= e} | {F(t) for t in T if df(t) == 0}
        x = min(C, key=lambda x: (L(x), abs(df(x)))); J.append((L(x), x, f(x))); T.append(x)
    return J, T
if __name__ == "__main__":
    assert plan((0, 2)) == (775, [35, 25]) and min(plan(S)[0] for S in CHOIX if plan(S)) == 775
    X = lambda p: 80 + 10.4 * p; Y = lambda v: 306 - .2 * float(v); e = [l([(80, 306), (725, 306)], "texte", 2), l([(80, 306), (80, 12)], "texte", 2)] + [t(X(p), 328, str(p), "middle", k=16) for p in range(0, 61, 10)] + [z for v in (400, 800, 1200) for z in (l([(74, Y(v)), (80, Y(v))], "texte", 1.5), t(68, Y(v) + 6, nb(v), "end", k=16))]
    for i, (n, c, d) in enumerate((("A", "domaine", ""), ("B", "texte2", "8 5"), ("C", "texte", ""))): e += [l([(X(p), Y(FIXE[i] + production(i, p))) for p in range(MAXI[i] + 1)], c, 3.5, d), f'<circle cx="{X(0)}" cy="{Y(FIXE[i])}" r="6" fill="var(--{c})"/>', t(X(MAXI[i]) + 10 if i else X(36), Y(FIXE[i] + production(i, MAXI[i] if i else 36)) + (6 if i else -14), n, "start" if i else "middle", c, 1, 20)]
    ecrire("couts-centrales", 372, "Coût total des centrales A, B et C selon la puissance ; chaque courbe commence au coût d'allumage", *e, t(400, 350, "puissance (mégawatts)", "middle", "texte2", k=16))
    X = lambda p: 80 + 10.4 * p; Y = lambda v: 246 - .62 * float(v); c = lambda p: F(1, 10) * p * p; e = [l([(80, 246), (735, 246)], "texte", 2)] + [t(X(p), 268, str(p), "middle", k=16) for p in range(0, 61, 10)]
    e += [l([(X(p), Y(c(p))) for p in (0, 30, 60)], "texte2", 3, "8 5"), l([(X(p), Y(c(p))) for p in range(61)], "domaine", 3.5)] + [f'<circle cx="{X(p)}" cy="{Y(c(p))}" r="6" fill="var(--texte2)"/>' for p in (0, 30, 60)] + [l([(X(45), Y(c(45))), (X(45), Y(c(45) + F(45, 2)))], "erreur", 3), t(X(45) - 10, Y(c(45) + 14) - 12, "erreur 22,5", "end", "erreur", 1, 17), t(X(36), Y(c(36)) + 34, "la courbe", "start", "domaine", 1, 18), t(X(20), Y(c(30)) + 10, "deux segments", "end", "texte2", 1, 18)]
    ecrire("segments-courbe", 276, "La courbe de 0,1 p² et deux segments au-dessus ; l'erreur est la plus grande au milieu", *e)
    J, T = kelley(f_ac, lambda p: F(2, 5) * p - 14, 0, 40); assert [(a, b, c) for a, b, c in J] == [(460, 40, 780), (740, 20, 820), (760, 30, 780), (770, 35, 775), (775, 35, 775)]
    X = lambda p: 90 + 16 * float(p); Y = lambda v: 262 - .62 * (float(v) - 660); e = [l([(90, 262), (735, 262)], "texte", 2), l([(90, 262), (90, 12)], "texte", 2)] + [t(X(p), 284, str(p), "middle", k=16) for p in (0, 10, 20, 30, 40)] + [z for v in (700, 800, 900, 1000) for z in (l([(84, Y(v)), (90, Y(v))], "texte", 1.5), t(78, Y(v) + 6, nb(v), "end", k=16))]
    for k, t0 in enumerate(T[:4]):
        g = lambda p: f_ac(t0) + (F(2, 5) * t0 - 14) * (p - t0); P = [F(k_, 2) for k_ in range(81)]; P = [p for p in P if 665 <= g(p) <= 1040]; e.append(l([(X(P[0]), Y(g(P[0]))), (X(P[-1]), Y(g(P[-1])))], "texte2", 2, "7 5"))
    ecrire("tangentes-courbe", 328, "La courbe du coût de A et C, et quatre tangentes en 0, 40, 20 et 30", *e, l([(X(p), Y(f_ac(p))) for p in range(41)], "domaine", 3.5), f'<circle cx="{X(35)}" cy="{Y(775)}" r="8" fill="var(--optimum)" stroke="var(--suropt)" stroke-width="2"/>', t(X(35), Y(775) - 18, "775", "middle", b=1, k=18), t(X(14), Y(f_ac(9)), "coût avec A et C", "start", "domaine", 1, 18), t(415, 308, "puissance de A", "middle", "texte2", k=16))
    L, H = [500, 580, 700, 775], [860, 775, 775, 775]; X = lambda k: 150 + 160 * (k - 1); Y = lambda v: 236 - .55 * (v - 480); e = [l([(90, 246), (690, 246)], "texte", 2)] + [t(X(k), 268, f"tour {k}", "middle", k=17) for k in (1, 2, 3, 4)] + [l([(X(k), Y(v)) for k, v in zip((1, 2, 3, 4), H)], "texte2", 3, "8 5"), l([(X(k), Y(v)) for k, v in zip((1, 2, 3, 4), L)], "domaine", 3.5)]
    e += [z for k, a, b in zip((1, 2, 3), L, H) for z in (f'<circle cx="{X(k)}" cy="{Y(a)}" r="6" fill="var(--domaine)"/>', f'<circle cx="{X(k)}" cy="{Y(b)}" r="6" fill="var(--texte2)"/>', t(X(k) + (12 if k < 4 else 0), Y(a) + 24 if k > 1 else Y(a) - 14, str(a), "start" if k > 1 else "middle", "domaine", 1, 18), t(X(k), Y(b) - 14, str(b), "middle", "texte2", 1, 18))]
    ecrire("tours-limite", 278, "La limite monte de 500 à 775, le meilleur plan descend de 860 à 775", *e, f'<circle cx="{X(4)}" cy="{Y(775)}" r="9" fill="var(--optimum)" stroke="var(--suropt)" stroke-width="2"/>', t(X(4) + 16, Y(775) + 7, "775", "start", b=1, k=19), t(X(2) + 62, Y(640) + 34, "limite", "start", "domaine", 1, 18), t(X(1) + 40, Y(860) + 2, "meilleur plan", "start", "texte2", 1, 18))
    g = lambda x: (x - 1) ** 2 * (x - 5) ** 2 / 8 + x; X = lambda x: 80 + 104 * x; Y = lambda v: 246 - 25 * v; P = [k / 50 for k in range(301)]; ta = lambda x: 5.125 - .5 * (x - 4)
    ecrire("deux-creux", 278, "La courbe g a deux creux ; la tangente en 4 passe au-dessus du creux le plus bas", l([(80, 246), (730, 246)], "texte", 2), *[t(X(k), 268, str(k), "middle", k=16) for k in range(7)], l([(X(x), Y(ta(x))) for x in (0, 6)], "erreur", 2.5, "8 5"), l([(X(x), Y(g(x))) for x in P if g(x) < 9.3], "domaine", 3.5), f'<circle cx="{X(4)}" cy="{Y(5.125)}" r="7" fill="var(--erreur)"/>', f'<circle cx="{X(.786)}" cy="{Y(.888)}" r="8" fill="var(--optimum)" stroke="var(--suropt)" stroke-width="2"/>', t(X(1.4), Y(.45), "le vrai minimum", "start", b=1, k=17), t(X(5.95), Y(ta(6)) + 26, "tangente en 4", "end", "erreur", 1, 17), t(X(1.95), Y(3.9), "g(x)", "end", "domaine", 1, 18))
