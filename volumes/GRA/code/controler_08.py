"""Rejoue les codes du chapitre 8 et recalcule ses nombres.   python volumes/GRA/code/controler_08.py"""
import random, re, sys
from itertools import combinations, permutations
from pathlib import Path
from rejeu import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_08 import *
rejouer("08-couplages.qmd"); lire = lambda f: (V / f).read_text(encoding="utf8"); q = lire("chapitres/08-couplages.qmd"); s = lire("exercices/08-enonces.qmd"); en = lire("exercices/_08-enonces.qmd")
def maxi(A):
    """Plus grand couplage d'une liste d'arêtes, par essai de tous les cas."""
    if not A: return 0
    (a, b), R = A[0], A[1:]; return max(maxi(R), 1 + maxi([e for e in R if not {a, b} & set(e)]))
def couv(A):
    S = sorted({x for e in A for x in e}, key=str); return next(k for k in range(len(S) + 1) for C in combinations(S, k) if all(set(e) & set(C) for e in A))
ar = lambda g: [(x, k) for x in g for k in g[x]]; groupes = lambda g: [G for k in range(1, len(g) + 1) for G in combinations(g, k)]; a = lambda g, G: len({k for x in G for k in g[x]})
for t_ in (q, s): dit({x: [int(k) for k in re.findall(r"S(\d)", l_)] for x, l_ in re.findall(r"^\| ([A-E]) \| (S.*) \|$", t_, re.M)} == ACCORDS, "tableau des accords")
G = ACCORDS; dit(len(DEBUT) == 3 and maxi(ar(G)) == couv(ar(G)) == len(FIN) == 4 and [g for g in groupes(G) if a(G, g) < len(g)] == [("C", "D", "E")], "3 puis 4 ; un seul groupe pose problème"); dit(explorer(G, "D", DEBUT)[0] == 5 and explorer(G, "D", DEBUT)[1] == {3: "D", 4: "D", 1: "B", 5: "B"}, "chemin D, S4, B, S5")
Z = {(x, k): maxi(ar({**G, x: G[x] + [k]})) for x in G for k in range(1, 6) if k not in G[x]}; dit(len(Z) == 15 and {z for z, n in Z.items() if n == 5} == {(x, k) for x in "CDE" for k in (1, 2, 5)} and list(Z.values()).count(4) == 6, "15 accords : 9 utiles, 6 inutiles")
tri = [("P", "Q"), ("Q", "R"), ("P", "R")]; dit((maxi(tri), couv(tri)) == (1, 2), "triangle")
def bloc(P, S, m): return [(x, k) for x in P for k in S if m[k] != x and P[x].index(k) < P[x].index(next(j for j in m if m[j] == x)) and S[k].index(x) < S[k].index(m[k])]
P, S = {"P": "XYZ", "Q": "XYZ", "R": "YXZ"}, {"X": "RQP", "Y": "PQR", "Z": "PQR"}; L = {x: "".join(r.split(" | ")) for x, r in re.findall(r"^\| ([P-RX-Z]) \| ([P-RX-Z] \| [P-RX-Z] \| [P-RX-Z]) \|$", q, re.M)}; dit(L == P | S, "classements"); m, T = stable(P, S)
dit(m == {"X": "R", "Y": "P", "Z": "Q"} and len(T) == 5 and sum(len(x) for x, _ in T) == 7 and not bloc(P, S, m) and bloc(P, S, {"X": "P", "Y": "Q", "Z": "R"}) == [("Q", "X"), ("R", "X")], "couplage stable en 5 tours et 7 demandes")
H = [re.findall(r"[^|]+", l_) for l_ in re.findall(r"^\| [1-5] (\|.*)\|$", q, re.M)]; dit([[c.strip() for c in h[1:4]] for h in H] == [[e.get(k, "") for k in "XYZ"] for _, e in T], "tableau des tours")
dit([sum(1 for _ in [0] if not bloc(P, S, dict(zip("XYZ", p)))) for p in permutations("PQR")].count(1) == 1, "un seul couplage stable")
ok = dict(berge=1, konig=1, hall=1, manque=1, accord=1, stable=1); N = 300
for z in range(N):
    r = random.Random(z); n, k = r.randint(2, 5), r.randint(2, 5); g = {x: [j for j in range(1, k + 1) if r.random() < .4] for x in "ABCDE"[:n]}; w, b = couplage(g); e = ar(g); L_, K_ = marques(g, w); C = (set(g) - L_) | K_
    ok["berge"] &= len(w) == maxi(e); ok["konig"] &= len(C) == len(w) == couv(e) and all(x in C or j in C for x, j in e); D = max([0] + [len(G_) - a(g, G_) for G_ in groupes(g)]); ok["hall"] &= (D == 0) == (len(w) == n); ok["manque"] &= len(w) == n - D and len(L_) - a(g, L_) == n - len(w)
    for x in g:
        for j in range(1, k + 1):
            if j not in g[x] and (x in C or j in C): ok["accord"] &= maxi(e + [(x, j)]) == len(w)
    n = r.randint(2, 5); P_ = {x: r.sample("VWXYZ"[:n], n) for x in "ABCDE"[:n]}; S_ = {x: r.sample("ABCDE"[:n], n) for x in "VWXYZ"[:n]}; m_, T_ = stable(P_, S_); ok["stable"] &= len(m_) == n and not bloc(P_, S_, m_) and sum(len(x) for x, _ in T_) <= n * n
