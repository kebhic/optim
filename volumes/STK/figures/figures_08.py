"""Figures du chapitre 8, calculées à partir des données du texte.   python volumes/STK/figures/figures_08.py"""
import random
from math import exp, sqrt
from statistics import NormalDist
from traits import *
z = NormalDist().inv_cdf(.95); s = lambda R: z * 2 * sqrt(R + 15); C = lambda R: 1.5e6 / R + 300 * (2 * R + s(R))
def poisson(m, g):
    a, k, p = exp(-m), 0, g.random()
    while p > a: k += 1; p *= g.random()
    return k
def suivre(ventes, regle, stock):
    """Stock à la fin de chaque jour, commandes et livraisons, avec 15 jours de délai."""
    pos, recu, t, com, liv = stock, {}, [(0, stock)], [], []
    for j, x in enumerate(ventes):
        q = regle(j, pos)
        if q: pos += q; recu[j + 15] = q; com.append((j, q))
        if j in recu: t.append((j, stock)); stock += recu[j]; t.append((j, stock)); liv.append((j, stock))
        stock -= x; pos -= x; t.append((j + 1, stock))
    return t, com, liv
if __name__ == "__main__":
    g = random.Random(5); D = [poisson(4, g) for _ in range(220)]
    A = suivre(D, lambda j, p: 200 if p <= 75 else 0, 180); B = suivre(D, lambda j, p: 287 - p if j % 50 == 10 else 0, 180)
    X = lambda j: 70 + j * 2.9; o = []
    for (t_, com, liv), y0, nom in ((A, 190, "Suivi continu : 200 sacs, dès qu'il en reste 75"), (B, 430, "Suivi périodique : tous les 50 jours, on revient à 287")):
        Y = lambda q: y0 - q * .56; o += [t(70, y0 - 164, nom, b=1), poly([(X(0), Y(0))] + [(X(a), Y(max(b, 0))) for a, b in t_] + [(X(220), Y(0))], "domaine", .16), l([(X(a), Y(b)) for a, b in t_], "domaine", 2.6), l([(X(0), y0 - 145), (X(0), y0), (X(220) + 10, y0)]), *[t(60, Y(q) + 5, str(q), "end") for q in (0, 100, 200)]]
        if nom[6] == "c": o.append(l([(X(0), Y(75)), (X(220), Y(75))], "texte2", 1.4, "6 5"))
        for j, q in com: o += [l([(X(j), y0), (X(j), y0 + 9)], "texte", 2.5), t(X(j), y0 + 27, f"jour {j} : {q}", "middle", k=14)]
    ecrire("suivis", 496, "Avec le suivi continu, chaque commande est de 200 sacs et les dates varient ; avec le suivi périodique, les dates sont régulières et les quantités varient", *o, t(X(220) + 10, 484, "jour et quantité de chaque commande", "end"))
    # 2. la période
    X = lambda R: 100 + (R - 15) * 7.2; yb = 300; Y = lambda c: yb - (c - 55000) * .0046; P = [18 + k / 2 for k in range(145)]
    P = [r for r in P if C(r) < 113000]; c1 = 60000 + 300 * z * 2 * sqrt(15); b = min((k / 10 for k in range(200, 800)), key=C)
    ecrire("periode", 358, "Le coût du suivi périodique est minimal pour 47,6 jours, à 67 881 dinars ; le suivi continu coûte 63 822 dinars", l([(100, 25), (100, yb), (X(90) + 20, yb)]), l([(100, Y(c1)), (X(90) + 14, Y(c1))], "texte", 1.6, "7 5"), t(X(90) + 14, Y(c1) + 21, "suivi continu : 63 822 DA", "end"), l([(X(r), Y(C(r))) for r in P if r <= 90], "domaine", 4), opt(X(b), Y(C(b)), "47,6 jours : 67 881 DA", 46, -62), t(X(26), Y(C(23)), "suivi périodique"),
      *[t(90, Y(v) + 5, nb(v), "end") for v in (60000, 70000, 80000, 90000, 100000, 110000)], *[t(X(r), yb + 21, str(r), "middle") for r in (20, 30, 40, 50, 60, 70, 80, 90)], t(X(90) + 20, yb + 46, "période de contrôle, en jours", "end"), t(108, 32, "coût annuel, en dinars"))
    # 3. le camion commun
    X = lambda v: 60 + v * .0049; o = []
    for y, nom, v in ((70, "Deux suivis continus, deux camions", (60000, 60000, 600 * z * 2 * sqrt(15))), (190, "Un camion commun, tous les 35 jours", (1.5e6 / 35, 42000, 600 * s(35)))):
        x = 0; o.append(t(60, y - 13, nom, b=1))
        for q, c, op, e in zip(v, ("texte2", "domaine", "erreur"), (.55, .55, .8), ("commandes", "demi-lots", "réserves")):
            o.append(f'<rect x="{X(x):.1f}" y="{y}" width="{q * .0049 - 2:.1f}" height="46" fill="var(--{c})" fill-opacity="{op}"/>'); large = e != "réserves"
            if large: o += [t(X(x + q / 2), y + 29, nb(q), "middle")]
            o.append(t(X(x + q / 2), y + 66, e, "middle", k=14)); x += q
        o.append(t(X(x) + 6, y + 29, nb(x), b=1))
    ecrire("camion", 275, "Deux suivis continus coûtent 127 645 dinars ; un camion commun coûte 98 814 dinars, avec moins de commandes et plus de réserves", *o)
