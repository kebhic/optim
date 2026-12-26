"""Rejoue les codes du chapitre 5 et recalcule ses nombres.   python volumes/PRJ/code/controler_05.py"""
import random, re, sys
from pathlib import Path
from scipy.optimize import linprog
from rejeu import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_05 import *
rejouer("05-accelerer.qmd"); q = (V / "chapitres/05-accelerer.qmd").read_text(encoding="utf8"); X = list(AVANT); lon = lambda c, d=DUREE: sum(d[x] for x in c)
def fin(y, d=DUREE, av=AVANT): return tot(av, court(d, y))[1]
def exact(F, av=AVANT, d=DUREE, g=GAIN, c=PRIX):
    """Moindre prix pour finir à F, par programmation linéaire (semaines fractionnaires permises)."""
    X = list(av); n = len(X); A, b = [], []
    for x in X:
        for p in av[x]: r = [0] * (2 * n); r[X.index(p)] = 1; r[X.index(x)] = -1; r[n + X.index(p)] = -1; A.append(r); b.append(-d[p])
        r = [0] * (2 * n); r[X.index(x)] = 1; r[n + X.index(x)] = -1; A.append(r); b.append(F - d[x])
    return round(linprog([0] * n + [c[x] for x in X], A, b, bounds=[(0, None)] * n + [(0, g[x]) for x in X]).fun, 4)
E = pas(); Mx = meilleur(); LET = " et ".join
dit(re.findall(r"^\| ([A-J]) \| [^|]* \| (\d+) \| (\d+) \| (\d* ?)\|$", q, re.M) == [(x, str(DUREE[x]), str(GAIN[x]), f"{PRIX[x]} " if GAIN[x] else "") for x in X], "tableau des prix")
dit(re.findall(r"^\| (\d+) \| ([A-J][A-J et]*) \| (\d+) \| (\d+) \|$", q, re.M) == [(str(D), LET(s), str(k), str(T)) for D, s, k, T in E[1:]], "tableau des étapes")
dit({D: T for D, _, _, T in E} == {D: k for D, (k, _) in Mx.items()} == {D: exact(D) for D in range(13, 19)}, "la méthode donne le meilleur prix : essai complet et programme linéaire")
dit(all(fin({"C": 2 + ("C" in s), **{x: 1 for x in s if x != "C"}}) == 15 and sum(PRIX[x] for x in s) == k for s, k in (("CG", 45), ("A", 50), ("CF", 50), ("HG", 55), ("HF", 60))) and fin({"C": 3}) == 16 and fin({"D": 1}) == 18, "ensembles à 16 semaines")
dit(jour(15) == "18 avril" and fin(GAIN) == 13 and sum(GAIN[x] * PRIX[x] for x in X) == 266 and lon("ABCHJ", court(DUREE, GAIN)) == 13, "date, durée minimale et 266"); n = 1
for x in X: n *= GAIN[x] + 1
dit(n == 1152 and 2 ** 40 > 10 ** 12, "1 152 combinaisons"); dit({k: v[0] for k, v in meilleur(P5, D5, G5, C5).items()} == {10: 0, 9: 10, 8: 40} and pas(P5, D5, G5, C5)[-1][3] == 50 and {c: lon(c, D5) for c in chemins(P5)} == dict(PMS=10, PR=9, QS=9), "petit exemple")
ok = [True] * 4
for g in range(150):
    r = random.Random(g); N = "PQRST"[:r.randint(2, 5)]; av = {x: "".join(p for p in N[:i] if r.random() < .5) for i, x in enumerate(N)}; d = {x: r.randint(2, 6) for x in N}; ga = {x: r.randint(0, 2) for x in N}; pr = {x: r.randint(1, 9) for x in N}
    D = tot(av, d)[1]; C = [c for c in chemins(av) if lon(c, d) == D]
    for s in product((0, 1), repeat=len(N)): S = [x for x, k in zip(N, s) if k]; ok[0] &= (tot(av, court(d, dict.fromkeys(S, 1)))[1] < D) == all(set(c) & set(S) for c in C)
    m = meilleur(av, d, ga, pr); e = pas(av, d, ga, pr); ok[1] &= min(m) == tot(av, court(d, ga))[1] == e[-1][0]; ok[3] &= all(T >= min(v[0] for k, v in m.items() if k <= F) for F, _, _, T in e)
    if len(e) > 1: ok[2] &= e[1][2] == min(v[0] for k, v in m.items() if k <= D - 1)
