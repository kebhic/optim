"""Rejoue les codes du chapitre 7 et recalcule ses nombres.   python volumes/PRJ/code/controler_07.py"""
import random, re, sys
from itertools import combinations
from pathlib import Path
from rejeu import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_07 import *
rejouer("07-ressources.qmd"); q = (V / "chapitres/07-ressources.qmd").read_text(encoding="utf8"); X = list(AVANT); s0 = tot()[0]; O = ordres(); T = tard(18)
def permis(s, K, r=BESOIN, av=AVANT, d=DUREE): return max(charge(s, r, d)) <= K and all(s[x] >= s[p] + d[p] for x in av for p in av[x])
def mieux(K, r=BESOIN, av=AVANT, d=DUREE, extra=None): return min(liste(L, K, r, av, d, extra)[1] for L in ordres(av))
def exact(K, r, av, d):
    """Meilleure durée par essai de tous les débuts (petits projets)."""
    L = ordres(av)[0]; H = sum(d.values()); b = [H]
    def f(i, s, u):
        if i == len(L): b[0] = min(b[0], max(s[x] + d[x] for x in s)); return
        x = L[i]
        for t in range(max([s[p] + d[p] for p in av[x]], default=0), b[0] - d[x] + 1):
            if all(u[k] + r[x] <= K for k in range(t, t + d[x])): v = u[:]; v[t:t + d[x]] = [c + r[x] for c in u[t:t + d[x]]]; f(i + 1, {**s, x: t}, v)
    f(0, {}, [0] * (H + 1)); return b[0]
dit(re.findall(r"^\| ([A-J]) \| [^|]* \| (\d+) \| (\d+) \|$", q, re.M)[:10] == [(x, str(DUREE[x]), str(BESOIN[x])) for x in X], "tableau des besoins"); dit(charge(s0) == [2] * 7 + [7] * 4 + [5] * 4 + [3, 3, 1] and max(charge({**s0, "I": 11})) == 6 and permis({**s0, "I": 11}, 6), "charge et lissage")
s5, D5 = liste(URGENTE, 5); dit(URGENTE == "ABCDEFGIHJ" and re.findall(r"^\| ([A-J]) \| \d+ \| \d[^|]* \| (\d+) \|$", q, re.M) == [(x, str(s5[x])) for x in URGENTE] and D5 == 20 and permis(s5, 5), "liste avec 5 personnes")
B = {K: mieux(K) for K in range(3, 8)}; dit(re.findall(r"^\| (\d) \| (\d+) \| (\d+) \| (\d+) \|$", q, re.M) == [tuple(map(str, (K, B[K], liste(URGENTE, K)[1], liste(COURTE, K)[1]))) for K in (7, 6, 5, 4, 3)], "tableau des règles")
dit(len(O) == 536 and liste("ABDEFCHGIJ", 3)[1] == 26 and sum(BESOIN[x] * DUREE[x] for x in X) == 69, "536 listes, 26 semaines, travail 69")
G = "ABCFGHJ"; lie = lambda a, b: any(a in c and b in c for c in chemins()); dit(all(lie(a, b) or BESOIN[a] + BESOIN[b] > 4 for a, b in combinations(G, 2)) and sum(DUREE[x] for x in G) == 26, "groupe de 26 semaines")
T19 = tard(19); dit((T19["J"], T19["H"], T19["C"], T19["G"], T19["F"]) == (18, 16, 8, 15, 10) and all(c <= 10 < c + 8 for c in (7, 8)) and all(f <= 10 < f + 5 for f in range(7, 11)) and s0["E"] + 6 == 11, "preuve de 20 semaines")
ok = dict(permis=True, meilleure=True, limites=True, vide=True)
for g in range(120):
    r = random.Random(g); N = "PQRST"[:r.randint(2, 5)]; av = {x: "".join(p for p in N[:i] if r.random() < .4) for i, x in enumerate(N)}; d = {x: r.randint(1, 4) for x in N}; be = {x: r.randint(0, 3) for x in N}; K = r.randint(max(1, *be.values()), 5); L = [liste(o, K, be, av, d) for o in ordres(av)]; m = min(D for _, D in L)
    ok["permis"] &= all(permis(s, K, be, av, d) for s, _ in L); ok["meilleure"] &= m == exact(K, be, av, d); ok["limites"] &= m >= max(tot(av, d)[1], sum(be[x] * d[x] for x in N) / K); ok["vide"] &= all(D <= sum(d.values()) and all(any(s[x] <= u < s[x] + d[x] for x in s) for u in range(D)) for s, D in L)
