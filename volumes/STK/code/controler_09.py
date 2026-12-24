"""Rejoue les codes du chapitre 9 et recalcule ses nombres.   python volumes/STK/code/controler_09.py"""
from math import sqrt
from statistics import NormalDist
import random, sys
from pathlib import Path
from rejeu import *
import rejeu
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_09 import A, q, cout, place, mult
rejouer("09-plusieurs-produits.qmd"); t = (rejeu.V / "chapitres/09-plusieurs-produits.qmd").read_text(encoding="utf8"); u = (rejeu.V / "exercices/09-corriges.qmd").read_text(encoding="utf8")
vg = lambda x, k=1: f"{x:.{k}f}".replace(".", ","); mil = lambda x: f"{x:,.0f}".replace(",", " ")
dit([round(x, 9) for x in q(0)] == [200, 100, 100] and abs(place(q(0)) - 40) < 1e-9 and abs(cout(q(0)) - 96000) < 1e-6, "données de départ")
for m in (0, 500, 1000, 750): dit(f"| {mil(m)} | " + " | ".join(vg(x) for x in q(m)) + f" | {vg(place(q(m)))} m² |" in t, f"essai, prix {m}")
m = mult(30); x = q(m); C = cout(x); eg(m, 745, "multiplicateur", 1e-3); eg(C, 99087, "coût optimal", 1e-5); eg(cout([.75 * a for a in q(0)]), 100000, "tout réduire"); eg(cout([100, 100, 100]), 111000, "réduire le ciment"); eg(place([100, 100, 100]), 30, "place, ciment réduit")
dit([round(100 * (1 - a / b)) for a, b in zip(x, q(0))] == [18, 12, 37], "baisses en %"); dit([round(1000 * a[3] / a[2], 2) for a in A] == [.33, .2, 1], "place par dinar de garde")
eg(place([163, 87, 63]), 29.9, "arrondi, place", 2e-3); eg(cout([163, 87, 63]) - C, 100, "arrondi, coût", .07); eg(place([164, 88, 63]), 30, "164, 88 et 63"); dit(cout([164, 88, 63]) - C < 1, "solution entière, à un dinar près")
random.seed(9); ok = True  # le théorème contre des choix pris au hasard
for _ in range(20000):
    y = [a * random.uniform(.3, 1.6) for a in q(0)]; s = 30 / place(y); y = [a * s for a in y]; ok &= cout(y) >= C - 1e-6
dit(ok, "20 000 choix qui remplissent le dépôt, aucun moins cher")
for W in (25, 30, 35, 40): dit(f"| {W} | {mil(cout(q(mult(W))))} | {mil(mult(W))} |" in t, f"tableau de la valeur, {W} m²")
eg(mult(31), 630, "multiplicateur, 31 m²", 1e-3); g = C - cout(q(mult(31))); eg(g, 686, "31e mètre carré", 1e-3); dit(mult(31) <= g <= m, "encadrement"); eg(place(q(600)), 31.3, "location à 600 DA", 1e-3)
dit(all(mult(b) * (b - a) - 1e-6 <= cout(q(mult(a))) - cout(q(mult(b))) <= mult(a) * (b - a) + 1e-6 for a in range(15, 40) for b in range(a + 1, 41)), "théorème sur le prix, tous les couples"); eg(.5 * (.75 + 4 / 3), 1.042, "facteur", 1e-3); eg(.12 * (1 / .64 - 1), .0675, "taux du budget")
c = (1500, 1440, 900); i = .12; b = [sqrt(2 * K * D / (i * p)) for (D, K, _, _), p in zip(A, c)]; l = .0675; r = [sqrt(2 * K * D / ((i + l) * p)) / y for (D, K, _, _), p, y in zip(A, c, b)]; dit(all(abs(a - .8) < 1e-9 for a in r), "budget, même réduction pour tous")
N = NormalDist(); J = ((20, 30, 10, 100, 20), (60, 40, 40, 50, 15)); G = lambda z: N.pdf(z) - z * (1 - N.cdf(z)); F = lambda l: [(u_ - l * c_) / (u_ + o) for c_, u_, o, _, _ in J]; k = lambda l: [mu + s * N.inv_cdf(p) for p, (_, _, _, mu, s) in zip(F(l), J)]; bu = lambda y: 20 * y[0] + 60 * y[1]
pr = lambda y: sum(u_ * mu - o * (a - mu) - (u_ + o) * s * G((a - mu) / s) for a, (_, u_, o, mu, s) in zip(y, J)); a, b = 0, .6
for _ in range(60):
    l = (a + b) / 2
    if bu(k(l)) > 4500: a = l
    else: b = l
