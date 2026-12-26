"""Rejoue les codes du chapitre 6 et recalcule ses nombres.   python volumes/GRA/code/controler_06.py"""
import random, re, sys
from itertools import product
from pathlib import Path
from rejeu import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_06 import *
rejouer("06-transport.qmd"); lire = lambda f: (V / f).read_text(encoding="utf8"); q = lire("chapitres/06-transport.qmd"); en = lire("exercices/_06-enonces.qmd"); co = lire("exercices/06-corriges.qmd"); s = lire("exercices/06-enonces.qmd")
def tous(a, b):
    """Tous les plans entiers (petits problèmes), ligne par ligne."""
    def lig(n, b): 
        if len(b) == 1:
            if n <= b[0]: yield (n,)
            return
        for k in range(min(n, b[0]) + 1): yield from ((k,) + r for r in lig(n - k, b[1:]))
    if len(a) == 1:
        if a[0] == sum(b): yield (tuple(b),)
        return
    for l_ in lig(a[0], tuple(b)): yield from ((l_,) + r for r in tous(a[1:], tuple(y - x for x, y in zip(l_, b))))
def prixplan(X, c): return sum(x * k for l_, m in zip(X, c) for x, k in zip(l_, m))
nb = lambda l_: [int(x.replace("**", "").replace("−", "-").replace("$", "")) if x.strip(" *") else None for x in l_.split("|")]
def lignes(t, u): return [nb(re.search(rf"^\| {n} \|(.*)\|$", t, re.M)[1].replace(" ", "")) for n in u]
for t in (q, s): dit(lignes(t, "ABC") == [c + [o] for c, o in zip(COUT, OFFRE)] and lignes(t, ["Demande"])[0] == DEMANDE + [120], "tableau des coûts")
blocs = re.findall(r"\| \| V1 \| V2 \| V3 \| V4 \| Offre \|\n.*?\n((?:\| [ABC] .*\n)+)", q)
def lu(b): return {(i, j): v for i, l_ in enumerate(b.strip().split("\n")) for j, v in enumerate(nb(l_.replace(" ", "")[3:-1])[:4]) if v is not None}
dit(lu(blocs[1]) == coin() and cout(coin()) == 440 and lu(blocs[2]) == moindre() and cout(moindre()) == 320, "deux premiers plans"); dit([(cout(t[0]), t[1], t[2], t[4]) for t in TOURS] == [(440, (0, 3), -12, 10), (320, (2, 1), -1, 10)] and cout(MEILLEUR) == 310, "les deux tours")
E = [m for m in re.findall(r"\| Écart \| V1.*\n.*\n((?:\| [ABC] .*\n)+)\| Prix \|(.*)\|", q)]
for (b, d), x in zip(E, (coin(), MEILLEUR)): p, u = prix(x); L_ = [nb(l_.replace(" ", "")[3:-1]) for l_ in b.strip().split("\n")]; dit({(i, j): L_[i][j] for i in range(3) for j in range(4) if L_[i][j] is not None} == ecarts(x) and [l_[4] for l_ in L_] == [p[i] for i in range(3)] and nb(d.replace(" ", ""))[:4] == [u[j] for j in range(4)], f"écarts et prix du plan à {cout(x)}")
p, u = prix(TOURS[1][0]); dit((p, u) == ({0: 0, 1: 7, 2: 3}, {0: 2, 1: 8, 2: 8, 3: 4}) and [e for e in ecarts(TOURS[1][0]).values() if e < 0] == [-1], "prix du deuxième tour"); D = [prixplan(X, COUT) * 10 for X in tous([6, 3, 3], [3, 1, 4, 4])]; dit((len(D), min(D), max(D), D.count(310)) == (181, 310, 980, 1), "181 plans en dizaines, un seul à 310")
op = lambda a, b, c=COUT: cout(transport(a, b, c)[0], c); mod = lambda i, j, v: [[v if (r, k) == (i, j) else x for k, x in enumerate(l_)] for r, l_ in enumerate(COUT)]
dit(op([80, 30, 30], DEMANDE + [20], [l_ + [0] for l_ in COUT]) == 310, "offre de A à 80"); dit([op(OFFRE, DEMANDE, mod(0, 1, v)) for v in (6, 7, 7.5, 8)] == [300, 310, 310, 310], "tarif de A vers 2"); par = [op([60, 30 + k, 30], [30 + k, 10, 40, 40]) for k in range(0, 31, 5)]; dit(par[:3] == [310, 285, 260] and min(par) == 260 and par[3] == 260, "livrer plus et payer moins")
ok = dict(methode=1, routes=1, prix=1, unique=1, paradoxe=1); vus = 0
for z in range(250):
    r = random.Random(z); m, n = r.choice([(2, 2), (2, 3), (3, 3), (3, 2)]); a = [r.randint(1, 4) for _ in range(m)]; b = [0] * n
    for _ in range(sum(a)): b[r.randrange(n)] += 1
    if 0 in b: continue
    c = [[r.randint(0, 9) for _ in range(n)] for _ in range(m)]; vus += 1; x, _ = transport(a, b, c); C = [prixplan(X, c) for X in tous(a, b)]; ok["methode"] &= cout(x, c) == min(C); ok["routes"] &= len(x) == m + n - 1 and all(isinstance(v, int) for v in x.values()); p, u = prix(x, c); ok["prix"] &= sum(u[j] * b[j] for j in u) - sum(p[i] * a[i] for i in p) == min(C)
    if min(ecarts(x, c).values()) > 0: ok["unique"] &= C.count(min(C)) == 1
    i, j = r.randrange(m), r.randrange(n); a2, b2 = [*a], [*b]; a2[i] += 1; b2[j] += 1; ok["paradoxe"] &= op(a2, b2, c) >= min(C) + u[j] - p[i]