for v, s in zip(ok, ("gagner une semaine", "durée minimale", "première semaine", "la méthode ne bat jamais le meilleur prix")): dit(v, f"résultat « {s} » sur 150 réseaux au hasard")
# exercices
av, d = dict(V="", E="V", P="E", S="P", C="", L="C", I="SL"), dict(V=1, E=2, P=3, S=2, C=1, L=6, I=1); dit((lon("VEPSI", d), lon("CLI", d)) == (9, 8) and meilleur(av, d, dict(V=0, E=1, P=1, S=1, C=0, L=2, I=0), dict(V=0, E=10, P=8, S=6, C=0, L=5, I=0))[8] == (6, {"S": 1}), "ex 1")
av, d = dict(P="", Q="P", R="Q", S="R", U="P", T="SU"), dict(P=1, Q=2, R=3, S=1, U=4, T=1); m = meilleur(av, d, dict(P=0, Q=1, R=2, S=0, U=1, T=0), dict(P=0, Q=12, R=9, S=0, U=7, T=0)); dit([m[k][0] for k in (8, 7, 6, 5)] == [0, 9, 18, 37], "ex 2")
dit([fin({**{"C": 2 + ("C" in s)}, **{x: 1 for x in s if x != "C"}}) < 16 for s in ("C", "A", "FG", "CF", "DEI")] == [False, True, False, True, False], "ex 3"); dit(Mx[15][0] <= 120 < Mx[14][0] <= 160 < Mx[13][0] and Mx[15][0] / 3 == 35, "ex 4")
pg = {**PRIX, "G": 25}; dit([k[0] for k in meilleur(prix=pg).values()] == [0, 30, 60, 110, 160, 220] == [e[3] for e in pas(prix=pg)], "ex 5")
a = (P5, dict(P=5, Q=9, M=6, R=9, S=5), dict(P=2, Q=0, M=3, R=0, S=2), dict(P=14, Q=0, M=9, R=0, S=12)); dit([e[3] for e in pas(*a)] == [0, 9, 18, 44, 70] and [v[0] for v in meilleur(*a).values()] == [0, 9, 18, 35, 52] and meilleur(*a)[12][1] == {"P": 2, "S": 2}, "ex 6")
z = court(DUREE, GAIN); dit([lon(c, z) for c in ("ABCHJ", "ABFGJ", "ADEHJ", "ABI")] == [13, 12, 9, 9] and fin({**GAIN, "F": 1, "D": 0, "E": 0, "I": 0}) == 13 and 266 - 51 == Mx[13][0], "ex 7")
o = lambda p: max((p * (18 - k) - v[0], k) for k, v in Mx.items()); dit([o(p) for p in (40, 48, 55)] == [(20, 16), (39, 15), (65, 14)], "ex 8")
def bloc(f):
    R = {}
    for y in product(*[range(GAIN[x] + 1) for x in X]): y = dict(zip(X, y)); F = fin(y); k = sum(PRIX[x] * y[x] for x in X if x != "C") + (min(30 * y["C"], f) if y["C"] else 0); R[F] = min(R.get(F, 1e9), k)
    return [R[k] for k in (17, 16, 15, 14)]
dit(bloc(80) == [30, 60, 95, 145] and bloc(65) == [30, 60, 80, 130], "ex 9"); dit((exact(16.5), exact(15.5)) == (45, 82.5), "ex 10"); dit(min(50 + 60, 90 + 15) == Mx[15][0] == 105, "ex 11")
dit(all((lambda M, e: M[8][0] == 2 * p and e[-1][3] == (m + 2 * p if m < p else 2 * p))(meilleur(P5, D5, G5, dict(P=p, Q=0, M=m, R=0, S=p)), pas(P5, D5, G5, dict(P=p, Q=0, M=m, R=0, S=p))) for p in range(2, 9) for m in range(1, 12) if m != p), "ex 12"); bilan()
