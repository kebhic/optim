"""Rejoue les codes du chapitre 4 et recalcule ses nombres.   python volumes/GRA/code/controler_04.py"""
import random, re, sys
from itertools import permutations
from pathlib import Path
from rejeu import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_04 import *
rejouer("04-flot.qmd"); lire = lambda f: (V / f).read_text(encoding="utf8"); q = lire("chapitres/04-flot.qmd"); en = lire("exercices/_04-enonces.qmd"); K = coupes(); val = lambda S, C=CAP: sum(c for e, c in C.items() if e[0] in S and e[1] not in S)
def ok_flot(f, C=CAP, s="R", h="H"):
    """Vrai si f est un flot ; donne aussi sa valeur."""
    V_ = {x for e in C for x in e} - {s, h}; b = lambda x: sum(v for e, v in f.items() if e[1] == x) - sum(v for e, v in f.items() if e[0] == x); return all(0 <= f[e] <= C[e] for e in C) and all(b(x) == 0 for x in V_), b(h)
s = lire("exercices/04-enonces.qmd"); dit(dict(zip(re.search(r"^\| Tuyau \| (RA.*) \|$", s, re.M)[1].split(" | "), map(int, re.search(r"^\| Capacité \| (.*) \|$", s, re.M)[1].split(" | ")))) == CAP, "capacités du rappel")
dit(ok_flot(F7) == (True, 7) and ok_flot(F10) == (True, 10) and flot_max()[0] == 10, "flots de 7 et de 10"); dit([(a, int(b), int(c)) for a, b, c in re.findall(r"^\| ([A-Z]{2}) \| (\d) \| \**(\d)\** \|$", q, re.M)] == [(e, F7[e], F10[e]) for e in ("RB", "BC", "AC", "AD", "DH")] and all(F7[e] == F10[e] for e in CAP if e not in ("RB", "BC", "AC", "AD", "DH")), "tableau avant, après")
dit([e for e in CAP if F7[e] == CAP[e]] == ["RA", "CD", "EH"] and [e for e in CAP if F10[e] == CAP[e]] == ["RA", "BC", "AD", "CD", "EH"], "tuyaux pleins"); T = [(a.replace(", ", ""), int(b), int(d)) for a, b, c, d in re.findall(r"^\| (R(?:, [A-Z])+) \| (\d) \| ([^|]*) \| (\d+) \|$", q, re.M)]; dit(T == [("RACDH", 5, 5), ("RBEH", 2, 7), ("RBCADH", 3, 10)], "étapes")
f = dict.fromkeys(CAP, 0)
for t, m, _ in T: r = {a + b: CAP[a + b] - f[a + b] if a + b in CAP else f[b + a] for a, b in zip(t, t[1:])}; dit(min(r.values()) == m, f"reste de {t} : {m}, limité par {[e for e in r if r[e] == m]}"); g = suivre([(t, m)]); f = {e: f[e] + g[e] for e in CAP}
dit(f == F10, "les étapes donnent le flot de 10"); C4 = [(a.replace(", ", ""), b.split(", "), int(c)) for a, b, c in re.findall(r"^\| (R(?:, [A-Z])*) \| ((?:[A-Z]{2}(?:, )?)+) \| \**(\d+)\** \|$", q, re.M)]; dit(len(C4) == 4 and all(val(S) == c and [e for e in CAP if e[0] in S and e[1] not in S] == A for S, A, c in C4), "tableau des coupes"); dit(len(K) == 32 and [k for k, _ in K[:3]] == [10, 10, 11] and {S for _, S in K[:2]} == {"RBE", "RABCE"} and flot_max()[2] == set("RBE"), "32 coupes, deux de 10")
u = {e: flot_max({**CAP, e: c + 50})[0] for e, c in CAP.items()}; dit(u == {e: 14 if e == "EH" else 10 for e in CAP}, "seul EH aide"); dit(re.search(r"^\| Flot maximal \| (10 .*) \|$", q, re.M)[1].replace("*", "").split(" | ") == [str(flot_max({**CAP, "EH": c})[0]) for c in range(2, 8)], "tableau de EH")
P = {e: flot_max({**CAP, e: 0})[0] for e in CAP}; Z = {}
for a, b, c in re.findall(r"^\| ([A-Z]{2}(?:(?:, | ou )[A-Z]{2})*) \| \**(\d+)\** \| (\d) \|$", q, re.M):
    if int(b) + int(c) == 10 and "|" not in a: Z.update({e: int(b) for e in re.findall(r"[A-Z]{2}", a)})
