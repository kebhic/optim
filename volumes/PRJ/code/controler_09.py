"""Rejoue les codes du chapitre 9 et recalcule ses nombres.   python volumes/PRJ/code/controler_09.py"""
import random, re, sys
from itertools import product
from pathlib import Path
from rejeu import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_09 import *
rejouer("09-portefeuille.qmd"); q = (V / "chapitres/09-portefeuille.qmd").read_text(encoding="utf8"); N = "SPTBMR"; val = lambda s: somme(s, VALEUR); cou = lambda s: somme(s, COUT); per = lambda s: somme(s, PERS)
dit(re.findall(r"^\| ([SPTBMR]) \| [^|]* \| (\d+) \| (\d+) \| (\S+) \|$", q, re.M) == [(i, str(COUT[i]), str(VALEUR[i]), dec(rapport(i), 2) if i != "T" else "1,48") for i in N] and round(rapport("T"), 3) == 1.475 and cou(N) == 180, "tableau des projets")
dit([(s, val(s)) for s in (remplir(100, rapport)[0], remplir(100, VALEUR.get)[0])] == [("RMTB", 133), ("PTR", 145)] and meilleurs() == (149, ["STM"]), "deux règles et meilleur choix"); dit(abs(limite(100) - 151.5) < 1e-9 and remplir(100, rapport, saute=False) == ("RMT", "S") and val("RMT") == 108, "limite et garantie")
T = tableau(); dit([list(map(int, m)) for m in re.findall(r"^\| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|$", q, re.M)] == [[10 * b] + [c[b] for c in T[1:]] for b in range(11)], "tableau des budgets"); dit(remonter(T)[0] == "STM", "relecture")
dit(meilleurs(ok=lambda s: "T" not in s or "R" in s) == (145, ["PTR"]) and meilleurs(ok=lambda s: "P" in s) == (145, ["PTR"]), "lien et promesse")
nom = dict(santé="S", piscine="P", théâtre="T", bibliothèque="B", marché="M", route="R"); L = re.findall(r"^\| (\d+)(?: ou plus)? \| ([a-zàâéè, ]+) \| (\d+) \|$", q, re.M); dit(len(L) == 5 and all(meilleurs(ok=lambda s: per(s) <= int(k)) == (int(v), ["".join(sorted((nom[x] for x in p.split(", ")), key=N.index))]) for k, p, v in L) and re.search(r"^\| Personnes \| (.*) \|$", q, re.M)[1].split(" | ") == [str(PERS[i]) for i in N], "équipe limitée")
G = re.findall(r"^\| (\d+) \| ([A-Z, ]+) \| (\d+) \| (\d*) ?\|$", q, re.M); M = {b: meilleurs(b) for b in range(0, 181, 10)}; dit(len(G) == 6 and all(M[int(b)] == (int(v), [p.replace(", ", "")]) and (not g or int(g) == int(v) - M[int(b) - 10][0]) for b, p, v, g in G), "valeur selon le budget"); D = [limite(b + 10) - limite(b) for b in range(0, 180, 10)]; dit(all(a >= b - 1e-9 for a, b in zip(D, D[1:])), "gains décroissants si l'on coupe")
ok = dict(tableau=1, relire=1, limite=1, garantie=1, coupe=1, exact=1)
for g in range(300):
    r = random.Random(g); X = "abcdefg"[:r.randint(2, 7)]; c = {i: r.randint(1, 9) for i in X}; v = {i: r.randint(1, 20) for i in X}; B = r.randint(max(c.values()), 30); m = meilleurs(B, c=c, v=v)[0]; t0 = tableau(B, 1, c, v); s = remonter(t0, B, 1, c)[0]; ok["tableau"] &= t0[-1][-1] == m; ok["relire"] &= somme(s, c) <= B and somme(s, v) == m; ok["limite"] &= m <= limite(B, c, v) + 1e-9
    a, p = remplir(B, lambda i: v[i] / c[i], c, v, False); ok["garantie"] &= 2 * max(somme(a, v), v.get(p, 0)) >= m; ok["exact"] &= (B > somme(a, c)) or somme(a, v) == m
    for _ in range(30):
        y = {i: r.random() for i in X}; z = sum(c[i] * y[i] for i in X); f = min(1, B / z); ok["coupe"] &= sum(v[i] * y[i] * f for i in X) <= limite(B, c, v) + 1e-9