for n, x in ok.items(): dit(bool(x), f"résultat « {n} » sur {N} cas au hasard")
# exercices
g = {"P": [1, 2], "Q": [1], "R": [2, 3], "T": [3, 4]}; w = {1: "P", 2: "R", 3: "T"}; k, v, _ = explorer(g, "Q", w); dit(k == 4 and echanger("Q", k, v, w) == [("Q", 1), ("P", 2), ("R", 3), ("T", 4)], "ex 1"); dit([a(G, x) for x in ("AB", "DE", "BCDE", "CDE")] == [4, 2, 4, 2], "ex 2"); e = [(1, 4), (2, 4), (3, 4), (3, 5), (3, 6)]; dit(maxi(e) == couv(e) == 2, "ex 3")
dit(Z["B", 2] == 4 and Z["E", 5] == 5, "ex 4"); M = [[int(x) for x in l_.split("|")[2:-1]] for l_ in re.findall(r"^\| [A-D] \|[\d |]+\|$", en, re.M)]; from figures_07 import HEURES, retirer; g = {x: [j + 1 for j, c in enumerate(l_) if c == 0] for x, l_ in zip("ABCD", M)}; w, _ = couplage(g); dit(M == retirer(HEURES)[3] and len(w) == 3 and marques(g, w) == ({"B", "C"}, {1}), "ex 5")
bis = lambda j: maxi([(x, k) for x in G for k in G[x]] + [(x, f"{j}b") for x in G if j in G[x]]); dit((bis(3), bis(2)) == (5, 4), "ex 6")
B = [(i, j) for i in range(4) for j in range(4) if (i, j) not in ((0, 0), (3, 3))]; g = {c: [d for d in B if abs(c[0] - d[0]) + abs(c[1] - d[1]) == 1] for c in B if sum(c) % 2}; w, _ = couplage(g); dit(len(B) == 14 and len(g) == 8 and len(w) == 6, "ex 7"); R_ = lambda n: [(i, (i + 1) % n) for i in range(n)]; dit([(maxi(R_(n)), couv(R_(n))) for n in (5, 6)] == [(2, 3), (3, 3)], "ex 8")
m2, T2 = stable(S, P); dit({x: k for k, x in m2.items()} == m and sum(len(x) for x, _ in T2) == 4 and len(T2) == 2, "ex 9"); P, S = {"P": "XY", "Q": "YX"}, {"X": "QP", "Y": "PQ"}; dit(stable(P, S)[0] == {"X": "P", "Y": "Q"} and stable(S, P)[0] == {"P": "Y", "Q": "X"} and not bloc(P, S, {"X": "P", "Y": "Q"}) and not bloc(P, S, {"X": "Q", "Y": "P"}), "ex 11")
js = (V.parents[1] / "commun/essai-couplage.js").read_text(encoding="utf8"); dit(all(f"{x}: {k}" in js for x, k in G.items()), "données de l'essai interactif"); bilan()
