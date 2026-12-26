"""Rejoue les codes du chapitre 1 et recalcule ses nombres.   python volumes/ENT/code/controler_01.py"""
import random, re, sys
from itertools import product
from pathlib import Path
from rejeu import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_01 import *
rejouer("01-binaires.qmd"); lire = lambda f: (V / f).read_text(encoding="utf8"); q = lire("chapitres/01-binaires.qmd"); s = lire("exercices/01-enonces.qmd"); en = lire("exercices/_01-enonces.qmd"); co = lire("exercices/01-corriges.qmd")
for t_ in (q, s): dit([[int(x) for x in l_.split("|")] for l_ in re.findall(r"^\| D[1-4] \| ([\d |]+) \|$", t_, re.M)] == [[f] + c for f, c in zip(OUVRIR, LIVRER)], "tableau des coûts")
Y4 = [y for y in product((0, 1), repeat=4)]; O = lambda y: sum(a * b for a, b in zip(y, OUVRIR)); C = {S: cout(S)[0] for S in CHOIX}
dit(len(CHOIX) == 15 and cout((0,)) == (39, 10, 29) and cout((2, 3)) == (37, 21, 16) and list(C.values()).count(37) == 1 and max(C, key=C.get) == (1,) and max(C.values()) == 56 and 2 ** 50 > 1e15 and min(C[i,] for i in range(4)) == 39, "les quinze choix")
R = {"pas D3 et D4": lambda y: y[2] + y[3] <= 1, "si D4, alors D1": lambda y: y[3] <= y[0], "D1 ou D2": lambda y: y[0] + y[1] >= 1, "un seul dépôt": lambda y: sum(y) <= 1, "budget de 20": lambda y: O(y) <= 20}
for n, r in R.items(): c, S, k = meilleur(r); dit(f"| {n} | {k} | {nom(S)} | {c} | {c - 37} |" in q, f"prix de la règle : {n}")
dit(meilleur(lambda y: O(y) <= 20 + 19 * y[0])[:2] == (38, (0, 3)) and all((O(y) <= 20 + 19 * y[0]) == (y[0] == 1 or O(y) <= 20) for y in Y4) and not all((O(y) <= 20 + 18 * y[0]) == (y[0] == 1 or O(y) <= 20) for y in Y4) and OUVRIR[0] + OUVRIR[3] == 22, "grand M : 19 est le plus petit"); dit(meilleur(plus=lambda y: -2 * y[0] * y[3])[:2] == (36, (0, 3)), "aide de 2")
dit([y for y in Y4 if y[0] + y[1] + y[2] - y[3] > 2] == [(1, 1, 1, 0)] == [y for y in Y4 if y[0] and y[2] and not (not y[1] or y[3])], "règle compliquée"); dit(all(((y[0] + y[3] <= 1) == (not (y[0] and y[3]))) and ((y[3] <= y[0]) == (not y[3] or y[0] == 1)) for y in Y4) and sum(y[3] > y[0] for y in Y4) == 4, "phrases et inégalités")
ok = dict(liens=1, regles=1, produit=1, entier=1, regle_prix=1); N = 200
for y in (0, 1):
    for x in product((0, 1), repeat=6): ok["liens"] &= all(v <= y for v in x) == (sum(x) <= 6 * y)
for z in range(N):
    r = random.Random(z); n = r.randint(2, 5); P = list(product((0, 1), repeat=n)); I = {a for a in P if r.random() < .3}; ok["regles"] &= {y for y in P if all(sum(1 - y[i] if a[i] else y[i] for i in range(n)) >= 1 for a in I)} == set(P) - I
    for y in P: lo, hi = max(0, sum(y) - n + 1), min(y); ok["produit"] &= lo == hi == int(all(y))
    c = [r.randint(1, 9) for _ in range(n)]; w = [r.random() for _ in c]; w = [v / sum(w) for v in w]; ok["entier"] &= sum(a * b for a, b in zip(c, w)) >= min(c) - 1e-9; T = [r.randint(1, 50) for _ in P]; A = [i for i in range(len(P)) if r.random() < .6] or [0]; ok["regle_prix"] &= min(T[i] for i in A) >= min(T)
for n, x in ok.items(): dit(bool(x), f"résultat « {n} »")
# exercices
dit(all((y[3] >= y[0] + y[2] - 1) == (not (y[0] and y[2]) or y[3] == 1) for y in Y4) and all((y[2] <= y[0] + y[1]) == (not y[2] or y[0] + y[1] >= 1) for y in Y4) and all((sum(y[:3]) >= 2 * y[3]) == (not y[3] or sum(y[:3]) >= 2) for y in Y4), "ex 1 et 2"); dit(cout((0, 2)) == (43, 19, 24) and qui((0, 2)) == [2, 0, 0, 0, 0, 2] and cout((0, 2, 3)) == (46, 31, 15), "ex 3"); dit([y for y in Y4 if y[0] - y[1] + y[2] - y[3] > 1] == [(1, 0, 1, 0)], "ex 4")
dit(meilleur(lambda y: y[1] == 1)[:2] == (43, (1, 3)) and meilleur(lambda y: sum(y) == 3)[:2] == (45, (1, 2, 3)) and meilleur(lambda y: y[0] == 0)[0] == 37, "ex 5")
K = {S: min(sum(OUVRIR[i] for i in S) + sum(LIVRER[i][j] for j, i in enumerate(p)) for p in product(S, repeat=6) if 3 not in S or p.count(3) >= 5) for S in CHOIX}; dit(min(K.values()) == K[0,] == 39 and K[2, 3] == K[0, 3] == 43 and K[3,] == 42 and qui((2, 3)).count(3) == 4, "ex 6")
F, U, B = dict(A=200, B=300, C=100), dict(A=5, B=3, C=8), dict(A=80, B=70, C=50)
def prod(G):
    r, c = 100, sum(F[g] for g in G)
    for g in sorted(G, key=U.get): k = min(r, B[g]); c += k * U[g]; r -= k
    return c if r == 0 else None
dit([prod(g) for g in ("AB", "AC", "BC", "ABC")] == [860, 860, 850, 960] and not any(prod(g) for g in "ABC") and all(str(prod(g)) in co for g in ("AB", "AC", "BC", "ABC")), "ex 7"); dit(max(a + 3 - b for a in range(8) for b in range(6)) == 10 == max(b + 5 - a for a in range(8) for b in range(6)), "ex 8"); dit(meilleur(plus=lambda y: 3 * y[0] * y[2])[:2] == (37, (2, 3)), "ex 9"); dit(all((2 * y[3] <= y[0] + y[1]) == (y[3] <= y[0] and y[3] <= y[1]) for y in Y4), "ex 10")
D = lambda y: y[0] == 0; dit(meilleur(lambda y: D(y) and R["pas D3 et D4"](y)) == (42, (3,), 5) and meilleur(lambda y: R["pas D3 et D4"](y) and O(y) <= 20)[:2] == (39, (0,)), "ex 12")
js = (V.parents[1] / "commun/essai-depots.js").read_text(encoding="utf8"); dit(str(OUVRIR) in js and str(LIVRER) in js, "données de l'essai interactif"); bilan()
