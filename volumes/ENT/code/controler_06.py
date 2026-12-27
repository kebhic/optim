"""Rejoue les codes du chapitre 6 et recalcule ses nombres.   python volumes/ENT/code/controler_06.py"""
import random, re, sys
from fractions import Fraction as F
from itertools import combinations, product
from math import floor
from pathlib import Path
from rejeu import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_06 import *
import numpy as np
from scipy.optimize import linprog
rejouer("06-sac-a-dos.qmd"); lire = lambda f: (V / f).read_text(encoding="utf8"); q = lire("chapitres/06-sac-a-dos.qmd"); s = lire("exercices/06-enonces.qmd"); x_ = lire("exercices/_06-enonces.qmd"); c_ = lire("exercices/06-corriges.qmd")
def tab(t_, tete):
    L = t_[t_.index("| " + tete):].split("\n\n")[0].split("\n")[2:]; return [[c.replace("**", "").replace("−", "-").strip() for c in x.strip("| ").split("|")] for x in L]
nom = lambda S: ", ".join(f"P{i + 1}" for i in S); som = lambda a, S: sum(a[i] for i in S); n = 5; R = range(n)
def tous(B=BUDGET, g=GAINS, p=COUT, ok=lambda S: True): return max((som(g, S), S) for k in range(len(g) + 1) for S in combinations(range(len(g)), k) if som(p, S) <= B and ok(S))
dit(tab(q, "Projet | Coût") == [[f"P{i + 1}", str(COUT[i]), str(GAINS[i]), fr(F(GAINS[i], COUT[i]))] for i in R] and tab(s, "Projet | P1") == [["Coût"] + list(map(str, COUT)), ["Gain"] + list(map(str, GAINS))], "données"); W = [regle(lambda i: -GAINS[i]), regle(lambda i: COUT[i]), regle(lambda i: -F(GAINS[i], COUT[i])), list(tous()[1])]
dit([r[1:] for r in tab(q, "Règle | Projets")] == [[nom(S), str(som(COUT, S)), str(som(GAINS, S))] for S in W] and tous()[0] == 47 and sum(som(GAINS, S) == 47 for k in range(6) for S in combinations(R, k) if som(COUT, S) <= 10) == 1, "trois règles et le meilleur choix")
z, x = relaxation(); lam = F(7, 2); net = [g - lam * p for g, p in zip(GAINS, COUT)]; dit(z == 50 == lam * 10 + sum(max(0, a) for a in net) and x == [1, 1, 1, F(1, 3), 0] and [r[1:] for r in tab(q, "Projet | Gain | Coût au")] == [[str(g), fr(lam * p), fr(a)] for g, p, a in zip(GAINS, COUT, net)], "relaxation, prix et gains nets")
dit([fr(50 - abs(a)) for a in net] == ["43", "45", "47", "50", "47,5"] and all(tous(ok=(lambda S, i=i: i not in S) if net[i] > 0 else (lambda S, i=i: i in S))[0] <= 50 - abs(net[i]) for i in R if net[i]), "garder ou refuser"); T = tableau(); dit([[int(v) for v in r] for r in tab(q, "Budget | P1")] == [[b] + [T[k][b] for k in range(1, 6)] for b in range(11)] and relire(T)[0] == [0, 1, 3], "le tableau, et la relecture")
J, U = recherche(); dit((len(J), len(recherche(0)[0]), U, recherche(0)[1]) == (5, 11, 47, 47) and recherche(0)[0][-1][2] == "plan", "cinq cas, ou onze"); C = [c for k in range(2, 6) for c in combinations(R, k) if som(COUT, c) > 10 and all(som(COUT, c) - COUT[i] <= 10 for i in c)]; lp = lambda *A: -linprog([-g for g in GAINS], [COUT] + [[int(i in c) for i in R] for c in A], [10] + [len(c) - 1 for c in A], bounds=(0, 1)).fun; dit((0, 2, 3) in C and fr(lp((0, 2, 3))) == "48,33", "coupe de couverture")
K5 = [g // 5 for g in GAINS]; dit(K5 == [2, 2, 3, 4, 1] and som(K5, (0, 1, 3)) == 8 and som(K5, (0, 1, 2)) == 7 and tous(g=K5) == (8, (0, 1, 3)), "gains arrondis"); Z = tableau(B=17)[-1]; dit([[int(v) if v != "–" else None for v in r] for r in tab(q, "Budget | Meilleur")] == [[b, Z[b], Z[b + 1] - Z[b] if b < 14 else None] for b in range(8, 15)] and [relaxation(B=b + 1)[0] - relaxation(B=b)[0] for b in range(8, 14)] == [lam] * 6 and tous(14) == (64, (0, 1, 2, 3)), "valeur d'un million de plus")
ob = q[q.rindex("40 projets, règle et"):].split("```")[0]; sp = lambda v: re.sub(r"\s", "", v); dit([[sp(v) for v in r[1:]] for r in tab(q, "Méthode | Gain")] == [[re.search(r"limite : (\d+)", ob)[1], "–"]] + [list(re.search(rf"arrondi à {k} : gain (\d+)  colonnes (\d+)", ob).groups()) for k in (30, 10, 1)], "essai sur 40 projets")
ok = dict(tableau=1, limite=1, prix=1, fixer=1, moitie=1, arrondi=1, arbre=1); N = 300
for z_ in range(N):
    r = random.Random(z_); m = r.randint(2, 7); B = r.randint(6, 15); p = [r.randint(1, B) for _ in range(m)]; g = [r.randint(1, 30) for _ in range(m)]; M = tous(B, g, p)[0]; L, y = relaxation(None, g, p, B); ok["tableau"] &= tableau(g, p, B)[-1][-1] == M and som(g, relire(tableau(g, p, B), p)[0]) == M; ok["limite"] &= L >= M; ok["arbre"] &= recherche(1, g, p, B)[1] == M == recherche(0, g, p, B)[1]
    l_ = F(r.randint(0, 40), r.randint(1, 8)); ok["prix"] &= l_ * B + sum(max(0, a - l_ * b) for a, b in zip(g, p)) >= L; f = [i for i in range(m) if 0 < y[i] < 1]; o = sorted(range(m), key=lambda i: -F(g[i], p[i])); G0, c = 0, 0
    for i in o:
        if c + p[i] > B: G0 = max(G0, max(g)); break
        c += p[i]; G0 += g[i]
    ok["moitie"] &= 2 * G0 >= M; k = r.randint(1, 9); S = tous(B, [a // k for a in g], p)[1]; ok["arrondi"] &= som(g, S) > M - m * k
    if f:
        l_ = F(g[f[0]], p[f[0]]); ok["prix"] &= l_ * B + sum(max(0, a - l_ * b) for a, b in zip(g, p)) == L
        for i in range(m):
            a = g[i] - l_ * p[i]
            if a: ok["fixer"] &= tous(B, g, p, (lambda S: i not in S) if a > 0 else (lambda S: i in S))[0] <= L - abs(a)
for a, x in ok.items(): dit(bool(x), f"résultat « {a} » sur {N} cas au hasard")
# exercices
g, p = [11, 8, 6], [5, 4, 3]; dit([regle(c, g, p, 7) for c in (lambda i: -g[i], lambda i: -F(g[i], p[i]), lambda i: p[i])] == [[0], [0], [2, 1]] and tous(7, g, p) == (14, (1, 2)), "ex 1"); dit(relaxation(B=12)[0] == 57 and tous(12) == (52, (0, 2, 3)), "ex 2")
t3 = tableau([5, 6, 8], [2, 3, 4], 5); dit([[int(v) for v in r] for r in tab(c_, "Budget | P1")] == [[b] + [t3[k][b] for k in (1, 2, 3)] for b in range(6)] and relire(t3, [2, 3, 4])[0] == [0, 1], "ex 3"); dit(T[5][7] == 34 and relire(T, b=7)[0] == [0, 1, 4], "ex 4")
g, p = [20, 8, 18, 10], [4, 2, 6, 5]; dit([a - 3 * b for a, b in zip(g, p)] == [8, 2, 0, -5] and relaxation(None, g, p, 8)[0] == 34 and tous(8, g, p) == (28, (0, 1)), "ex 5"); dit([[int(v) for v in r] for r in tab(c_, "Emprunt | Gain")] == [[e, Z[10 + e] - 47, 3 * e, Z[10 + e] - 47 - 3 * e] for e in range(1, 8)] and Z[10:18] == [47, 51, 52, 55, 64, 64, 64, 72], "ex 6")
dit(tous(ok=lambda S: not {0, 3} <= set(S)) == (43, (0, 1, 2)) and tous(ok=lambda S: 0 not in S) == (38, (2, 3)) and tous(ok=lambda S: 1 not in S or 2 in S) == (43, (0, 1, 2)) and tous(ok=lambda S: not {1, 2} & set(S)) == (35, (0, 3)), "ex 7"); dit((1, 2, 3) in C and (0, 1, 2, 4) in C and (0, 1, 2, 3) not in C and som(COUT, (0, 1, 2, 3)) == 14, "ex 8"); dit(tous(200, [2, 100, 100], [1, 100, 100])[0] == 200 and tous(100, [2, 100], [1, 100])[0] == 100 and round(.1 * 100000 / 40) == 250 and round(40 ** 2 / .1) + 1 == 16001, "ex 10 et 11")
def une(ordre):
    v = [0] * 5
    for b in ordre: v[b] = max(v[b], v[b - 2] + 14)
    return v[4]
dit((une([4, 3, 2]), une([2, 3, 4])) == (14, 28), "ex 12"); js = (V.parents[1] / "commun/essai-sac.js").read_text(encoding="utf8"); dit(str(COUT) in js and str(GAINS) in js, "données de l'essai interactif"); bilan()
