"""Rejoue les codes du chapitre 5 et recalcule ses nombres.   python volumes/GRA/code/controler_05.py"""
import random, re, sys
from itertools import product
from math import inf, isclose
from pathlib import Path
from rejeu import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_05 import *
rejouer("05-cout.qmd"); lire = lambda f: (V / f).read_text(encoding="utf8"); q = lire("chapitres/05-cout.qmd"); en = lire("exercices/_05-enonces.qmd"); s = lire("exercices/05-enonces.qmd")
def ok_flot(f, C=CAP5, s="R", h="H"):
    b = lambda x: sum(v for e, v in f.items() if e[1] == x) - sum(v for e, v in f.items() if e[0] == x); return all(0 <= f[e] <= C[e] for e in C) and all(b(x) == 0 for x in {x for e in C for x in e} - {s, h}) and b(h)
def tous(C, v):
    """Tous les flots entiers de valeur v, sur le plan des dix tuyaux."""
    for ra, ad, bc, ce in product(*(range(C[e] + 1) for e in ("RA", "AD", "BC", "CE"))):
        f = dict(RA=ra, RB=v - ra, AC=ra - ad, BC=bc, AD=ad, BE=v - ra - bc, CD=ra - ad + bc - ce, CE=ce); f["DH"] = f["AD"] + f["CD"]; f["EH"] = f["BE"] + ce
        if all(0 <= f[e] <= C[e] for e in C): yield f
opt_ = lambda C=CAP5, v=10: min(map(cout, tous(C, v)), default=None); L = sorted(map(cout, tous(CAP5, 10)))
g = lambda a: [int(x) for x in re.search(rf"^\| {a} \| (\d.*) \|$", s, re.M)[1].split(" | ")]; dit(g("Capacité") == list(CAP5.values()) and g("Prix") == [PRIX[e] for e in CAP5], "rappel : capacités et prix")
dit(len(L) == 116 and L[0] == 172 < L[1] and L[-1] == 211 and cout(F5) == 172 and ok_flot(F5) == 10, "116 flots, un seul meilleur, de 172 à 211"); dit(sum(1 for _ in tous(CAP, 10)) == 1 and cout(F10) == 175, "chapitre 4 : un seul flot de 10, coût 175"); dit([PRIX[e] * F10[e] for e in F10 if F10[e]] == [45, 30, 2, 9, 24, 6, 25, 16, 18], "détail des 175")
T = [(a.replace(", ", ""), int(b), int(c), int(d)) for a, b, c, d in re.findall(r"^\| (R(?:, [A-Z])+) \| (\d+) \| (\d+) \| [^|]* \| \**(\d+)\** \|$", q, re.M)]; n = 0; Z = []
for t, p, m in E5: n += p * m; Z.append((t, p, m, n))
dit(T == Z, "tableau des trajets"); dit(all((moins_cher(v=v)[0], cout(moins_cher(v=v)[0]))[1] == opt_(v=v) for v in range(1, 15)) and moins_cher(v=15) is None, "méthode juste pour toutes les demandes de 1 à 14")
f, e = moins_cher(dict.fromkeys(PETIT, 1), PETIT, 2, "P", "T"); dit([(t, p) for t, p, _ in e] == [("PQST", 3), ("PSQT", 8)] and cout(f, PETIT) == 11 and f["QS"] == 0, "petit réseau : 3 + 8 = 11"); p = prix_lieux(F5); dit(p == dict(R=0, B=6, A=9, E=9, C=10, D=16, H=18) and re.search(r"^\| Prix \| (0 .*) \|$", q, re.M)[1].replace("*", "").split(" | ") == [str(p[x]) for x in "RBAECDH"], "prix des lieux")
r = {e: PRIX[e] + p[e[0]] - p[e[1]] for e in CAP5}; dit({e: v for e, v in r.items() if v < 0} == dict(BC=-1, CD=-1) and r["AD"] == 1 and r["EH"] == 0 and sum(v for v in (min(0, r[e]) * CAP5[e] for e in r)) + 180 == 172, "gains du marchand, limite de 172")
gain = lambda e, k: 172 - opt_({**CAP5, e: CAP5[e] + k}); dit({e: gain(e, 1) for e in CAP5} == {e: int(e in ("BC", "CD")) for e in CAP5} and [gain("BC", k) for k in range(5)] == [0, 1, 1, 1, 1] and [gain("CD", k) for k in range(6)] == [0, 1, 2, 3, 3, 3], "tuyau à agrandir"); m = [opt_(v=v) for v in range(1, 15)]; marg = [m[0]] + [b - a for a, b in zip(m, m[1:])]; dit(marg == [16] * 3 + [17] * 2 + [18] * 6 + [19] * 3, "coût marginal"); dit(isclose(min(sum(marg[:k]) + 17.5 * (10 - k) for k in range(11)), 169.5) and 82 + 5 * 17.5 == 169.5, "camion : 169,5")
ok = dict(circuits=1, successif=1, croissant=1, prix=1, limite=1, convexe=1); vus = 0
def negatif(f, C, K):
    d = dict.fromkeys({x for e in C for x in e}, 0); A = restes(f, C, K)
    for _ in d:
        for x, y, _, k in A: d[y] = min(d[y], d[x] + k)
    return any(d[x] + k < d[y] for x, y, _, k in A)
