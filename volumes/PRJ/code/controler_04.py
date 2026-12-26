"""Rejoue les codes du chapitre 4 et recalcule ses nombres.   python volumes/PRJ/code/controler_04.py"""
import re, sys
from fractions import Fraction as Q
from pathlib import Path
from rejeu import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_04 import *
rejouer("04-pert.qmd"); q = (V / "chapitres/04-pert.qmd").read_text(encoding="utf8"); X = list(AVANT); mu, v = moy(), var(); TR = ["ABCHJ", "ABFGJ", "ADEHJ", "ABI"]
P = lambda x, m, s: phi((x - m) / s); pour = lambda g: tot(d={x: g(x) for x in X})[1]; num = lambda s: float(s.replace(",", "."))
dit(all(TROIS[x][1] == DUREE[x] for x in X) and re.findall(r"^\| ([A-J]) \| [^|]* \| (\d+) \| (\d+) \| (\d+) \|$", q, re.M) == [(x, *map(str, TROIS[x])) for x in X], "tableau des trois durées")
dit((pour(lambda x: TROIS[x][0]), pour(lambda x: TROIS[x][2]), pour(lambda x: mu[x])) == (14, 28, 19), "14, 28 et 19 semaines")
dit([num(s) for s in re.search(r"^\| \$\\mu\$ \|(.*)\|$", q, re.M)[1].split("|")] == [mu[x] for x in X] and [num(s) for s in re.search(r"^\| \$36\\,\\sigma\^2\$ \|(.*)\|$", q, re.M)[1].split("|")] == [round(36 * v[x]) for x in X], "moyennes et variances")
dit([tuple(map(num, r)) for r in re.findall(r"^\| [A-J, ]+ \| (\d+) \| ([\d,]+) \| ([\d,]+) \|$", q, re.M)] == [(sum(DUREE[x] for x in c), chemin(c)[0], round(chemin(c)[1], 2)) for c in TR], "tableau des chemins")
Z = list(map(num, "0|0,25|0,5|0,75|1|1,28|1,5|1,64|2".split("|"))); dit([round(100 * phi(z)) for z in Z] == [50, 60, 69, 77, 84, 90, 93, 95, 98] and all(f"{str(z).rstrip('0').rstrip('.').replace('.', ',') or 0} | {round(100 * phi(z))} |" in q for z in Z), "table de la loi normale")
s = chemin("ABCHJ")[1]; dit([round(100 * P(x, 19, s)) for x in (18, 20, 21)] == [22, 78, 94] and round(19 + 1.28 * s, 1) == 20.6, "chances selon PERT")
for l in re.findall(r"^\| [123] \|(( \d+ \|){7})$", q, re.M): a, b, c, f, tr, eq, pr = map(int, re.findall(r"\d+", l[0])); g, h, j = 3, 2, 1; dit((a + b + c + h + j, a + b + f + g + j, max(tr, eq)) == (tr, eq, pr), f"tirage : {pr}")
L = tirer(2_000_000, graine=7); D = np.max(list(L.values()), 0); I = {c: (L[c] >= D - 1e-9).mean() for c in L}; dit(round(D.mean(), 1) == 19.1 and [round(100 * (D <= x).mean()) for x in (18, 20, 21)] == [21, 76, 92] and round(np.quantile(D, .9), 1) == 20.8 and round(100 * I["ABCHJ"]) in (88, 89) and round(100 * I["ABFGJ"]) == 11, "simulation, autre tirage")
dit(all(abs(L[c].mean() - chemin(c)[0]) < .01 and D.mean() >= L[c].mean() and all((D <= x).mean() <= (L[c] <= x).mean() for x in range(14, 26)) for c in L), "théorème de l'optimisme sur la simulation")
r = np.random.default_rng(3); ok = True
for k in range(40):
    A = {x: "".join(p for p in "abcdef"[:i] if r.random() < .4) for i, x in enumerate("abcdef")}; g = {}
    for x in A: u = np.sort(r.integers(1, 12, 3)); g[x] = tuple(map(int, u))
    M = tirer(4000, g, k, A); E = np.max(list(M.values()), 0); ok &= all(E.mean() >= w.mean() - 1e-9 and all((E <= y).mean() <= (w <= y).mean() for y in range(5, 60, 5)) for w in M.values())
