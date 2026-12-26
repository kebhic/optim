"""Rejoue les codes du chapitre 3 et recalcule ses nombres.   python volumes/PRJ/code/controler_03.py"""
import random, re, sys
from pathlib import Path
from rejeu import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_03 import *
rejouer("03-marges.qmd"); q = (V / "chapitres/03-marges.qmd").read_text(encoding="utf8"); s, D = tot(); T = tard(D); M, L = marges(); X = list(AVANT); lon = lambda c, d=DUREE: sum(d[x] for x in c)
dit(re.findall(r"^\| ([A-J]) \| [^|]* \| (\d+) \| (\d+) \| (\d+) \|$", q, re.M) == [(x, str(DUREE[x]), str(s[x]), str(T[x])) for x in X], "tableau des dates")
dit([list(map(int, re.search(rf"^\| {n} \|(.*)\|$", q, re.M)[1].split("|"))) for n in ("Totale", "Libre")] == [list(M.values()), list(L.values())], "tableau des marges")
dit(re.findall(r"^\| (\d) \| (\d+) \| (\d+) \| (\d+) \|$", q, re.M) == [(str(c), str(10 + c), "16", str(retard({"C": c - 8}))) for c in (8, 7, 6, 5)], "travaux plus courts")
dit((retard({"E": 2}), retard({"C": 1}), retard({"D": 4}), retard({"D": 4, "E": 4}), retard({"D": 4, "F": 2})) == (18, 19, 18, 22, 18), "retards du cours")
a, F = tot(d=SUIVI); m = marges(d=SUIVI)[0]; dit(F == 19 and (a["C"], a["H"], a["G"] + 3, a["J"], a["E"] + 8, m["E"]) == (8, 16, 16, 18, 13, 3) and retard({"C": -1}, SUIVI) == 18, "suivi à la semaine 8")
ok = dict(chemins=1, critique=1, retard=1, libre=1, inde=1, deux=1, file=1)
for g in range(200):
    r = random.Random(g); N = "abcdefgh"[:r.randint(2, 8)]; av = {x: "".join(p for p in N[:i] if r.random() < .4) for i, x in enumerate(N)}; d = {x: r.randint(1, 9) for x in N}
    S, E = tot(av, d); TT = tard(E, av, d); m, li = marges(av, d); C = chemins(av); su = {x: [y for y in N if x in av[y]] for x in N}; long = {x: max(lon(c, d) for c in C if x in c) for x in N}
    ok["chemins"] &= all(m[x] == E - long[x] for x in N); ok["critique"] &= all((m[x] == 0) == any(lon(c, d) == E and x in c for c in C) for x in N)
    for x in N:
        for k in range(0, 13): ok["retard"] &= retard({x: k}, d, av) == E + max(0, k - m[x])
        n = tot(av, {**d, x: d[x] + li[x]})[0]; n1 = tot(av, {**d, x: d[x] + li[x] + 1}); ok["libre"] &= 0 <= li[x] <= m[x] and n == S and (n1[0] != S or n1[1] != E)
        i = min([S[y] for y in su[x]], default=E) - max([TT[p] + d[p] for p in av[x]], default=0) - d[x]; ok["inde"] &= max(0, i) <= li[x]
        for y in N:
            if x < y:
                u, v = r.randint(0, 9), r.randint(0, 9); b = [c for c in C if x in c and y in c]; ok["deux"] &= retard({x: u, y: v}, d, av) == max([E, long[x] + u, long[y] + v] + [lon(c, d) + u + v for c in b]) <= E + u + v
            if av[y] == x: ok["file"] &= m[x] <= m[y] and (su[x] != [y] or (m[x] == m[y] and li[x] == 0))
for n, v in ok.items(): dit(bool(v), f"résultat « {n} » sur 200 réseaux au hasard")
# exercices
dit([retard(r) for r in ({"I": 5}, {"G": 3}, {"H": 1})] == [18, 19, 19], "ex 1")
av, d = dict(V="", E="V", P="E", S="P", C="", L="C", I="SL"), dict(V=1, E=2, P=3, S=2, C=1, L=6, I=1); m, li = marges(av, d); dit([x for x in m if m[x]] == ["C", "L"] and (m["C"], m["L"], li["C"], li["L"]) == (1, 1, 0, 1), "ex 2")
av, d = dict(P="", Q="P", R="Q", S="R", U="P", T="SU"), dict(P=1, Q=2, R=3, S=1, U=4, T=1); dit(marges(av, d)[0] == dict(P=0, Q=0, R=0, S=0, U=2, T=0) and [retard({"R": -k}, d, av) for k in (1, 2)] == [7, 6] and not any(marges(av, {**d, "R": 1})[0].values()), "ex 3")
dit([retard(r) for r in ({"D": 2, "E": 3}, {"D": 2, "F": 2}, {"F": 1, "G": 2})] == [19, 18, 19], "ex 4")
w = {**DUREE, "E": 12}; dit([retard(r, w) for r in ({}, {"C": -2}, {"H": -1}, {"D": -1})] == [20, 20, 19, 19] and [x for x in X if marges(d=w)[0][x] == 0] == list("ADEHJ") and marges(d=w)[0]["C"] == 2, "ex 5")
w = {**DUREE, "C": 10, "F": 6}; a, F = tot(d=w); dit(F == 20 and (a["G"], a["H"], a["J"]) == (13, 17, 19) and marges(d=w)[0]["G"] == 3 and retard({"C": -2}, w) == retard({"C": -1, "H": -1}, w) == 18, "ex 6")
w = {**DUREE, "C": 6}; dit(marges(d=w)[0] == dict(A=0, B=0, C=0, D=2, E=2, F=0, G=0, H=0, I=5, J=0) and retard({"A": -1}, w) == retard({"C": -1, "F": -1}, w) == 15, "ex 7")
av, d = dict(A="", B="", X="A", Y="AB"), dict(A=2, B=3, X=3, Y=2); dit(tot(av, d) == (dict(A=0, B=0, X=2, Y=3), 5) and not any(marges(av, d)[0].values()) and {c: lon(c, d) for c in chemins(av)} == dict(AX=5, AY=4, BY=5), "ex 8")
dit(all(marges(F=f)[0][x] == M[x] + f - 18 for f in (17, 20) for x in X), "ex 9")
su = {x: [y for y in X if x in AVANT[y]] for x in X}; dit([min([s[y] for y in su[x]], default=18) - max(T[p] + DUREE[p] for p in AVANT[x]) - DUREE[x] for x in "EGI"] == [0, 0, 7], "ex 10")
dit(all(retard({"D": r, "E": k}) == max(18, 14 + r + k) and retard({"D": r, "F": k}) == max(18, 14 + r, 16 + k) for r in range(10) for k in range(10)), "ex 11"); dit(M["D"] == M["E"] == 4 and M["F"] == M["G"] == 2 and L["D"] == L["F"] == 0, "ex 12"); bilan()