for z in range(300):
    r = random.Random(z); C = {e: r.randint(0, 3) for e in ("PQ", "PS", "QS", "QT", "ST")}; K = {e: r.randint(0, 6) for e in C}; F = {}
    for w in product(*(range(c + 1) for c in C.values())):
        f = dict(zip(C, w))
        if f["PQ"] == f["QS"] + f["QT"] and f["PS"] + f["QS"] == f["ST"]: F.setdefault(f["PQ"] + f["PS"], []).append(f)
    vus += 1; best = {v: min(cout(f, K) for f in l_) for v, l_ in F.items()}; ok["circuits"] &= all((cout(f, K) == best[v]) == (not negatif(f, C, K)) for v, l_ in F.items() for f in l_); ok["convexe"] &= all(2 * best[v] <= best[v - 1] + best[v + 1] for v in range(1, max(F)))
    for v in range(1, max(F) + 1): f, e = moins_cher(C, K, v, "P", "T"); P = [x[1] for x in e]; ok["successif"] &= cout(f, K) == best[v]; ok["croissant"] &= P == sorted(P); d = prix_lieux(f, C, K, "P", 999); ok["prix"] &= all(k >= d[y] - d[x] for x, y, _, k in restes(f, C, K)); ok["limite"] &= d["T"] > 900 or best[v] == v * d["T"] + sum(min(0, K[a] + d[a[0]] - d[a[1]]) * C[a] for a in C)
    ok["successif"] &= moins_cher(C, K, max(F) + 1, "P", "T") is None
for n, x in ok.items(): dit(bool(x), f"résultat « {n} » sur {vus} réseaux au hasard")
# exercices
C = dict(PQ=5, PS=4, QS=2, QT=3, ST=6); K = dict(PQ=2, PS=4, QS=1, QT=6, ST=3); h = lambda a: re.search(rf"^\| {a} \| (\d.*) \|$", en, re.M)[1].split(" | "); dit(h("Capacité") == [str(v) for v in C.values()] and h("Prix") == [str(v) for v in K.values()], "ex 1 : données"); W = dict(PQ=4, PS=3, QS=1, QT=3, ST=4); dit(cout(W, K) == 51 and ok_flot(W, C, "P", "T") == 7, "ex 1")
f, e = moins_cher(C, K, 7, "P", "T"); dit([(a, b, c) for a, b, c in e] == [("PQST", 6, 2), ("PST", 7, 4), ("PQT", 8, 1)] and cout(f, K) == 48 and f == dict(PQ=3, PS=4, QS=2, QT=1, ST=6) and cout(moins_cher(C, K, 9, "P", "T")[0], K) == 64 and moins_cher(C, K, 10, "P", "T") is None, "ex 2"); W2 = {**W, "QS": 2, "ST": 5, "QT": 2}
W3 = {"PQ": W2["PQ"] - 1, "PS": W2["PS"] + 1, "QS": W2["QS"], "QT": W2["QT"] - 1, "ST": W2["ST"] + 1}; dit(cout(W2, K) == 49 and W3 == f, "ex 3")
def regles(S): d = dict(P=0, Q=2, S=S, T=8); return all(k >= d[y] - d[x] for x, y, _, k in restes(f, C, K))
dit([regles(S) for S in (3, 4, 5, 6)] == [False, True, True, False], "ex 4"); dit(opt_(v=13) == 228 and 172 + 56 == 228 and round(228 / 13, 1) == 17.5 and moins_cher(v=13)[0]["AD"] == 2, "ex 5"); dit(min(sum(marg[:k]) + 16.5 * (10 - k) for k in range(11)) == 163.5, "ex 6")
S = {**CAP5, "AC": 0}; dit(opt_(S) == 175 == moins_cher(S)[1][0][1] * 3 + 6 * 18 + 19 and [(p, m) for _, p, m in moins_cher(S)[1]] == [(16, 3), (18, 6), (19, 1)] and lg("RBCEH") == 25, "ex 7"); dit(min((5 * a + 6 * b + 9 * c + a - 6 + a + b - 14, a, b, c) for a, b, c in product(range(11), repeat=3) if a >= 6 and a + b >= 14 and a + b + c == 26) == (174, 10, 10, 6), "ex 8"); dit([opt_({**CAP5, "CD": k}) for k in (5, 6, 7, 8, 9)] == [172, 171, 170, 169, 169] and moins_cher({**CAP5, "CD": 8})[0]["RA"] == 5, "ex 9"); dit(opt_(v=8) == 136 and opt_(v=12) == 209 and 345 / 2 == 172.5, "ex 11")
js = (V.parents[1] / "commun/essai-prix.js").read_text(encoding="utf8"); dit(all(f"{e}: {c}" in js.split("K = ")[0] and f"{e}: {PRIX[e]}" in js.split("K = ")[1] for e, c in CAP5.items()), "données de l'essai interactif"); bilan()
