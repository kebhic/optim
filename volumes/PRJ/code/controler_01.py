"""Rejoue les codes du chapitre 1 et recalcule ses nombres.   python volumes/PRJ/code/controler_01.py"""
import re, sys
from itertools import permutations, product
from math import comb, factorial
from pathlib import Path
from rejeu import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_01 import *
rejouer("01-reseau.qmd"); T = list(AVANT); L = [(p, x) for x in T for p in AVANT[x]]
def mene(av, a, b): return a in av[b] or any(mene(av, a, p) for p in av[b])
def inutiles(av): return {(p, x) for x in av for p in av[x] if any(mene(av, p, q) for q in av[x] if q != p)}
def ok(s, av): return sorted(s) == sorted(av) and all(s.index(p) < s.index(x) for x in av for p in av[x])
def debuts(av, d):
    s = {}
    for x in ordre(av)[0]: s[x] = max([s[p] + d[p] for p in av[x]], default=0)
    return s, max(s[x] + d[x] for x in s)
# le tableau du texte est bien celui du programme
q = (V / "chapitres/01-reseau.qmd").read_text(encoding="utf8"); tab = re.findall(r"^\| ([A-J]) \| .*? \| (\d+) \| ([A-J, ]*)\|$", q, re.M); dit({a: (int(d), c.replace(", ", "").strip()) for a, d, c in tab} == {x: (DUREE[x], AVANT[x]) for x in T}, "tableau du texte")
dit(len(L) == 11 and sum(DUREE.values()) == 38 and not inutiles(AVANT) and mene(AVANT, "C", "J"), "onze liens, aucun inutile, 38 semaines"); dit(debuts(AVANT, DUREE)[1] == 18, "18 semaines au mieux")
dit(factorial(10) == 3628800 and compte(AVANT) == 536 and round(3628800 / 536, -2) == 6800 and sum(ok("A" + "".join(p) , AVANT) for p in permutations("BCDEFGHIJ")) == 536, "536 ordres, comptés de deux façons")
pas, o = [], []
while len(o) < 10: f = [x for x in T if x not in o and set(AVANT[x]) <= set(o)]; pas.append(", ".join(f)); o.append(f[0])
dit(all(f"| {k} | {f} | {x} |" in q for k, (f, x) in enumerate(zip(pas, o), 1)), "tableau des tâches libres")
X = {**AVANT, "F": "BJ"}; dit(ordre(X)[1] == "FGJ" and set(cercle(X)) == set("FGJ") and DUREE["F"] + DUREE["G"] + DUREE["J"] == 9, "cercle F, G, J")
def alea(g):
    import random
    r = random.Random(g); n = r.randint(3, 7); N = "abcdefg"[:n]; return {x: "".join(p for p in N if p != x and r.random() < .3) for x in N}
E = [alea(g) for g in range(400)]; exi = [any(ok("".join(p), a) for p in permutations(a)) for a in E]; dit(all((not ordre(a)[1]) == e and (not e or ok(ordre(a)[0], a)) for a, e in zip(E, exi)) and 0 < sum(exi) < 400, f"théorème sur 400 réseaux au hasard, dont {sum(exi)} sans cercle")
def sans(av): u = inutiles(av); return {x: "".join(p for p in av[x] if (p, x) not in u) for x in av}
dit(all(all(mene(a, x, y) == mene(sans(a), x, y) for x in a for y in a) for a, e in zip(E, exi) if e), "ex 12 : enlever ensemble tous les liens inutiles")
# les flèches
F = dict(A=(1, 2), B=(2, 3), D=(2, 4), C=(3, 6), E=(4, 6), F=(3, 5), G=(5, 7), H=(6, 7), I=(3, 8), J=(7, 8)); fic = [(5, 6)]; at = lambda e, f: e == f or any(at(b, f) for a, b in list(F.values()) + fic if a == e); H = {**AVANT, "H": "CEF"}
dit(all(at(F[a][1], F[b][0]) == mene(H, a, b) for a in T for b in T if a != b), "réseau à flèches : les mêmes liens")
# exercices
dit([x for x in T if x not in "AB" and set(AVANT[x]) <= set("AB")] == list("CDFI") and [x for x in T if x != "J" and not mene(AVANT, x, "J")] == ["I"] and [x for x in T if mene(AVANT, "B", x)] == list("CFGHIJ"), "ex 1"); dit([ok(s, AVANT) for s in ("ADEBFICHGJ", "ABFGCHDEJI", "ABIFGDCEHJ")] == [True, False, True], "ex 2")
P = dict(P="", Q="P", R="PQ", S="QR", U="P", T="PSU"); dit(inutiles(P) == {("P", "R"), ("Q", "S"), ("P", "T")} and sum(map(len, sans(P).values())) == 6, "ex 3"); K = dict(K="", L="", M="K", N="KL", O="MN", P="L"); dit(list(niveaux(K).values()) == [1, 1, 2, 2, 3, 2] and ordre(K)[0] == "KLMNOP", "ex 4")
S = dict(V="", E="V", P="E", S="P", C="", L="C", I="SL"); dit(niveaux(S) == dict(V=1, E=2, P=3, S=4, C=1, L=2, I=5) and ok("CVELPSI", S) and not inutiles(S), "ex 5"); C = dict(a="c", b="a", c="d", d="b", e="a", f="e"); dit(ordre(C)[0] == "" and set(cercle(C)) == set("abcd") and all(not ordre({**C, x: ""})[1] for x in "abcd") and ordre({**C, "e": ""})[1] and mene({**C, "a": ""}, "b", "c"), "ex 6")
Y = {**AVANT, "D": "AC", "I": "BJ"}; dit(inutiles(Y) == {("A", "D"), ("B", "I"), ("C", "H")} and niveaux(Y) == dict(A=1, B=2, C=3, F=3, D=4, G=4, E=5, H=6, J=7, I=8) and debuts(Y, DUREE)[1] > 18, f"ex 7 ({debuts(Y, DUREE)[1]} semaines)")
dit(compte(dict(p="", q="p", r="", s="r", t="s")) == comb(5, 2) == 10 and compte({x: v for x, v in AVANT.items() if x != "I"}) == 71 and 536 - 71 == 465 == compte({**AVANT, "J": "GHI"}), "ex 9")
n = niveaux(AVANT); du = [max(DUREE[x] for x in T if n[x] == k) for k in range(1, 6)]; dit(du == [3, 4, 8, 3, 1] and sum(du) == 19 and debuts(AVANT, DUREE)[0] == dict(A=0, B=3, C=7, D=3, E=5, F=7, G=12, H=15, I=7, J=17), "ex 10")
G = {**AVANT, "G": "CF"}
def fleches(finC):  # C finit au début de G, au début de H, ou à part
    ar = [("F", "g"), ("E", "h")] + {"g": [("C", "g"), ("g", "h")], "h": [("C", "h"), ("h", "g")], "part": [("C", "c"), ("c", "g"), ("c", "h")]}[finC]; at = lambda a, b: any(y == b or at(y, b) for x, y in ar if x == a); return all(at(x, "g") == (x in "CF") and at(x, "h") == (x in "CE") for x in "CEF")
dit([fleches(k) for k in ("g", "h", "part")] == [False, False, True], "ex 11"); Z = dict(x="yz", y="xz", z="xy"); dit(len(inutiles(Z)) == 6 and ordre(Z)[1] == "xyz" and not ordre(sans(Z))[1], "ex 12, le cercle"); bilan()
