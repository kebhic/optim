"""Rejoue les codes du chapitre 1 et recalcule ses nombres.   python volumes/GRA/code/controler_01.py"""
import random, re, sys
from itertools import combinations, permutations
from pathlib import Path
from rejeu import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_01 import *
rejouer("01-graphe.qmd"); q = (V / "chapitres/01-graphe.qmd").read_text(encoding="utf8"); d = degres(LONG); v = voisins(); D = distances()
dit(len(LONG) == 10 and sum(LONG.values()) == 53 and re.search(r"^\| Degré \| (.*) \|$", q, re.M)[1].split(" | ") == [str(d[x]) for x in LIEUX] and sum(d.values()) == 20 and impairs(LONG) == "ABDE", "longueurs et degrés")
dit(re.findall(r"^\| ([RA-EH]) \| ([RA-EH](?:, [RA-EH])*) \|$", q, re.M) == [(x, ", ".join(sorted(v[x], key="RABCDEH".find))) for x in LIEUX], "liste des voisins"); M = [[int(y in v[x]) for y in LIEUX] for x in LIEUX]; dit([[int(k) for k in m.split(" | ")] for m in re.findall(r"^\| [RA-EH] \| ([01](?: \| [01]){6}) \|$", q, re.M)] == M, "matrice")
dit(atteint("R", LONG) == list(LIEUX) and all(len(atteint("R", [e for e in LONG if e != f])) == 7 for f in LONG), "connexe, et solide"); dit(set("".join(sorted(e)) for c in ("RACBR", "ACDA", "BCEB", "CDHEC") for e in zip(c, c[1:])) == {"".join(sorted(e)) for e in LONG}, "quatre cycles couvrent les routes")
dit([(a, b.replace(", ", ""), int(k)) for a, b, k in re.findall(r"^\| ([A-E]{2}) \| ([A-E](?:, [A-E])+) \| (\d+) \|$", q, re.M)] == [(a + b, D[a, b][1], D[a, b][0]) for a, b in combinations("ABDE", 2)], "distances"); dit([(c, "".join(a + b for a, b in p)) for c, p in postier()] == [(9, "ADBE"), (15, "ABDE"), (15, "AEBD")], "trois façons")
z = re.sub(r"[^A-Z]", "", re.search(r"ordre possible :\n(.*?)On vérifie", q, re.S)[1].replace("text", "").replace("aligned", "")); dit(z == TOUR and lg(TOUR) == 62 and [int(k) for k in re.findall(r"\d+", re.search(r"On vérifie les longueurs :(.*?)=62", q, re.S)[1])] == [lg(a + b) for a, b in zip(TOUR, TOUR[1:])], "tour écrit à la main")
dit([sum(1 for _ in paires("abcdefghijklmnopqrst"[:n])) for n in (4, 10)] == [3, 945] and 654729075 == eval("*".join(map(str, range(1, 20, 2)))), "nombre de façons")
def court(L, dep):
    """Plus court tour par recherche complète (petits graphes) : état = lieu et routes vues."""
    import heapq; E = list(L); but = (1 << len(E)) - 1; f, vu = [(0, dep, 0)], set()
    while f:
        w, x, s = heapq.heappop(f)
        if (x, s) == (dep, but): return w
        if (x, s) in vu: continue
        vu.add((x, s))
        for k, e in enumerate(E):
            if x in e: heapq.heappush(f, (w + L[e], e.replace(x, ""), s | 1 << k))
dit(court(LONG, "R") == 62, "62 km : meilleur tour, par recherche complète"); ok = dict(postier=1, euler=1, connexe=1, cycle=1, degres=1)
for g in range(150):
    r = random.Random(g); S = LIEUX[:r.randint(3, 6)]; P = [a + b for a, b in combinations(S, 2)]; L = {e: r.randint(1, 9) for e in P if r.random() < .6}
    if len({x for e in L for x in e}) < len(S): continue
    c = len(atteint(S[0], L)) == len(S); ok["degres"] &= sum(degres(L).values()) == 2 * len(L) and len(impairs(L)) % 2 == 0; ok["connexe"] &= not c or len(L) >= len(S) - 1
    if not c or len(L) > 9: continue
    ok["postier"] &= court(L, S[0]) == sum(L.values()) + postier(L)[0][0]; t = tour(S[0], L); ok["euler"] &= (t[0] == t[-1] and Counter("".join(sorted(p)) for p in zip(t, t[1:])) == Counter("".join(sorted(e)) for e in L)) == (not impairs(L))
    for e in L: R = [f for f in L if f != e]; ok["cycle"] &= (len(atteint(S[0], R)) == len(S)) == (e[1] in atteint(e[0], R))
for n, k in ok.items(): dit(bool(k), f"résultat « {n} » sur des graphes au hasard")
# exercices
C = "PQ PS QS ST TU".split(); dit([degres(C)[x] for x in "PQSTU"] == [2, 2, 3, 2, 1] and [e for e in C if len(atteint("P", [f for f in C if f != e])) < 5] == ["ST", "TU"], "ex 1"); dit(7 * 4 / 2 == 14 and 21 % 2, "ex 2"); B = "12 25 51 34 46 67 73 68".split(); dit(sorted(atteint("1", B)) == ["1", "2", "5"] and sorted(atteint("3", B)) == list("34678"), "ex 3")
m = "12 23 34 41 13 24 53 54".split(); s = "123143542"; dit([degres(m)[x] for x in "12345"] == [3, 3, 4, 4, 2] and sorted("".join(sorted(p)) for p in zip(s, s[1:])) == sorted("".join(sorted(e)) for e in m), "ex 4")
def fin(x): return 53 + postier(T="".join(sorted(set("ABDE") ^ ({"R"} ^ {x}))))[0][0]
dit(D["B", "E"][0] == 3 and [k for k, _ in postier(T="ABER")] == [12, 13, 13] and {x: fin(x) for x in "ABCDEH"} == dict(A=70, B=68, C=70, D=65, E=65, H=67), "ex 5"); N = {**LONG, "DE": 4}; dit(impairs(N) == "AB" and court(N, "R") == 61, "ex 6")
W = [f"{a}{b}" for a, b in combinations("abcdefghi", 2) if (abs(ord(a) - ord(b)) == 3 or (ord(b) - ord(a) == 1 and (ord(a) - 97) % 3 < 2))]; Z = {}
XYZ = "RABCDEHXY"; G = {"".join(XYZ["abcdefghi".index(x)] for x in e): 1 for e in W}; LIEUX_ = LIEUX; dit(len(W) == 12 and sorted(degres(W).values()) == [2] * 4 + [3] * 4 + [4] and court(G, "R") == 16, "ex 8"); dit(10000 ** 2 == 10 ** 8 and 2 * 15000 / 10000 == 3, "ex 9")
M2 = [[sum(M[i][k] * M[k][j] for k in range(7)) for j in range(7)] for i in range(7)]; I = LIEUX.index; dit(M2[I("C")][I("H")] == 2 and M2[I("A")][I("E")] == 1 and [M2[i][i] for i in range(7)] == [d[x] for x in LIEUX], "ex 11"); js = (V.parents[1] / "commun/essai-tour.js").read_text(encoding="utf8"); dit(all(f"{e}: {w}" in js for e, w in LONG.items()), "données de l'essai interactif"); bilan()
