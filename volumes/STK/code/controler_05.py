"""Rejoue les codes du chapitre 5 et recalcule ses nombres.   python volumes/STK/code/controler_05.py"""
from math import sqrt, log
from itertools import accumulate, product, combinations
import random, re
from rejeu import *
rejouer("05-classer-les-articles.qmd")
A = {"Ciment": (1200, 1500), "Fer à béton": (300, 3000), "Carrelage": (250, 1440), "Peinture": (90, 2500), "Briques": (5000, 20), "Robinets": (40, 1600), "Clous": (160, 225), "Colle": (50, 320), "Pinceaux": (90, 100), "Joints": (200, 20)}
v = sorted((a * b for a, b in A.values()), reverse=True); V = sum(v); N = 60; cu = list(accumulate(v)); R = sum(map(sqrt, v))
import rejeu; t = (rejeu.V / "chapitres/05-classer-les-articles.qmd").read_text(encoding="utf8")
fr = lambda x: f"{x:,}".replace(",", " ")
def classe(x): return "A" if x < .8 else "B" if x < .95 else "C"
for j, (nom, (a, b)) in enumerate(sorted(A.items(), key=lambda z: -z[1][0] * z[1][1])):
    dit(f"| {j + 1} | {nom} | {fr(a * b)} | {fr(cu[j])} | {f'{100 * cu[j] / V:.1f}'.replace('.', ',') if j < 9 else '100'} % | {classe(cu[j - 1] / V if j else 0)} |" in t, f"ligne du tableau, {nom}")
eg(R, 4408.2, "somme des racines", 1e-5); eg(60 * 1341.64 / R, 18.3, "ciment", 3e-3); eg(60 * sqrt(4000) / R, .9, "joints", .05); eg(R * R / 120, 161937, "stock optimal", 1e-5); eg(V / 12, 292833, "stock égal", 1e-5); eg(1 - R * R / 120 / (V / 12), .45, "45 %", .01)
S = lambda n, v=v: sum(x / 2 / k for x, k in zip(v, n))
def glouton(v, N):
    n = [1] * len(v)
    while sum(n) < N: g = [x / k / (k + 1) for x, k in zip(v, n)]; n[g.index(max(g))] += 1
    return n
n = glouton(v, N); dit(n == [18, 13, 8, 7, 4, 3, 3, 2, 1, 1], "répartition entière"); eg(S(n), 162853, "stock entier", 1e-5); eg(S(n) / (R * R / 120) - 1, .006, "0,6 %", .1)
random.seed(5); ok = True  # la méthode contre toutes les répartitions entières
for _ in range(60):
    w = [random.randint(1, 1000) for _ in range(4)]; M = random.randint(4, 14); ok &= abs(S(glouton(w, M), w) - min(S(k, w) for k in product(range(1, M), repeat=4) if sum(k) == M)) < 1e-9
