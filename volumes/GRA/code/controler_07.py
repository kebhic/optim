"""Rejoue les codes du chapitre 7 et recalcule ses nombres.   python volumes/GRA/code/controler_07.py"""
import random, re, sys
from math import factorial
from pathlib import Path
from rejeu import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_07 import *
rejouer("07-affectation.qmd"); lire = lambda f: (V / f).read_text(encoding="utf8"); q = lire("chapitres/07-affectation.qmd"); en = lire("exercices/_07-enonces.qmd"); s = lire("exercices/07-enonces.qmd"); co = lire("exercices/07-corriges.qmd")
def tableaux(t, noms):
    """Tous les tableaux du texte dont les lignes portent ces noms."""
    return [[[int(x) for x in l_.split("|")[2:-1]] for l_ in b.strip().split("\n")] for b in re.findall("".join(rf"\| {n} \|[-\d |]*\|\n" for n in noms), t)]
T = tous(HEURES); m = T[0][0]; mod = lambda i, j, v: [[v if (r, k) == (i, j) else x for k, x in enumerate(l_)] for r, l_ in enumerate(HEURES)]
def force(i, j, c=HEURES): return min(t_ for t_, p in tous(c) if p[i] == j)
dit(tableaux(q, "ABCD") == [HEURES] and tableaux(s, "ABCD") == [HEURES, FIN], "tableaux des heures et des écarts"); dit((len(T), T[0], T[1][0], T[-1][0], round(factorial(20) / 1e18, 1)) == (24, (12, (3, 0, 1, 2)), 13, 29, 2.4), "24 choix, 12 unique, 20!")
dit(tour(HEURES) == (1, 0, 2, 3) and total(HEURES, tour(HEURES)) == 16, "chacun son tour"); a, z, M, K, d = ETAPES[0]; u, v, _, b = retirer(HEURES); dit((u, v, a) == ([3, 2, 2, 3], [0, 0, 0, 1], b) and (M, K, d, z) == ({1, 2}, {0}, 1, {1: 0, 0: 1, 2: 3}), "première limite 11, traits, correction"); dit((U, W) == ([3] * 4, [-1, 0, 0, 1]) and sum(U) + sum(W) == 12, "prix")
dit(all(FIN[i][j] == a[i][j] + (d if i not in M and j in K else -d if i in M and j not in K else 0) for i in range(4) for j in range(4)), "règle de la correction"); dit(force(1, 2) == 14 and total(HEURES, (1, 2, 0, 3)) == 14 and [tous(mod(1, 2, x))[0][0] for x in (2, 1, .5)] == [12, 12, 11.5], "former B")
E = [4, 2, 5, 3]; D = [l_ + [0] for l_ in HEURES + [E]]; TD = tous(D); dit(TD[0][0] == 11 and (11, (1, 0, 4, 2, 3)) in TD and [x < y for x, y in zip(E, HEURES[0])] == [True, True, False, True] and E[2] == HEURES[0][2], "cinquième personne")
ok = dict(methode=1, prix=1, limite=1, traits=1, seuil=1, garantie=1); N = 300
for k in range(N):
    r = random.Random(k); n = r.choice([2, 3, 4, 5]); c = [[r.randint(0, 9) for _ in range(n)] for _ in range(n)]; t_ = tous(c); p, x, y, f, e = hongroise(c); g = t_[0][0]; ok["methode"] &= total(c, p) == g; ok["prix"] &= sum(x) + sum(y) == g and min(map(min, f)) >= 0
    for a_, z_, M_, K_, d_ in e: L_ = set(range(n)) - M_; ok["traits"] &= len(L_) + len(K_) == len(z_) == max(sum(a_[i][w[i]] == 0 for i in range(n)) for _, w in t_) and all(i in L_ or j in K_ for i in range(n) for j in range(n) if a_[i][j] == 0); ok["limite"] &= d_ > 0
    i, j = r.randrange(n), r.randrange(n)
    if p[i] != j: F = force(i, j, c); ok["garantie"] &= F - g >= f[i][j]; ok["seuil"] &= all((tous([[h - bb if (o, w) == (i, j) else h for w, h in enumerate(l_)] for o, l_ in enumerate(c)])[0][0] < g) == (bb > F - g) for bb in range(8))