eg(bu(k(0)), 5270, "budget idéal", 1e-4); eg(l, .325, "multiplicateur du kiosque", 2e-3); f = 4500 / bu(k(0)); eg(1 - f, .146, "réduction égale", 3e-3)
for y in (k(0), k(l), [f * v for v in k(0)]): dit(f"| {vg(y[0])} | {vg(y[1])} | {mil(pr(y))} |" in t, f"kiosque : {y[0]:.1f}, {y[1]:.1f}, {pr(y):.0f}")
dit([round(100 * p) for p in F(l)] == [59, 26], "services"); dit(all(pr([(4500 - 60 * v) / 20, v]) <= pr(k(l)) + 1e-9 for v in [j / 10 for j in range(100, 600)]), "kiosque, optimum par balayage")
# exercices
for l, h, w in ((0, 300, 60), (200, 223.6, 44.7), (750, 150, 30)): e = sqrt(9e6 / (100 + .4 * l)); eg(e, h, "ex 1", 1e-3); eg(.2 * e, w, "ex 1 place", 1e-3)
eg(80000 * .5 * (.8 + 1.25), 82000, "ex 2"); eg(80000 * .5 * 2.5, 100000, "ex 2, 25 m²"); eg(C - cout(q(mult(35))), 2452, "ex 3", 1e-3); eg(.1 * 3, .3, "ex 4")
p = lambda l: (sqrt(1e6 / (100 + 2 * l)), sqrt(1e6 / (100 + 4 * l)))
for l, a, b, s in ((30, 79.1, 67.4, 213.9), (40, 74.5, 62, 198.6), (39, 75, 62.5, 200)): y = p(l); dit(abs(y[0] - a) < .06 and abs(y[1] - b) < .06 and abs(y[0] + 2 * y[1] - s) < .06, f"ex 5, {l}")
y = k(.49); dit([round(v, 4) for v in F(.49)] == [.505, .1325], "ex 6"); eg(y[0], 100.3, "ex 6 journal", 1e-3); eg(y[1], 33.3, "ex 6 magazine", 1e-3); eg(bu(y), 4004, "ex 6 budget", 2e-3)
for n in (2, 3, 7): eg(max(sum(1 - ((x_ / 1000 + j / n) % 1) for j in range(n)) for x_ in range(1000)), (n + 1) / 2, f"ex 7, {n} articles", 1e-6)
eg(1.3 + .2 + .8, 2.3, "ex 8"); dit(mult(27.7) > 1000, f"ex 8 multiplicateur {mult(27.7):.0f}"); v = [cout(q(mult(W))) for W in range(10, 45)]; dit(all(a >= b for a, b in zip(v, v[1:])) and all(v[j - 1] + v[j + 1] >= 2 * v[j] - 1e-6 for j in range(1, 34)), "ex 9 décroissante et convexe")
v = [1.8e6, 9e5, 3.6e5, 225e3, 1e5, 64e3, 36e3, 16e3, 9e3, 4e3]; S = lambda n: .2 * sum(map(sqrt, v))**2 / 2 / n; eg(S(60) - S(61), 540, "ex 10, 61e commande", .02)
eg(.5 * (1500 * 163.5 + 1440 * 87.8 + 900 * 63.4), 214371, "ex 11"); dit([round(100 * (1 - h)**2 / 2 / h, 1) for h in (.9, .75, .5)] == [.6, 4.2, 25], "ex 12"); bilan()
