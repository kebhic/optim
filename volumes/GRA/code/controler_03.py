"""Rejoue les codes du chapitre 3 et recalcule ses nombres.   python volumes/GRA/code/controler_03.py"""
import random, re, sys
from itertools import combinations, permutations
from math import factorial, inf, isclose, log
from pathlib import Path
from rejeu import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_03 import *
rejouer("03-chemins.qmd"); lire = lambda f: (V / f).read_text(encoding="utf8"); q = lire("chapitres/03-chemins.qmd"); e3 = lire("exercices/03-enonces.qmd"); c3 = lire("exercices/03-corriges.qmd"); D = distances(); D = {k: v[0] for k, v in D.items()}
def simples(p, y, L, oriente=0):
    """Toutes les chaînes (ou tous les chemins) sans repasser par un sommet."""
    if p[-1] == y: yield p; return
    for e in L:
        z = e[1] if e[0] == p[-1] else e[0] if e[1] == p[-1] and not oriente else ""
        if z and z not in p: yield from simples(p + z, y, L, oriente)
def bellman(L, dep, n=None):
    S = sorted({x for e in L for x in e}); d = {x: inf for x in S}; d[dep] = 0; o = [d]
    for _ in range(n or len(S) - 1):
        d = dict(d); [d.__setitem__(e[1], min(d[e[1]], o[-1][e[0]] + w)) for e, w in L.items()]; o.append(d)
    return o
def etapes(L, dep, ordre):
    """Le tableau de Dijkstra, pour un ordre donné ; vérifie que chaque lieu fixé a la plus petite étiquette."""
    d = {x: inf for x in ordre}; d[dep] = 0; F, o = [], []
    for x in ordre:
        assert d[x] == min(d[y] for y in ordre if y not in F); F.append(x); ch = {}
        for e, w in L.items():
            if x in e and (y := e.replace(x, "")) not in F and d[x] + w < d[y]: d[y] = ch[y] = d[x] + w
        o.append((x, d[x], ch))
    return o
tab = lambda s: [(a, int(b), {k: int(v) for k, v in re.findall(r"([A-Z]) (\d+)", c)}) for a, b, c in re.findall(r"^\| ([A-Z]) \| (\d+) \|((?: [A-Z] \d+,?)* ?)\|$", s, re.M)]
dit(tab(q) == etapes(LONG, "R", "RBACEDH"), "tableau de Dijkstra"); S = sorted((lg(c), c) for c in simples("R", "H", LONG)); dit(len(S) == 12 and S[0] == (16, "RBCDH") and S[1][0] > 16 and S[-1][0] == 38, "12 trajets, de 16 à 38 km"); dit(lg("RBCADH") == 20, "règle gloutonne")
def mat(s): return [[int(k) for k in m.split(" | ")] for m in re.findall(r"^\| [RA-EH] \| (\d+(?: \| \d+){6}) \|$", s, re.M)]
M = [[D[x, y] for y in LIEUX] for x in LIEUX]; dit(mat(q) == M == mat(e3), "tableau des distances, deux fois")
B = [["$\\infty$" if v == inf else str(v) for v in (d[x] for x in "PQST")] for d in bellman(NEG, "P")]; dit([r.replace("**", "").split(" | ")[1:] for r in re.findall(r"^\| ((?:Début|[123]) \| 0 .*) \|$", q, re.M)] == B, "tableau de Bellman-Ford"); dit(dijkstra(NEG, "P", 1)[-1][1]["T"] == 6 and bellman(NEG, "P")[-1]["T"] == 5, "Dijkstra se trompe : 6 au lieu de 5"); C = bellman({**NEG, "QS": 1}, "P", 4); dit(C[-1] != C[-2], "circuit négatif : une étiquette baisse encore au passage n")
def ferme(f): L = {e: w for e, w in LONG.items() if e != f}; E = dijkstra(L)[-1]; return remonter(E[2], "R", "H"), E[1]["H"]
F = {a: (b.replace(", ", ""), int(c)) for a, b, c in re.findall(r"^\| ([A-Z]{2}) \| (R(?:, [A-Z])+) \| (\d+) \|$", q, re.M)}; dit({f: ferme(f) for f in LONG if ferme(f)[1] > 16} == F and all(ferme(f)[1] == 16 for f in LONG if f not in F), "routes fermées"); dit(all(sum(lg(c) == F[f][1] for c in simples("R", "H", {e: w for e, w in LONG.items() if e != f})) == 1 for f in F), "chaque nouveau trajet est unique")
dit([(a, int(b), int(c)) for a, b, c in re.findall(r"^\| ([A-Z]) \| \**(\d+)\** \| \**(\d+)\** \|$", q, re.M)] == [(x, max(r), sum(r)) for x, r in zip(LIEUX, M)], "centre et médiane"); arb = lambda A: [sum(1 for _ in A) and dijkstra({e: LONG[e] for e in A})[-1][1][x] for x in LIEUX]; A2 = ["RA", "RB", "BC", "BE", "CD", "DH"]; dit(km(A2) == 28 and arb(A2) == M[0] and [a - b for a, b in zip(arb(TUY), M[0])] == [0, 1, 0, 0, 0, 0, 0], "deux arbres")
ok = dict(dijkstra=1, morceau=1, bellman=1, floyd=1, large=1); vus = 0
for g in range(400):
    r = random.Random(g); s = LIEUX[:r.randint(3, 6)]; L = {a + b: r.randint(0, 9) for a, b in combinations(s, 2) if r.random() < .6}
    if len(atteint(s[0], L)) < len(s): continue
    vus += 1; d = dijkstra(L, s[0])[-1][1]; w = lambda c, L=L: sum(L[a + b] if a + b in L else L[b + a] for a, b in zip(c, c[1:])); f = distances(L)
    ok["dijkstra"] &= all(d[y] == min(w(c) for c in simples(s[0], y, L)) for y in s); ok["morceau"] &= all(w(c) == f[a, b][0] for a in s for b in s for c in [f[a, b][1]] if a != b) and all(w(c[i:j]) == f[c[i], c[j - 1]][0] for y in s[1:] for c in [f[s[0], y][1]] for i in range(len(c)) for j in range(i + 2, len(c) + 1))
    m = dijkstra(L, s[0], joint=max)[-1][1]; ok["large"] &= all(m[y] == min(max(w(c[i:i + 2]) for i in range(len(c) - 1)) for c in simples(s[0], y, L)) for y in s[1:])
    G = {a + b: r.randint(-3, 9) for a, b in permutations(s, 2) if r.random() < .5}; G.update({s[0] + b: r.randint(3, 12) for b in s[1:]}); X = {(a, b): 0 if a == b else G.get(a + b, inf) for a in s for b in s}
    for k in s:
        for a in s:
            for b in s: X[a, b] = min(X[a, b], X[a, k] + X[k, b])
    h = bellman(G, s[0], len(s)); neg = h[-1] != h[-2]; ok["floyd"] &= neg == any(X[a, a] < 0 for a in s)
    if not neg: v = lambda c: sum(G[a + b] for a, b in zip(c, c[1:])); ok["bellman"] &= all(h[-2][y] == min(v(c) for c in simples(s[0], y, G, 1)) for y in s); ok["floyd"] &= all(X[s[0], y] == h[-2][y] for y in s)