for n, x in ok.items(): dit(bool(x), f"résultat « {n} » sur {N} tableaux au hasard")
# exercices
P3 = tableaux(en, "PQR"); c = P3[0]; dit(sorted(t_ for t_, _ in tous(c)) == [16, 18, 21, 23, 23, 23] and tour(c) == tous(c)[0][1] == (0, 2, 1) and retirer(c)[3] == [[0, 3, 1], [1, 4, 0], [2, 0, 3]], "ex 1 et 2")
dit(FIN[3][1] == 4 and force(3, 1) == 16 and tous(mod(3, 1, 4))[0] == T[0] and total(HEURES, (3, 2, 0, 1)) == 16 and tous(mod(3, 1, 3))[0][0] == 12 and tous(mod(3, 1, 2))[0][0] == 11, "ex 3"); dit(tous(mod(0, 3, 100))[0] == (13, (1, 3, 0, 2)) and tous(mod(0, 3, 100))[1][0] > 13 and [100 - 4] + [FIN[i][3] for i in (1, 2, 3)] == [96, 1, 4, 2], "ex 4")
c = P3[1]; p, x, y, f, e = hongroise(c); dit(retirer(c)[:2] == ([4, 2, 3], [0, 0, 1]) and retirer(c)[3] == [[2, 0, 4], [0, 3, 0], [5, 0, 5]] and len(e) == 1 and e[0][2:] == ({0, 2}, {1}, 2) and f == [[0, 0, 2], [0, 5, 0], [3, 0, 3]] and (total(c, p), p) == (12, (0, 2, 1)), "ex 5")
u5, v5 = [1, 1, 1, 1, 0], [1, 2, 2, 3, -1]; G = [[D[i][j] - u5[i] - v5[j] for j in range(5)] for i in range(5)]; dit(tableaux(co, "ABCDE") == [G] and min(map(min, G)) == 0 and sum(u5) + sum(v5) == 11 and {p.index(4) for t_, p in TD if t_ == 11} == {0, 1, 2, 3} and all((11, p) in TD for p in ((4, 0, 1, 2, 3), (3, 4, 0, 2, 1), (3, 2, 0, 4, 1))), "ex 6")
g = P3[2]; c = [[9 - x for x in l_] for l_ in g]; p, x, y, f, e = hongroise(c); dit(c == [[6, 1, 5], [5, 0, 3], [0, 6, 1]] and retirer(c)[:2] == ([1, 0, 0], [0, 0, 1]) and retirer(c)[3] == [[5, 0, 3], [5, 0, 2], [0, 6, 0]] and e[0][2:] == ({0, 1}, {1}, 2) and f == [[3, 0, 1], [3, 0, 0], [0, 8, 0]] and (total(g, p), p) == (23, (1, 2, 0)) and total(g, (2, 1, 0)) == 22, "ex 7")
c = [[4, 6, 3, 5]] * 2 + [[6, 7, 6, 9]] * 2; t_ = tous(c); dit(t_[0][0] == 21 and {frozenset(p[:2]) for x, p in t_ if x == 21} == {frozenset({2, 3})}, "ex 8"); c = [[1, 4], [4, 6]]; dit(min(max(HEURES[i][p[i]] for i in range(4)) for _, p in T) == 4 == min(l_[3] for l_ in HEURES) and tous(c) == [(7, (0, 1)), (8, (1, 0))] and tous([[x * x for x in l_] for l_ in c]) == [(32, (1, 0)), (37, (0, 1))], "ex 9 et 11"); c = [[3, 5, 5], [3, 5, 5], [4, 2, 2]]; dit({x for x, _ in tous(c)} == {10, 14}, "ex 12")
js = (V.parents[1] / "commun/essai-affectation.js").read_text(encoding="utf8"); dit(str(HEURES) in js and str(list(tour(HEURES))) in js, "données de l'essai interactif"); bilan()
