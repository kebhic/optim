"""Figures du chapitre 7, calculées à partir des données du texte.   python volumes/STK/figures/figures_07.py"""
from statistics import NormalDist
from traits import *
N = NormalDist(); G = lambda z: N.pdf(z) - z * (1 - N.cdf(z)); ventes = lambda q: 100 - 20 * G((q - 100) / 20); pi = lambda q: 40 * ventes(q) - 10 * q
pt = lambda x, y, c="domaine", r=5.5: f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="var(--{c})"/>'
# 1. le gain moyen du journal numéro k
X = lambda k: 80 + (k - 50) * 6; Y = lambda g: 215 - g * 6; o = []
for k in range(51, 151):
    g = 30 - 40 * N.cdf((k - 1 + .5 - 100) / 20); o.append(f'<rect x="{X(k - 1) + .7:.1f}" y="{Y(max(g, 0)):.1f}" width="4.6" height="{abs(g) * 6:.1f}" fill="var(--{"domaine" if g > 0 else "erreur"})"/>')
ecrire("gain", 340, "Le gain moyen du journal ajouté passe de 30 dinars à moins 10 ; il change de signe après 113 journaux", *o, l([(80, 25), (80, 285)]), l([(80, Y(0)), (X(150) + 12, Y(0))]), *[t(70, Y(g) + 5, str(g).replace("-", "−"), "end") for g in (30, 20, 10, 0, -10)], *[t(X(k), 305, str(k), "middle") for k in (60, 80, 100, 120, 140)], opt(X(113), Y(0), "113", 0, -62), t(X(116), Y(18), "chaque journal ajouté rapporte"), l([(X(115), Y(17.2)), (X(105), Y(9))], "texte", 1.3), t(X(147), Y(5), "ici, il fait perdre", "end"), l([(X(136), Y(4)), (X(134), Y(-4))], "texte", 1.3), t(X(150) + 12, 325, "rang du journal", "end"), t(88, 30, "gain moyen, en dinars"))
# 2. le profit moyen
X = lambda q: 95 + (q - 60) * 5.8; yb = 300; Y = lambda p: yb - (p - 1600) * .19; Q = [60 + k / 2 for k in range(201)]
ecrire("profit", 358, "Le profit moyen vaut 2 333 dinars pour 80 journaux, 2 681 pour 100, 2 746 pour 113 et 2 527 pour 147", l([(95, 25), (95, yb), (X(160) + 14, yb)]), l([(95, Y(3000)), (X(160) + 10, Y(3000))], "texte2", 1.5, "6 5"), l([(X(q), Y(pi(q))) for q in Q], "domaine", 4), *[pt(X(q), Y(pi(q))) for q in (80, 100, 147)], t(X(80) + 12, Y(pi(80)) + 12, "80 : 2 333 DA"), t(X(100) + 4, Y(pi(100)) + 27, "100 : 2 681 DA"), t(X(140), Y(pi(147)) + 36, "147 : 2 527 DA", "middle"), opt(X(113), Y(pi(113)), "113 : 2 746 DA", 12, -42),
  *[t(85, Y(p) + 5, nb(p), "end") for p in (1800, 2100, 2400, 2700, 3000)], *[t(X(q), yb + 21, str(q), "middle") for q in (60, 80, 100, 120, 140, 160)], t(X(60) + 10, Y(3000) - 8, "3 000 DA : si l'on connaissait la demande"), t(X(160) + 14, yb + 46, "journaux commandés", "end"), t(103, 52, "profit moyen par jour"))
# 3. la spirale des ventes observées
c = [113.49]
for _ in range(7): c.append(ventes(c[-1]))
X = lambda m: 95 + (m - .5) * 78; yb = 290; Y = lambda q: yb - (q - 60) * 4; e = [(X(k + 1), Y(q)) for k, q in enumerate(c)]
ecrire("spirale", 348, "La commande passe de 113 à 97, 90, 86, 83, 81, 79 et 78 journaux, alors que la demande moyenne reste 100", l([(95, 25), (95, yb), (X(8) + 50, yb)]), l([(95, Y(100)), (X(8) + 45, Y(100))], "texte", 1.6, "7 5"), t(X(8) + 45, Y(100) - 9, "demande moyenne : 100", "end"), l(e, "erreur", 3.5), *[pt(x, y, "erreur", 6) for x, y in e], *[t(x + (12 if k == 0 else 0), y + (5 if k == 0 else 26), f"{int(c[k]) if k == 0 else round(c[k])}", "start" if k == 0 else "middle", b=1) for k, (x, y) in enumerate(e)], *[t(X(m), yb + 21, str(m), "middle") for m in range(1, 9)], *[t(85, Y(q) + 5, str(q), "end") for q in (60, 80, 100, 120)], t(X(8) + 50, yb + 46, "mois", "end"), t(103, 32, "journaux commandés"))