for n, k in ok.items(): dit(bool(k), f"résultat « {n} » sur {vus} graphes au hasard")
# exercices
N = dict(PQ=7, PS=2, QS=4, QT=3, QU=6, ST=8, TU=2); dit(re.search(r"^\| Minutes \| (.*) \|$", lire("exercices/_03-enonces.qmd"), re.M)[1].split(" | ") == [str(w) for w in N.values()] and tab(c3) == etapes(N, "P", "PSQTU") and remonter(dijkstra(N, "P")[-1][2], "P", "U") == "PSQTU", "ex 1"); dit(6 + 3 < 10 and 9 + 2 == 11, "ex 2")
E = dijkstra(dep="A"); dit([x for x, *_ in E] == list("ACBDEHR") and remonter(E[-1][2], "A", "H") == "ACDH" and remonter(E[-1][2], "A", "E") == "ACBE", "ex 3"); T3 = sorted((len(c) - 1, lg(c), c) for c in simples("R", "H", LONG)); dit(T3[0][0] == 3 and [t for t in T3 if t[0] == 3] == [(3, 18, "RBEH"), (3, 19, "RADH")], "ex 4")
rt = lambda x: dijkstra({**LONG, "DE": x})[-1]; dit(remonter(rt(4)[2], "R", "H") == "RBEDH" and [rt(x)[1]["H"] for x in (4, 5, 6)] == [15, 16, 16], "ex 5"); pas = lambda p: min((lg(c) + p * ("B" in c), c) for c in simples("R", "H", LONG)); dit(pas(2) == (17, "RACDH") and pas(.9)[1] == "RBCDH" and pas(1)[0] == 17, "ex 6"); dit(D["R", "E"] + D["E", "H"] == 18 and D["R", "A"] + D["A", "E"] + D["E", "H"] == 25 and D["R", "E"] + D["E", "A"] + D["A", "H"] == 24 and factorial(5) == 120 and factorial(10) > 3e6, "ex 7")
p = dict(PQ=.9, PS=.95, SQ=.9, ST=.7, QT=.8); W = {e: -log(x) for e, x in p.items()}; E = dijkstra(W, "P", 1)[-1]; dit(remonter(E[2], "P", "T") == "PQT" and isclose(.9 * .8, .72) and isclose(.95 * .7, .665) and isclose(.95 * .9 * .8, .684), "ex 8")
k = [0, 110, 140, 200, 300]; dit(k[1:] == [100 + sum((10, 30, 60, 100)[:i]) for i in range(1, 5)], "ex 9, coûts"); d = [0]; [d.append(min(d[i] + k[j - i] for i in range(j))) for j in range(1, 5)]; dit(d == [0, 110, 140, 200, 280] and sum(d[i] + k[4 - i] == 280 for i in range(4)) == 1, "ex 9"); Z = {e: w + 3 for e, w in NEG.items()}; dit(Z == dict(PQ=7, PS=9, SQ=0, QT=5) and sorted((sum(Z[a + b] for a, b in zip(c, c[1:])), c) for c in simples("P", "T", Z, 1)) == [(12, "PQT"), (14, "PSQT")], "ex 10"); dit(isclose(100 * 2 * 3 * .17, 102) and round(-log(1.02), 2) == -.02, "ex 11"); m = dijkstra(joint=max)[-1][1]; dit([m[x] for x in "RABCDEH"] == [0] + [6] * 6, "ex 12")
js = (V.parents[1] / "commun/essai-trajet.js").read_text(encoding="utf8"); dit(all(f"{e}: {w}" in js for e, w in LONG.items()), "données de l'essai interactif"); bilan()