for n, x in ok.items(): dit(bool(x), f"résultat « {n} » sur {vus} tableaux au hasard")
# exercices
a, b, c = [20, 30], [10, 25, 15], [[3, 5, 7], [4, 2, 6]]; dit(lignes(en, "PQ") == [l_ + [o] for l_, o in zip(c, a)] and lignes(en, ["Demande"])[0] == b + [50], "ex 1 : données"); x = coin(a, b); y = moindre(a, b, c); dit(x == {(0, 0): 10, (0, 1): 10, (1, 1): 15, (1, 2): 15} and cout(x, c) == 200 and y == {(1, 1): 25, (0, 0): 10, (1, 2): 5, (0, 2): 10} and cout(y, c) == 180, "ex 1")
dit(prix(x, c) == ({0: 0, 1: 3}, {0: 3, 1: 5, 2: 9}) and ecarts(x, c) == {(0, 2): -2, (1, 0): 4} and {*transport(a, b, c)[1][0][3][1::2]} == {(1, 2), (0, 1)} and transport(a, b, c)[1][0][4] == 10, "ex 2"); dit(prix(y, c) == ({0: 0, 1: 1}, {0: 3, 1: 3, 2: 7}) and ecarts(y, c) == {(0, 1): 2, (1, 0): 2}, "ex 3"); dit(op([28, 30], b + [8], [l_ + [0] for l_ in c]) == 180, "ex 4"); dit(op(OFFRE, DEMANDE, mod(2, 1, 1000)) == 320, "ex 5")
p, u = prix(MEILLEUR); W = [[u[j] - p[i] for j in range(4)] for i in range(3)]; dit([nb(re.search(rf"\$q_j-p_i\$.*?^\| {n} \|(.*?)\|$", co, re.M | re.S)[1].replace(" ", "")) for n in "ABC"] == W, "ex 6"); g = [[9, 8], [7, 3]]; k = [[9 - v for v in l_] for l_ in g]; x, _ = transport([20, 30], [25, 25], k); dit(k == [[0, 1], [2, 6]] and cout(coin([20, 30], [25, 25]), g) == 290 and cout(x, g) == 350 and x == {(0, 1): 20, (1, 0): 25, (1, 1): 5} and ecarts(coin([20, 30], [25, 25]), k) == {(0, 1): -3} and ecarts(x, k) == {(0, 0): 3}, "ex 7")
a, b, c = [20, 30, 10], [20, 25, 15], [[4, 2, 5], [3, 1, 4], [2, 6, 1]]; x = coin(a, b); dit(x == {(0, 0): 20, (1, 0): 0, (1, 1): 25, (1, 2): 5, (2, 2): 10} and cout(x, c) == 135 and prix(x, c) == ({0: 0, 1: 1, 2: 4}, {0: 4, 1: 2, 2: 5}) and ecarts(x, c) == {(0, 1): 0, (0, 2): 0, (2, 0): 2, (2, 1): 8}, "ex 8"); M = 1000; c = [[5, 6, 7, 0], [M, 6, 7, 0], [M, M, 9, 0]]; x = coin([10] * 3, [6, 8, 12, 4]); dit(list(x.values()) == [6, 4, 4, 6, 6, 4] and cout(x, c) == 174 and min(ecarts(x, c).values()) >= 0, "ex 9")
dit([op(OFFRE, DEMANDE, mod(1, 2, 1 + v)) - 30 * v for v in range(8)] == [310] * 6 + [300, 290] and transport(OFFRE, DEMANDE, mod(1, 2, 7))[0][1, 1] == 10 and transport(OFFRE, DEMANDE, mod(1, 2, 7))[0][2, 3] == 30, "ex 11"); dit(min(min(l_) for l_ in W) == W[1][0] == -5, "ex 12")
js = (V.parents[1] / "commun/essai-usines.js").read_text(encoding="utf8"); dit(str(COUT) in js and str(OFFRE) in js and str(DEMANDE) in js, "données de l'essai interactif"); bilan()
