"""Rejoue les codes du chapitre 2 et recalcule ses nombres.   python volumes/PRJ/code/controler_02.py"""
import random, re, sys
from pathlib import Path
from scipy.optimize import linprog
from rejeu import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_02 import *
rejouer("02-dates.qmd"); q = (V / "chapitres/02-dates.qmd").read_text(encoding="utf8"); s, D = tot(); T = tard(D); X = list(AVANT); lon = lambda c, d=DUREE: sum(d[x] for x in c)
tab = re.findall(r"^\| ([A-J]) \| .*? \| (\d+) \|$", q, re.M); dit(tab == [(x, str(s[x])) for x in X] + [(x, str(T[x])) for x in X[::-1]], "les deux tableaux de calcul")
dit(re.findall(r"^\| ([A-J]) \| [^|]* \| (\d+) \| ([A-J, ]*)\|$", q, re.M) == [(x, str(DUREE[x]), (", ".join(AVANT[x]) + " ").lstrip()) for x in X], "rappel des tâches")
dit({c: lon(c) for c in chemins()} == {"ABCHJ": 18, "ABFGJ": 16, "ABI": 11, "ADEHJ": 14}, "quatre chemins"); dit([jour(k) for k in (0, 7, 17, 18, 20)] == ["3 janvier", "21 février", "2 mai", "9 mai", "23 mai"] and [x for x in X if s[x] <= 8 < s[x] + DUREE[x]] == list("CEFI"), "vraies dates")
dit(all(tard(20)[x] == T[x] + 2 and tard(16)[x] == T[x] - 2 for x in X) and tard(16)["A"] == -2, "dates imposées"); z = tot(delai={"CH": 2}); dit(z[1] == 20 and z[0]["H"] == 17 and z[0]["J"] == 19, "séchage"); dit(3 ** 10 == 59049 and 9 * 9 == 81, "dix niveaux")
def pl(av, d, F=None):
    """Durée par programmation linéaire, et prix ; avec F, la dernière date possible de chaque tâche."""
    X = list(av); n = len(X); A, b, nom = [], [], []
    for x in X:
        for p in av[x]: r = [0] * (n + 1); r[X.index(p)] = 1; r[X.index(x)] = -1; A.append(r); b.append(-d[p]); nom.append(p + x)
        r = [0] * (n + 1); r[X.index(x)] = 1; r[n] = -1; A.append(r); b.append(-d[x]); nom.append(x)
    if F is None: r = linprog([0] * n + [1], A, b); return round(r.fun, 6), {k for k, m in zip(nom, r.ineqlin.marginals) if m < -1e-9}, r
    return {x: round(-linprog([-(y == x) for y in X] + [0], A, b, bounds=[(0, None)] * n + [(0, F)]).fun, 6) for x in X}
v, prix, r = pl(AVANT, DUREE); dit(v == 18 and prix == {"AB", "BC", "CH", "HJ", "J"} and sorted(set(r.ineqlin.marginals.round(6))) == [-1, 0], "programme linéaire et prix fictifs"); dit(pl(AVANT, DUREE, 18) == T and pl(AVANT, DUREE, 20) == tard(20), "dates au plus tard, par un autre calcul")
bon = True
for g in range(150):
    a = random.Random(g); N = "abcdefgh"[:a.randint(2, 8)]; av = {x: "".join(p for p in N[:i] if a.random() < .4) for i, x in enumerate(N)}; d = {x: a.randint(1, 9) for x in N}; S, E = tot(av, d); bon &= E == max(lon(c, d) for c in chemins(av)) == pl(av, d)[0] and pl(av, d, E + 2) == tard(E + 2, av, d)
dit(bon, "théorèmes sur 150 réseaux au hasard")
def cal(s, av=AVANT, d=DUREE): return all(s[x] >= s[p] + d[p] for x in av for p in av[x])
# exercices
z = tot(d={**DUREE, "F": 8}); dit(z[1] == 19 and (z[0]["G"], z[0]["J"]) == (15, 18) and lon("ABFGJ", {**DUREE, "F": 8}) == 19, "ex 1")
av, d = dict(V="", E="V", P="E", S="P", C="", L="C", I="SL"), dict(V=1, E=2, P=3, S=2, C=1, L=6, I=1); z = tot(av, d); dit(z == (dict(V=0, E=1, P=3, S=6, C=0, L=1, I=8), 9) and tard(9, av, d) == dict(V=0, E=1, P=3, S=6, C=1, L=2, I=8), "ex 2")
av, d = dict(P="", Q="P", R="Q", S="R", U="P", T="SU"), dict(P=1, Q=2, R=3, S=1, U=4, T=1); dit({c: lon(c, d) for c in chemins(av)} == dict(PQRST=8, PUT=6) and tot(av, d) == (dict(P=0, Q=1, R=3, S=6, U=1, T=7), 8), "ex 3")
c = dict(A=0, B=3, C=7, D=5, E=7, F=8, G=13, H=15, I=10, J=17); dit(cal(c) and max(c[x] + DUREE[x] for x in X) == 18 and all(s[x] <= c[x] <= T[x] for x in X) and not cal({**c, "D": 7}), "ex 4")
dit(tard(17) == dict(A=-1, B=2, C=6, D=6, E=8, F=8, G=13, H=14, I=13, J=16) and tot(d={**DUREE, "C": 7})[1] == 17 and tot(d={**DUREE, "E": 5})[1] == 18, "ex 5"); dit([tot(delai={"FG": k})[1] for k in (0, 1, 2, 3, 4)] == [18, 18, 18, 19, 20], "ex 6"); dit([tot(delai={"CH": -k})[1] for k in range(5)] == [18, 17, 16, 16, 16], "ex 7")
av = dict(A="", B="A", C="A", D="BC", E="D"); d = dict(A=4, B=5, C=3, D=3, E=3); z = tot(av, d); dit(z == (dict(A=0, B=4, C=4, D=9, E=12), 15) and tard(15, av, d)["C"] == 6, "ex 8"); dit((3 ** 5, 9 * 4, 3 ** 20, 9 * 19) == (243, 36, 3486784401, 171) and round(3 ** 20 / 1e6 / 60) == 58, "ex 9")
dit(all(tot(d={**DUREE, "E": v})[1] == max(18, 8 + v) and tot(d={**DUREE, "C": v})[1] == max(16, 10 + v) for v in range(0, 25)), "ex 10"); dit([tot(pas_avant={"I": r})[1] for r in (7, 14, 15, 16)] == [18, 18, 19, 20] and T["I"] == 14, "ex 11"); dit(lon("ABFGJ") == 16, "ex 12"); bilan()