for n, v in ok.items(): dit(v, f"résultat « {n} » sur 120 projets au hasard")
# exercices
av, d, be = dict(V="", E="V", P="E", S="P", C="", L="C", I="SL"), dict(V=1, E=2, P=3, S=2, C=1, L=6, I=1), dict(V=2, E=1, P=2, S=2, C=1, L=0, I=3); dit(charge(tot(av, d)[0], be, d) == [3, 1, 1, 2, 2, 2, 2, 2, 3] and sum(be[x] * d[x] for x in d) == 18, "ex 1"); dit([max(charge({**s0, "I": i})) for i in (9, 10, 11)] == [7, 7, 6], "ex 2")
av, d, be = dict(U="", V="", W="", X="V"), dict(U=4, V=2, W=3, X=2), dict(U=2, V=3, W=2, X=2); dit(liste("UVWX", 4, be, av, d) == (dict(U=0, V=4, W=0, X=6), 8) and liste("VWUX", 4, be, av, d) == (dict(V=0, W=2, U=2, X=5), 7) and exact(4, be, av, d) == 7, "ex 3"); dit(charge({**s0, "I": 11}).count(6) == 8 and 96 - 90 == 6 and 96 - 40 == 56, "ex 4")
av, d, be = dict(P="", Q="P", R="Q", S="R", U="P", T="SU"), dict(P=1, Q=2, R=3, S=1, U=4, T=1), dict(P=1, Q=1, R=2, S=2, U=2, T=3); dit(exact(3, be, av, d) == 10 == sum(d[x] for x in "PRSUT") and permis(dict(P=0, U=1, Q=1, R=5, S=8, T=9), 3, be, av, d), "ex 5")
av, d, be = dict(P="", Q="", R="Q", S="", T="R"), dict(P=2, Q=3, R=2, S=3, T=2), dict(P=3, Q=1, R=3, S=2, T=3); dit([liste("PQRST", K, be, av, d) for K in (3, 4)] == [(dict(P=0, Q=2, R=5, S=2, T=7), 9), (dict(P=0, Q=0, R=3, S=5, T=8), 10)] and liste("PQSRT", 4, be, av, d) == (dict(P=0, Q=0, S=2, R=5, T=7), 9), "ex 6")
dit(mieux(99, extra=({x: 1 for x in "FGIJ"}, 1)) == 20 and mieux(99, extra=({x: 1 for x in "FGJ"}, 1)) == 18, "ex 7"); b2, d2 = {**BESOIN, "C": 2}, {**DUREE, "C": 12}; dit(liste("ABCDEFGHIJ", 4, b2, AVANT, d2) == (dict(A=0, B=3, C=7, D=3, E=5, F=11, G=16, H=19, I=7, J=21), 22) and tot(d=d2)[1] == 22, "ex 8")
dit(liste("ADBIFGECHJ", 6) == (dict(A=0, D=3, B=3, I=7, F=7, G=12, E=5, C=11, H=19, J=21), 22) and liste(COURTE, 6)[1] == 22, "ex 9"); dit(sum(DUREE.values()) == 38, "ex 10"); dit(sum(27 - DUREE[x] for x in X) == 232 and 10 + 11 + 10 + 26 == 57 and 200 * 296 == 59200, "ex 11"); dit(mieux(2, dict.fromkeys("PQRST", 1), dict.fromkeys("PQRST", ""), dict(P=3, Q=5, R=2, S=4, T=6)) == 10 and round(2 ** 39 / 1e9) == 550, "ex 12")
js = (V.parents[1] / "commun/essai-equipe-projet.js").read_text(encoding="utf8"); dit(re.search(r"MIN = \{(.*?)\}", js)[1].replace(" ", "") == ",".join(f"{K}:{B[K]}" for K in B), "données de l'essai interactif"); bilan()