for n, v in ok.items(): dit(bool(v), f"résultat « {n} » sur 300 cas au hasard")
# exercices
c, v = dict(A=30, B=20, C=10), dict(A=42, B=30, C=16); dit(meilleurs(40, c=c, v=v) == (58, ["AC"]) and remplir(40, lambda i: v[i] / c[i], c, v)[0] == "CB" and remplir(40, v.get, c, v)[0] == "AC" and abs(limite(40, c, v) - 60) < 1e-9, "ex 1")
cor = (V / "exercices/09-corriges.qmd").read_text(encoding="utf8"); t2 = tableau(6, 1, {1: 2, 2: 3, 3: 4}, {1: 3, 2: 4, 3: 6}); dit([list(map(int, m)) for m in re.findall(r"^\| (\d+) \| (\d+) \| (\d+) \| (\d+) \|$", cor, re.M)] == [[b] + [k[b] for k in t2[1:]] for b in range(7)], "ex 2")
c5 = {i: COUT[i] for i in "SPTBM"}; dit(remonter(T, 80)[0] == "PMR" and T[-1][8] == 118 and T[5][9] == 128 and remonter(tableau(c=c5), 90, c=c5)[0] == "PT" and (T[-1][6], T[-1][7]) == (91, 108), "ex 3"); dit(round(2 ** 30 / 1e7) == 107 and 201 * 30 == 6030 and 201 * 50 == 10050 and 2 ** 50 / 1e7 / 86400 / 365 > 3, "ex 4")
dit(M[110] == (166, ["STMR"]) and meilleurs(120, lambda s: "B" in s)[0] == 174 and M[120] == (177, ["PTMR"]), "ex 5"); un = lambda s: not {"S", "T"} <= set(s); au = lambda s: "B" in s or "M" in s; dit(meilleurs(ok=un) == (145, ["PTR"]) and meilleurs(ok=lambda s: un(s) and au(s)) == (143, ["PBMR"]) and meilleurs(ok=lambda s: un(s) and au(s) and "S" in s)[0] == 132 and meilleurs(ok=lambda s: un(s) and au(s) and "T" in s)[0] == 133, "ex 6")
dit([meilleurs(ok=lambda s: per(s) <= k)[0] for k in (8, 9, 10)] == [142, 144, 149], "ex 7"); dit((M[80][0], M[90][0], M[100][0], M[110][0]) == (118, 134, 149, 166), "ex 9"); dit([(b, M[b][0]) for b in range(10, 181, 10) if remplir(b, rapport, saute=False)[1] in ("",) and cou(remplir(b, rapport, saute=False)[0]) == b or cou(remplir(b, rapport, saute=False)[0]) == b] == [(10, 17), (30, 49), (70, 108), (110, 166), (160, 235), (180, 260)], "ex 10")
def deux(a, b): return max(sum(VALEUR[i] for i, y in zip(N, z) if y) for z in product((0, 1, 2), repeat=6) if all(sum(COUT[i] for i, y in zip(N, z) if y == k) <= h for k, h in ((1, a), (2, b))))
dit(deux(60, 40) == 149 and deux(50, 50) == 145 and [s for s in choix() if cou(s) <= 100 and val(s) > 145] == ["STM"], "ex 11"); n = dict(zip("abcde", (3, 5, 2, 4, 6))); dit(meilleurs(10, c=n, v=n)[0] == 10, "ex 12")
js = (V.parents[1] / "commun/essai-portefeuille.js").read_text(encoding="utf8"); num = lambda k: [int(x) for x in re.search(rf"{k} = \[([\d, ]+)\]", js)[1].split(",")]; dit(num("C") == list(COUT.values()) and num("V") == list(VALEUR.values()), "données de l'essai interactif"); bilan()