dit(ok, "méthode une à une, 60 cas énumérés")
ok = True
for _ in range(2000): p = [random.expovariate(1) for _ in v]; ok &= S([N * x / sum(p) for x in p]) >= R * R / 120 - 1e-6
dit(ok, "borne de la racine carrée, 2 000 répartitions"); dit(all(sum(c) <= cu[k - 1] for k in range(1, 6) for c in combinations(v, k)), "meilleur choix de k articles")
m, W = (3, 2, 5), (sum(v[:3]), sum(v[3:5]), sum(v[5:])); dit(W == (3060000, 325000, 129000), "valeurs des classes"); r = sum(sqrt(a * b) for a, b in zip(m, W)); eg(r * r / 120, 179351, "trois classes", 1e-5)
dit([round(60 * sqrt(b / a) / r, 1) for a, b in zip(m, W)] == [13.1, 5.2, 2.1], "rythmes"); Sc = lambda k: sum(b / 2 / x for b, x in zip(W, k)); e = min((Sc(k), k) for k in product(range(1, 20), range(1, 30), range(1, 12)) if 3 * k[0] + 2 * k[1] + 5 * k[2] == 60); dit(e[1] == (14, 4, 2), "trois classes, entiers"); eg(e[0], 182161, "stock", 1e-5); eg(Sc((12, 7, 2)), 182964, "12, 7, 2", 1e-5); dit(36 + 14 + 10 == 60, "60 commandes")
eg((V / 12 - r * r / 120) / (V / 12 - R * R / 120), .87, "87 % du gain", 5e-3)
cv = lambda x: sqrt(sum((a - sum(x) / len(x))**2 for a in x) / len(x)) / (sum(x) / len(x))
lig = lambda nom: [int(a) for a in re.search(rf"\|{nom}\|((?:\d+\|){{12}})", t)[1].replace("|", " ").split()]
ci, pe, ca = lig("Ciment"), lig("Peinture"), lig("Carrelage"); dit((sum(ci), sum(pe), sum(ca)) == (1200, 90, 250), "totaux des mois"); eg(cv(ci), .065, "cv ciment", .01); eg(cv(pe), .58, "cv peinture", .01); eg(cv(ca), 1.66, "cv carrelage", .01)
pr = [2, 3, 6, 9, 14, 16, 12, 9, 8, 5, 4, 2]; eg(sqrt(sum((a - b)**2 for a, b in zip(pe, pr)) / 12) / 7.5, .054, "erreur de prévision", .01); eg(cv([1] + [0] * 11), sqrt(11), "borne du cv"); dit(all(cv([random.random() for _ in range(12)]) < sqrt(11) for _ in range(500)), "borne, tirages")
# exercices
w = [60000, 40000, 12000, 5000, 3000]; q = list(accumulate(w)); dit([round(100 * x / 120000, 1) for x in q] == [50, 83.3, 93.3, 97.5, 100] and [classe((q[j - 1] if j else 0) / 120000) for j in range(5)] == list("AABBC"), "ex 1")
eg(cv([10, 12, 8, 10, 11, 9]), .13, "ex 2", .01); eg(cv([0, 30, 0, 0, 30, 0]), 1.41, "ex 2 Z", .01); w = [9e5, 1e5]; eg(S([4, 4], w), 125000, "ex 3"); eg(S([6, 2], w), 1e5, "ex 3 optimal"); dit(glouton(w, 8) == [6, 2], "ex 3 méthode")
eg(R * R / 240, 80968, "ex 4", 1e-5); eg(R * R / 2e5, 97.2, "ex 4 N", 1e-3); w = [4e5] * 4 + [25000] * 16; eg(S([4] * 20, w), 250000, "ex 5"); eg(S([10] * 4 + [2.5] * 16, w), 160000, "ex 5 optimal"); eg(sum(map(sqrt, w))**2 / 160, 160000, "ex 5 borne")
w = [36000, 16000, 4000]; dit(glouton(w, 7) == [4, 2, 1], "ex 6"); eg(S([4, 2, 1], w), 10500, "ex 6 stock"); eg(sum(map(sqrt, w))**2 / 14, 10286, "ex 6 borne", 1e-4); eg(2800000 / V, .797, "ex 7", 1e-3)
eg(cv([42, 10, 38, 10]), .60, "ex 8", .01); eg(sqrt(2) / 25, .057, "ex 8 erreurs", .01); eg(9e5 / 60 + 1e5 / 10, 25000, "ex 9"); eg(5e4**2 / 1e5, 25000, "ex 9 borne"); eg(cv([20, 0, 20, 0]), 1, "ex 10"); b = log(.8) / log(.2); eg(b, .139, "ex 11", 5e-3); eg(4 * b / (b + 1)**2, .43, "ex 11 rapport", .01)
g = 200000; eg(sum(sqrt(b * ((k + .5) / g)**(b - 1)) for k in range(g))**2 / g / g, 4 * b / (b + 1)**2, "ex 11 intégrale", .01)
K = .1 * (R / 60)**2; eg(K, 540, "ex 12", 1e-3); eg(sum(sqrt(.2 * x / 2 / 2000) for x in v), 31, "ex 12 N", .01); eg(sum(sqrt(.2 * x / 2 / K) for x in v), 60, "ex 12 vérification")
bilan()