dit({e: Z[e] for e in CAP} == P, "tableau des pannes"); ok = dict(egalite=1, faible=1, entier=1, utile=1, union=1, inutile=1); vus = 0
for g in range(300):
    r = random.Random(g); S = "RABCD"[:r.randint(3, 5)] + "H"; C = {a + b: r.randint(1, 7) for a, b in permutations(S, 2) if r.random() < .5 and a != "H" and b != "R"}
    C = {e: c for e, c in C.items() if e[::-1] not in C or e < e[::-1]}
    if not any(e[0] == "R" for e in C) or not any(e[1] == "H" for e in C): continue
    vus += 1; v, f, M, _ = flot_max(C); k = coupes(C); m = k[0][0]; mini = [set(S_) for c, S_ in k if c == m]; ok["egalite"] &= v == m and ok_flot(f, C) == (True, v); ok["faible"] &= all(v <= c for c, _ in k); ok["entier"] &= all(isinstance(x, int) for x in f.values()); ok["union"] &= all(A & B in mini and A | B in mini for A in mini for B in mini)
    for e in C: tous = all(e[0] in A and e[1] not in A for A in mini); w = flot_max({**C, e: C[e] + 1})[0]; ok["utile" if tous else "inutile"] &= w == v + tous
for n, x in ok.items(): dit(bool(x), f"résultat « {n} » sur {vus} réseaux au hasard")
# exercices
N = dict(PQ=5, PS=4, QS=2, QT=3, ST=6); dit(re.search(r"^\| Capacité \| (5 .*) \|$", en, re.M)[1].split(" | ") == [str(c) for c in N.values()], "ex 1 : données"); F = dict(PQ=4, PS=3, QS=1, QT=3, ST=4); dit(ok_flot(F, N, "P", "T") == (True, 7) and [e for e in N if F[e] == N[e]] == ["QT"], "ex 1"); dit(flot_max(N, "P", "T")[0] == 9 == val("P", N), "ex 2"); dit([val(S) for S in ("RA", "RB", "RC")] == [19, 14, 23], "ex 3")
W = dict(RA=5, RB=4, AC=3, AD=2, BC=2, BE=2, CD=4, CE=1, DH=6, EH=2); bil = {x: sum(v for e, v in W.items() if e[1] == x) - sum(v for e, v in W.items() if e[0] == x) for x in "ABCDE"}; dit(bil == dict(A=0, B=0, C=0, D=0, E=1) and ok_flot({**W, "CE": 0, "CD": 5, "DH": 7}) == (True, 9), "ex 4")
dem = dict(A=1, B=2, C=1, D=1, E=2); X = lambda h: {**CAP, **{x + "T": d for x, d in dem.items()}, "HT": h}; dit([flot_max(X(h), "R", "T")[0] for h in (0, 7, 8, 12)] == [7, 14, 14, 14], "ex 5 : maximum"); G = dict(RA=5, RB=9, AC=1, AD=3, BC=3, BE=4, CD=3, CE=0, DH=5, EH=2); dit(ok_flot({**G, **{x + "T": d for x, d in dem.items()}, "HT": 7}, X(7), "R", "T") == (True, 14), "ex 5 : flot")
Y = lambda k: {**{(e[0] + "X" if e[1] == "C" else "Y" + e[1] if e[0] == "C" else e): c for e, c in CAP.items()}, "XY": k}; dit([flot_max(Y(k))[0] for k in range(8)] == [5, 6, 7, 8, 9, 10, 10, 10], "ex 6"); dit(flot_max({**CAP, "RA": 6, "CD": 6})[0] == 11 == flot_max({**CAP, "RA": 99, "CD": 99})[0] and {(a, b) for a in CAP for b in CAP if a < b and "EH" not in (a, b) and flot_max({**CAP, a: CAP[a] + 1, b: CAP[b] + 1})[0] == 11} == {("CD", "RA"), ("AD", "RA"), ("BC", "CD"), ("AD", "BC")}, "ex 7"); dit(flot_max(dict.fromkeys(CAP, 1))[0] == 2, "ex 8")
dit(sorted(c for c, _ in coupes(N, "P", "T")) == [9, 9, 9, 11] and all(flot_max({**N, e: 50}, "P", "T")[0] == 9 for e in N) and flot_max({**N, "PS": 5, "QT": 4}, "P", "T")[0] == 10 and 450 / 90 == 5 and 450 / 100 == 4.5, "ex 9"); B = dict(PQ=1000, PS=1000, QS=1, QT=1000, ST=1000); v, _, _, t = flot_max(B, "P", "T"); dit(v == 2000 and len(t) == 2, "ex 12"); f = dict.fromkeys(B, 0); n = 0
while f["PQ"] < 1000 or f["PS"] < 1000: g = suivre([(("PQST", "PSQT")[n % 2], 1)], B); f = {e: f[e] + g[e] for e in B}; n += 1; assert all(0 <= f[e] <= B[e] for e in B)
dit(n == 2000, "ex 12 : 2 000 étapes"); js = (V.parents[1] / "commun/essai-flot.js").read_text(encoding="utf8"); dit(all(f"{e}: {c}" in js for e, c in CAP.items()), "données de l'essai interactif"); bilan()
