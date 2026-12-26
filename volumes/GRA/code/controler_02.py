"""Rejoue les codes du chapitre 2 et recalcule ses nombres.   python volumes/GRA/code/controler_02.py"""
import random, re, sys
from itertools import combinations
from pathlib import Path
from rejeu import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_02 import *
rejouer("02-arbre.qmd"); lire = lambda f: (V / f).read_text(encoding="utf8"); q = lire("chapitres/02-arbre.qmd"); D = distances(); A = arbres(); lig = lambda m: re.findall(m, q, re.M)
trie = lambda c: sorted("".join(sorted(e)) for e in c)
for f in ("exercices/02-enonces.qmd",):
    s = lire(f); dit(dict(zip(re.search(r"^\| Route \| (RA.*) \|$", s, re.M)[1].split(" | "), map(int, re.search(r"^\| km \| (.*) \|$", s, re.M)[1].split(" | ")))) == LONG, "les dix longueurs, " + f)
dit(len(list(combinations(LONG, 6))) == 210 and len(A) == 96 and [a[0] for a in A[:3]] == [20, 23, 23] and A[-1][0] == 44 and trie(A[0][1]) == trie(TUY), "210 choix, 96 arbres, un seul de 20 km")
s, o = 0, []
for e in TUY: s += LONG[e]; o.append((e, str(LONG[e]), str(s)))
T = lig(r"^\| ([A-Z]{2}) \| (\d+) \| on prend \| \**(\d+)\** \|$"); dit(T[:6] == o and len(T) == 12, "tableau de Kruskal"); dit(all(chaine(TUY, *e) for e in LONG if e not in TUY), "les quatre autres ferment un cycle")
Z = {"RH": 0, **LONG}; z = kruskal(Z); s, o = 0, []
for e in z: s += Z[e]; o.append((e, str(Z[e]), str(s)))
dit(T[6:] == o and s == 14, "deux réservoirs, règle de Kruskal"); deux = [km(c) for k in range(11) for c in combinations(LONG, k) if set(atteint("R", c)) | set(atteint("H", c)) == set(LIEUX)]; dit(min(deux) == 14, "deux réservoirs : 14 km, recherche complète")
dit([(a.replace(", ", ""), sorted(re.findall(r"([A-Z]{2}) (\d)", b)), c) for a, b, c in lig(r"^\| ([RA-EH](?:, [RA-EH])*) \| ([RA-EH]{2} \d.*?) \| ([A-Z]{2}) \|$")] == [(S, sorted((e, str(LONG[e])) for e in L), c) for S, L, c in prim()], "tableau de Prim")
dit([(e, int(k), c.replace(", ", ""), int(p)) for e, k, c, p in lig(r"^\| ([A-Z]{2}) \| (\d) \| ([A-Z](?:, [A-Z])+) \| (\d) \|$")] == [(e, LONG[e], c, pire(c)) for e, c in (("CE", "CBE"), ("AD", "ACD"), ("RA", "RBCA"), ("EH", "EBCDH"))] and all(chaine(TUY, c[0], c[-1]) == c for c in ("CBE", "ACD", "RBCA", "EBCDH")), "contrôle par les cycles")
dit([(a, int(b), c, int(d), int(e), int(f)) for a, b, c, d, e, f in lig(r"^\| ([A-Z]{2}) \((\d)\) \| ([A-Z]{2}) \((\d)\) \| (\d+) \| (\d) \|$")] == [(e, LONG[e], (n := next(x for x in arbres({k: w for k, w in LONG.items() if k != e})[0][1] if x not in TUY)), LONG[n], (m := arbres({k: w for k, w in LONG.items() if k != e})[0][0]), m - 20) for e in ("AC", "DH", "BC", "BE", "CD", "RB")], "routes perdues, par recherche complète")
dit(lg(chaine(TUY, "E", "H")) == 13 and LONG["EH"] == 9 and D["R", "H"][0] == 16 == lg(chaine(TUY, "R", "H")), "trajets"); x, p = "R", "R"
while x != "H": x = min((y for y in voisins()[x] if y not in p), key=lambda y: lg(x + y)); p += x
dit(p == "RBCADH" and lg(p) == 20, "règle gloutonne de R à H : 20 km")
sur = sorted((km(c), len(c)) for k in range(6, 11) for c in combinations(LONG, k) if len(atteint("R", c)) == 7 and all(len(atteint("R", [f for f in c if f != e])) == 7 for e in c)); dit(sur[0] == (35, 7) and sur[1][0] > 35 and lg(BOUCLE) == 35 and 2 ** 10 == 1024 and 15 / 20 == .75, "réseau solide : 35 km, recherche complète")
ok = dict(arbre=1, kruskal=1, prim=1, controle=1, coupe=1, unique=1, plus_longue=1, enlever=1); vus = 0
def enlever(L):
    R = list(L); n = len({x for e in L for x in e})
    for e in sorted(L, key=L.get, reverse=True):
        r = [f for f in R if f != e]
        if len(atteint(next(iter(L))[0], r)) == n: R = r
    return R
