"""Figures du chapitre 1, calculées à partir des données du texte.   python volumes/STK/figures/figures_01.py"""
from itertools import accumulate
from traits import *
A, B, P = [100, 150, 200, 300, 250, 200], [300, 250, 200, 200, 150, 100], 200
cum = lambda v: list(accumulate(v, initial=0))
# 1. l'ordre des ventes
yb = 262; Y = lambda q: yb - q * .172
def panneau(x, V, titre, bas):
    X = lambda m: x + m * 46; c = cum(V); a = cum([P] * 6); pa = [(X(m), Y(q)) for m, q in enumerate(a)]; pv = [(X(m), Y(q)) for m, q in enumerate(c)]
    k = max(range(7), key=lambda m: c[m] - a[m]); manque = c[k] > a[k]
    o = poly(pa + pv[::-1], "erreur" if manque else "domaine", .2) + l([(X(0), 42), (X(0), yb), (X(6) + 12, yb)]) + l(pa, "texte2", 2.5, "7 5") + l(pv, "erreur" if manque else "domaine", 3.5)
    o += "".join(t(X(m), yb + 20, str(m), "middle", k=14) for m in range(7)) + t(X(3), 26, titre, "middle", b=1) + t(X(3), yb + 44, bas, "middle") + "".join(t(X(0) - 8, Y(q) + 5, nb(q), "end", k=14) for q in (400, 800, 1200))
    if manque: o += l([(X(2), Y(a[2])), (X(2), Y(c[2]))], "texte", 2) + t(X(2) + 12, Y(300), "retard : 150") + t(X(4) + 12, Y(690), "entrées") + t(X(4) - 14, Y(1130), "ventes", "end")
    else: o += t(X(3) - 8, Y(760), "entrées", "end") + t(X(4) + 14, Y(690), "ventes")
    return o
ecrire("ordre", 315, "Même total, deux ordres de ventes. L'année A ne demande aucun stock de départ, l'année B en demande 150", panneau(66, A, "Année A : ventes fortes à la fin", "aucun stock de départ"), panneau(462, B, "Année B : ventes fortes au début", "150 palettes au départ"))
# 2. la même aire, par carton puis par jour
e, s = [0, 0, 3, 4], [2, 5, 6, 10]; X = lambda d: 120 + d * 56; h = 30
o = "".join(f'<rect x="{X(a):.1f}" y="{28 + i * (h + 7)}" width="{X(b) - X(a):.1f}" height="{h}" fill="var(--domaine)" fill-opacity=".28" stroke="var(--domaine)" stroke-width="2"/>' + t(108, 28 + i * (h + 7) + 20, f"carton {i + 1}", "end") + t((X(a) + X(b)) / 2, 28 + i * (h + 7) + 20, f"{b - a} jours", "middle") for i, (a, b) in enumerate(zip(e, s)))
S = [sum(a <= d < b for a, b in zip(e, s)) for d in range(10)]; yb = 318; p = []
for d, q in enumerate(S): p += [(X(d), yb - q * h), (X(d + 1), yb - q * h)]
ecrire("sejours", 368, "Quatre cartons : la somme des séjours et l'aire sous le stock valent toutes deux 16", o, poly([(X(0), yb)] + p + [(X(10), yb)], "domaine", .28), l(p + [(X(10), yb)], "domaine", 3), l([(X(0), 200), (X(0), yb), (X(10) + 14, yb)]), *[t(X(d), yb + 20, str(d), "middle", k=14) for d in range(0, 11, 2)], *[t(110, yb - q * h + 5, str(q), "end", k=14) for q in (1, 2, 3)],
  l([(X(0), yb - 1.6 * h), (X(10), yb - 1.6 * h)], "texte", 1.8, "6 5"), t(X(10), yb - 1.6 * h - 9, "stock moyen : 1,6", "end"), t(X(10) + 14, yb + 42, "jours", "end"), t(X(0) + 8, 208, "cartons présents"))
# 3. stock du plan régulier
S = [a - b for a, b in zip(cum([P] * 6), cum(A))]; X = lambda m: 90 + m * 92; yb = 240; Y = lambda q: yb - q * 1.15; p = [(X(m), Y(q)) for m, q in enumerate(S)]
ecrire("plans", 292, "Le stock du plan régulier monte jusqu'à 150 palettes, puis revient à zéro au cinquième mois", poly(p + [(X(0), yb)], "domaine", .2), l([(X(0), 30), (X(0), yb), (X(6) + 20, yb)]), l(p, "domaine", 3.5), *[f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="var(--domaine)"/>' for x, y in p], *[t(X(m), yb + 21, str(m), "middle") for m in range(7)], *[t(80, Y(q) + 5, str(q), "end") for q in (50, 100, 150)],
  t(X(2.5), Y(65), "450 palettes-mois", "middle", b=1), t(X(1.5), Y(8) - 2, "on stocke", "middle", k=14), t(X(3.9), Y(8) - 2, "on déstocke", "middle", k=14), t(X(6) + 20, yb + 44, "fin du mois", "end"), t(X(0) + 8, 38, "stock, en palettes"))
# 4. acheter avant une hausse
X = lambda m: 100 + m * 128; yb = 205; Y = lambda g: yb - g * 2.5; g = lambda m: 60 - 25 * m
ecrire("hausse", 312, "Un sac acheté d'avance rapporte 60 dinars au départ, et plus rien après 2,4 mois", poly([(X(0), yb), (X(0), Y(60)), (X(2.4), yb)], "domaine", .2), l([(X(0), 25), (X(0), 290)]), l([(X(0), yb), (X(4.7), yb)]), l([(X(0), Y(60)), (X(3.7), Y(g(3.7)))], "domaine", 3.5), *[t(X(m), yb + 21, str(m), "middle") for m in (1, 2, 4)], *[t(90, Y(v) + 5, str(v).replace("-", "−"), "end") for v in (-30, 0, 30, 60)],
  t(X(.72), Y(13), "7\u00a0200 DA gagnés", "middle", b=1), t(X(3.05), Y(-29), "perte", "end"), opt(X(2.4), yb, "240 sacs, 2,4 mois", 92), t(X(4.7), yb + 44, "mois de garde", "end"), t(X(0) + 8, 32, "gain par sac, en dinars"))
