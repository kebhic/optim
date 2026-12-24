"""Figures du chapitre 6, calculées à partir des données du texte.   python volumes/STK/figures/figures_06.py"""
import random
from math import exp, sqrt
from statistics import NormalDist
from traits import *
N = NormalDist(); s = sqrt(60); z = N.inv_cdf(.95); r = 60 + z * s
def poisson(m, g):
    a, k, p = exp(-m), 0, g.random()
    while p > a: k += 1; p *= g.random()
    return k
# 1. quarante délais possibles
g = random.Random(11); X = lambda j: 70 + j * 40; yb = 320; Y = lambda q: yb - q * 3.25; T = [k / 4 for k in range(61)]; o = []
for _ in range(40):
    c = [0]
    for _ in range(15): c.append(c[-1] + poisson(4, g))
    o.append(l([(X(j), Y(q)) for j, q in enumerate(c)], "domaine", 1.2).replace("/>", ' stroke-opacity=".45"/>'))
b = lambda e: [(X(j), Y(max(0, 4 * j + e * z * 2 * sqrt(j)))) for j in T]
ecrire("eventail", 378, "Quarante délais simulés de quinze jours : les ventes totales vont de 45 à 80 sacs environ, autour de 60", *o, l(b(1), "texte", 2, "7 5"), l(b(-1), "texte", 2, "7 5"), l([(X(0), Y(0)), (X(15), Y(60))], "texte", 3.2), l([(X(0), 25), (X(0), yb), (X(15) + 14, yb)]),
  *[t(60, Y(q) + 5, str(q), "end") for q in (0, 20, 40, 60, 80)], *[t(X(j), yb + 21, str(j), "middle") for j in (0, 5, 10, 15)], t(X(15) + 8, Y(60) + 5, "60"), t(X(15) + 8, Y(r) + 1, "72,7"), t(X(15) + 8, Y(120 - r) + 9, "47,3"), t(X(15) + 14, yb + 46, "jours depuis la commande", "end"), t(X(0) + 8, 32, "sacs vendus depuis la commande"))
# 2. la courbe en cloche
X = lambda q: 60 + (q - 34) * 12.3; yb = 280; f = lambda q: N.pdf((q - 60) / s); Y = lambda v: yb - v * 540; q = [34 + k / 4 for k in range(209)]
A = [(X(60 + z * s), yb)] + [(X(a), Y(f(a))) for a in [r] + [a for a in q if a > r]] + [(X(86), yb)]
B = [(X(34), yb)] + [(X(a), Y(f(a))) for a in [a for a in q if a < r] + [r]] + [(X(r), yb)]
ecrire("cloche", 344, "Courbe en cloche centrée sur 60 sacs ; 5 % de la surface se trouve à droite de 72,7 sacs", poly(B, "domaine", .2), poly(A, "erreur", .75), l([(X(a), Y(f(a))) for a in q], "domaine", 3.5), l([(X(34) - 8, yb), (X(86) + 8, yb)]), l([(X(60), Y(f(60))), (X(60), Y(.165))], "texte", 1.4, "5 4"), l([(X(60), Y(.1)), (X(60), yb)], "texte", 1.4, "5 4"), l([(X(r), Y(f(r)) - 62), (X(r), yb)], "texte", 1.4, "5 4"),
  t(X(60), Y(.12), "pas de rupture : 95 %", "middle", b=1), t(X(75.6), Y(f(r)) + 1, "rupture : 5 %", b=1), t(X(60), yb + 22, "60", "middle"), l([(X(60), yb + 34), (X(r), yb + 34)], "texte", 2), l([(X(60), yb + 29), (X(60), yb + 39)], "texte", 2), l([(X(r), yb + 29), (X(r), yb + 39)], "texte", 2), t((X(60) + X(r)) / 2, yb + 55, "réserve : 12,7 sacs", "middle"), opt(X(r), yb, "72,7", 0, -(yb - Y(f(r))) - 90), t(X(86) + 8, yb + 22, "sacs demandés", "end"))
# 3. le prix de la sécurité
X = lambda p: 90 + (p - 50) * 12.4; yb = 300; Y = lambda c: yb - c * .034; c = lambda p: 300 * s * N.inv_cdf(p / 100); P = [50 + k / 4 for k in range(196)] + [99 + k / 50 for k in range(46)] + [99.9]
pt = lambda x, y: f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5.5" fill="var(--domaine)"/>'
ecrire("prix", 360, "Le coût de la réserve vaut 2 978 dinars à 90 %, 3 822 à 95 %, 5 406 à 99 % et 7 181 à 99,9 %", l([(90, 25), (90, yb), (X(100) + 14, yb)]), l([(X(100), 30), (X(100), yb)], "texte2", 1.5, "6 5"), l([(X(p), Y(c(p))) for p in P], "domaine", 4), *[pt(X(p), Y(c(p))) for p in (90, 95, 99, 99.9)], *[t(X(p) - 11, Y(c(p)) - 5, e, "end") for p, e in ((90, "90 % : 2 978 DA"), (95, "95 % : 3 822 DA"), (99, "99 % : 5 406 DA"), (99.9, "99,9 % : 7 181 DA"))],
  *[t(80, Y(v) + 5, nb(v) if v else "0", "end") for v in (0, 2000, 4000, 6000, 8000)], *[t(X(p), yb + 21, f"{p} %", "middle") for p in (50, 60, 70, 80, 90, 100)], t(X(100) + 14, yb + 46, "cycles sans rupture", "end"), t(98, 32, "coût annuel de la réserve, en dinars"))