dit(bool(ok), "théorème sur 40 réseaux au hasard")
js = (V.parents[1] / "commun/essai-promesse.js").read_text(encoding="utf8"); B = list(map(int, re.search(r"B = \[([^\]]*)\]", js)[1].split(","))); dit(all(abs(sum(B[:4 * (x - 14)]) / sum(B) - (D <= x).mean()) < .003 for x in range(15, 25)), "données de l'essai interactif")
# exercices
g = dict(P=(4, 6, 14), Q=(2, 5, 8), R=(3, 3, 3)); dit((chemin("PQR", g)[0], round(chemin("PQR", g)[1], 2)) == (15, 1.94) and round(sum(var(g)[x] ** .5 for x in g), 2) == 2.67, "ex 1")
m, e = chemin("ABFGJ"); dit((m, round(e, 2), round(100 * P(18, m, e)), round(100 * P(20, m, e))) == (17, 1.47, 75, 98), "ex 2"); dit((round(100 * P(32, 30, 2)), round(100 * P(28, 30, 2)), round(100 * P(33.3, 30, 2))) == (84, 16, 95), "ex 3")
g = dict(P=(1, 1, 1), Q=(1, 2, 3), R=(2, 3, 10), S=(1, 1, 1), U=(3, 4, 5), T=(1, 1, 1)); m, e = chemin("PQRST", g); dit((m, round(e, 2), chemin("PUT", g)[0], round(100 * P(8, m, e))) == (9, 1.37, 6, 23), "ex 4")
g = dict(V=(1, 1, 1), E=(1, 2, 3), P=(2, 3, 4), S=(1, 2, 3), C=(1, 1, 1), L=(4, 6, 14), I=(1, 1, 1)); a, b = chemin("VEPSI", g), chemin("CLI", g); dit((a[0], round(a[1], 2), b[0], round(b[1], 2)) == (9, .58, 9, 1.67) and (round(100 * P(10, *a)), round(100 * P(10, *b)), round(100 * P(10, *a) * P(10, *b))) == (96, 73, 70), "ex 5")
o = []
for c in ({"B": (3, 4, 5)}, {"H": (1, 1, 1)}, {"E": (4, 6, 7)}): h = {**TROIS, **c}; m, e = chemin("ABCHJ", h); o.append((m, round(e, 2), round((20 - m) / e, 2), round(100 * P(20, m, e)), round(100 * (np.max(list(tirer(1_000_000, h).values()), 0) <= 20).mean())))
dit(o == [(18.5, 1.01, 1.48, 93, 90), (18, 1.22, 1.63, 95, 90), (19, 1.27, .79, 78, 76)], "ex 6")
p = [round(100 * (1 - P(x, 19, s)), 1) for x in (20, 21, 22)]; dit(p == [21.5, 5.8, .9] and [round(k * u / 100 + 15 * i, 1) for k in (100, 80) for i, u in enumerate(p)] == [21.5, 20.8, 30.9, 17.2, 19.6, 30.7], "ex 7")
from itertools import product; dit(all(sum(Q(max(w)) for w in product((4, 8), repeat=n)) / 2 ** n == 8 - Q(4, 2 ** n) for n in range(1, 8)), "ex 8")
dit(round(3 ** .5, 2) == 1.73 and round(100 * phi(1 / 3 ** .5)) == 72 and 4 + 100 + 4 == 108, "ex 9"); f, h = formes(3, 4, 8); dit((round(f, 1), round(h, 1), round(f * h / 7, 2), round(25 / 36 * f * h / 7, 2)) == (1.8, 4.2, 1.08, .75) and formes(1, 2, 3) == (3, 3) and formes(1, 1, 2) == (1, 5) and abs(L["ABCHJ"].var() - sum(var()[x] * formes(*TROIS[x])[0] * formes(*TROIS[x])[1] / 7 for x in "ABCH")) < .01, "ex 10")
u = [1 - P(20, *chemin(c)) for c in TR]; dit((round(100 * (1 - max(u)), 1), round(100 * (1 - sum(u)), 1)) == (78.5, 76.4) and max(u[2:]) < 1e-4 and 1 - sum((L[c] > 20).mean() for c in L) <= (D <= 20).mean() <= min((L[c] <= 20).mean() for c in L), "ex 11")
h = {**TROIS, "F": (3, 5, 20)}; m, e = chemin("ABFGJ", h); dit((round(m, 2), round(e, 2), round(100 * P(20, m, e)), round((e * 19 - s * m) / (e - s), 1)) == (18.67, 2.97, 67, 19.2), "ex 12"); bilan()
