"""Figures du chapitre 5, calculées à partir des données du texte.   python volumes/STK/figures/figures_05.py"""
from itertools import accumulate
from math import sqrt
from traits import *
v = [1800, 900, 360, 225, 100, 64, 36, 16, 9, 4]; V = sum(v); F = [0] + [100 * x / V for x in accumulate(v)]; R = sum(sqrt(1000 * x) for x in v)
pt = lambda x, y, c="texte", r=5.5: f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="var(--{c})"/>'
# 1. courbe ABC
X = lambda k: 90 + k * 56; yb = 310; Y = lambda p: yb - p * 2.55
bande = lambda a, b, o: f'<rect x="{X(a):.1f}" y="{Y(100):.1f}" width="{X(b) - X(a):.1f}" height="{yb - Y(100):.1f}" fill="var(--domaine)" fill-opacity="{o}"/>'
ecrire("courbe", 368, "Trois articles sur dix portent 87 % de la valeur, cinq en portent 96 %", bande(0, 3, .3), bande(3, 5, .17), bande(5, 10, .07), l([(X(0), 25), (X(0), yb), (X(10) + 14, yb)]), l([(X(0), Y(0)), (X(10), Y(100))], "texte2", 1.6, "6 5"), l([(X(k), Y(p)) for k, p in enumerate(F)], "domaine", 4), *[pt(X(k), Y(p), "domaine") for k, p in enumerate(F) if k],
  *[t(80, Y(p) + 5, f"{p} %", "end") for p in (0, 25, 50, 75, 100)], *[t(X(k), yb + 21, str(k), "middle") for k in range(1, 11)], *[t(X(a), yb - 14, s, "middle", b=1, k=20) for a, s in ((1.5, "A"), (4, "B"), (7.5, "C"))], t(X(1) + 12, Y(F[1]) + 6, "ciment"), t(X(2) - 9, Y(F[2]) - 7, "fer à béton", "end"), t(X(3) + 6, Y(F[3]) + 22, "carrelage : 87 %"), t(X(7.1), Y(60), "si tous se valaient", k=14), t(X(10) + 14, yb + 46, "nombre d'articles, du plus important au moins important", "end"), t(X(0) + 8, 32, "part de la valeur"))
# 2. courbe d'échange
X = lambda n: 90 + (n - 15) * 4.6; yb = 300; Y = lambda s: yb - s * .62; e = lambda n: R * R / 2 / n / 1000; N = [25 + k for k in range(116)]
ecrire("echange", 358, "Avec 60 commandes, l'habitude garde 293 000 dinars de stock, trois classes 182 000, l'optimum 162 000", l([(90, 25), (90, yb), (X(145), yb)]), l([(X(n), Y(e(n))) for n in N], "domaine", 4), l([(X(60), Y(292.8)), (X(60), yb)], "texte", 1.3, "4 4"), *[t(80, Y(s) + 5, nb(1000 * s) if s else "0", "end") for s in (0, 100, 200, 300, 400)], *[t(X(n), yb + 21, str(n), "middle") for n in (30, 60, 90, 120)],
  pt(X(60), Y(292.8), "erreur", 7), t(X(60) + 13, Y(292.8) + 5, "habitude : 6 commandes par article"), pt(X(60), Y(182.2)), t(X(60) + 13, Y(182.2) - 7, "trois classes"), opt(X(60), Y(e(60)), "161 937 DA", -72, 12), t(X(112), Y(e(112)) - 12, "meilleures répartitions"), t(X(145), yb + 46, "commandes par an", "end"), t(98, 32, "stock moyen, en dinars"))
# 3. trois rythmes de vente
S = [("Ciment", "CV = 6 %, classe X", [95, 105, 100, 110, 100, 90, 105, 95, 100, 110, 90, 100]), ("Peinture", "CV = 58 %, classe Y", [2, 3, 6, 10, 14, 15, 12, 9, 8, 5, 4, 2]), ("Carrelage", "CV = 166 %, classe Z", [0, 0, 80, 0, 10, 0, 0, 90, 0, 0, 70, 0])]; o = []; yb = 220
for i, (a, b, q) in enumerate(S):
    x = 30 + i * 245; h = 150 / max(q); m = sum(q) / 12
    o += [f'<rect x="{x + k * 17.5:.1f}" y="{yb - z * h:.1f}" width="13" height="{z * h:.1f}" fill="var(--domaine)"/>' for k, z in enumerate(q) if z] + [l([(x - 4, yb), (x + 210, yb)]), l([(x - 4, yb - m * h), (x + 210, yb - m * h)], "texte", 1.6, "6 4"), t(x + 103, 30, a, "middle", b=1), t(x + 103, 272, b, "middle"), t(x + 5, yb + 20, "janv.", "middle", k=13), t(x + 200, yb + 20, "déc.", "middle", k=13)]
ecrire("regularite", 290, "Le ciment se vend régulièrement, la peinture surtout en été, le carrelage en trois gros chantiers", *o)