for g in range(300):
    r = random.Random(g); S = LIEUX[:r.randint(3, 6)]; L = {a + b: r.randint(1, 6) for a, b in combinations(S, 2) if r.random() < .7}
    if len({x for e in L for x in e}) < len(S) or len(atteint(S[0], L)) < len(S): continue
    vus += 1; B = arbres(L); m = B[0][0]; mini = [set(c) for k, c in B if k == m]; ok["kruskal"] &= km(kruskal(L), L) == m; ok["prim"] &= sum(L[c] for *_, c in prim(L, S[0])) == m; ok["enlever"] &= set(enlever(L)) in mini
    bon = lambda c, st=0: all(L[f] >= pire(chaine(c, *f), L) + st for f in L if f not in c); ok["controle"] &= all(bon(c) == (k == m) for k, c in B); ok["unique"] &= all(len(mini) == 1 for k, c in B if bon(c, 1)); ok["plus_longue"] &= all(max(L[e] for e in c) >= max(L[e] for e in B[0][1]) for _, c in B)
    cyc = any(e[1] in atteint(e[0], [f for f in L if f != e]) for e in L); ok["arbre"] &= (not cyc) == (len(L) == len(S) - 1); C = r.choice(mini); F = r.sample(sorted(C), r.randint(0, len(C) - 1)); G = set(atteint(r.choice(S), F)); tr = [e for e in L if (e[0] in G) != (e[1] in G)]
    if tr and not any((e[0] in G) != (e[1] in G) for e in F): e = min(tr, key=L.get); ok["coupe"] &= any({*F, e} <= c for c in mini)
for n, k in ok.items(): dit(bool(k), f"résultat « {n} » sur {vus} graphes au hasard")
# exercices
N = dict(PQ=40, PS=20, QS=10, QT=50, ST=80, SU=70, TU=30); e = lire("exercices/_02-enonces.qmd"); dit(re.search(r"^\| Mètres \| (.*) \|$", e, re.M)[1].split(" | ") == [str(w) for w in N.values()], "ex 2 : données")
dit([len(atteint("P", c.split())) for c in ("PQ QS ST TU", "PQ PS QS TU", "PQ PS PT PU QS")] == [5, 3, 5], "ex 1"); dit(kruskal(N) == ["QS", "PS", "TU", "QT"] and km(kruskal(N), N) == 110, "ex 2"); dit([c for *_, c in prim(N, "P")] == ["PS", "QS", "QT", "TU"] and [c for *_, c in prim(N, "U")] == ["TU", "QT", "QS", "PS"] and [(chaine(kruskal(N), *f), pire(chaine(kruskal(N), *f), N)) for f in ("PQ", "SU", "ST")] == [("PSQ", 20), ("SQTU", 50), ("SQT", 50)], "ex 3")
K = lambda **k: kruskal({**LONG, **k}); t = lambda **k: km(K(**k), {**LONG, **k}); dit(trie(K(DE=4)) == trie("AC DH BC BE DE RB".split()) and t(DE=4) == 19 and t(DE=5) == t(DE=6) == 20 and chaine(TUY, "D", "E") == "DCBE", "ex 5"); dit([t(BC=x) for x in (6, 7, 8, 10)] == [23, 24, 24, 24] and "CE" in K(BC=10) and [t(AD=x) for x in (4, 5, 6)] == [19, 20, 20], "ex 6"); dit(K(RA=0) == ["RA", "AC", "DH", "BC", "BE", "CD"] and t(RA=0) == 14, "ex 7")
M = [1, 2, 4, 10, 11, 18]; W = {a + b: abs(x - y) for (a, x), (b, y) in combinations(zip("abcdef", M), 2)}; dit(sorted(kruskal(W)) == ["ab", "bc", "cd", "de", "ef"] and km(kruskal(W), W) == 17, "ex 8"); I = {e: 10 - w for e, w in LONG.items()}; g = kruskal(I); dit(g == ["RA", "EH", "AD", "CE", "RB", "CD"] and km(g) == 44, "ex 9"); dit(max(LONG[e] for e in TUY) == 6 and trie(enlever(LONG)) == trie(TUY), "ex 10 à 12")
js = (V.parents[1] / "commun/essai-tuyaux.js").read_text(encoding="utf8"); dit(all(f"{e}: {w}" in js for e, w in LONG.items()), "données de l'essai interactif"); bilan()
