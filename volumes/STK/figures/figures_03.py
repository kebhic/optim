"""Figures du chapitre 3, calculées à partir des données du texte.   python volumes/STK/figures/figures_03.py"""
from math import sqrt
from traits import *
D, K = 1200, 5000
# 1. livraison progressive, Q = 400, P = 1600
X = lambda m: 80 + m * 66; yb = 262; Y = lambda q: yb - q * .52; p, e = [], []
for i in range(2): p += [(X(4 * i), Y(0)), (X(4 * i + 3), Y(100))]; e += [(X(4 * i), Y(400)), (X(4 * i + 4), Y(0))]
p += [(X(8), Y(0))]
ecrire("progressif", 318, "Avec une livraison progressive, le stock ne dépasse pas 100 sacs, au lieu de 400", l([(X(0), 28), (X(0), yb), (X(9.6), yb)]), l(e, "texte2", 1.8, "7 5"), poly(p, "domaine", .22), l(p, "domaine", 3.5), l([(X(0), Y(100)), (X(3), Y(100))], "texte", 1.2, "3 4"),
  *[t(70, Y(q) + 5, str(q), "end") for q in (0, 100, 400)], *[t(X(m), yb + 21, str(m), "middle") for m in (3, 4, 7, 8)], t(X(1.1), Y(325), "livraison en une fois"), t(X(6.35), Y(195), "livraison progressive", c="domaine", b=1), t(X(9.6), yb + 46, "mois", "end"), t(X(0) + 8, 36, "stock, en sacs"))
# 2. attente, Q = 300, S = 133
S = 400 / 3; X = lambda m: 90 + m * 62; y0 = 150; Y = lambda q: y0 - q * .72; o = []; z = S / 100
for i in range(3): a = 3 * i; o += [poly([(X(a), Y(0)), (X(a), Y(S)), (X(a + z), Y(0))], "domaine", .22), poly([(X(a + z), Y(0)), (X(a + 3), Y(S - 300)), (X(a + 3), Y(0))], "erreur", .2)]
p = [q for i in range(3) for q in ((X(3 * i), Y(S)), (X(3 * i + 3), Y(S - 300)))]
ecrire("attente", 318, "Le stock part de 133 sacs, descend à zéro, puis 167 sacs sont en attente quand le camion arrive", *o, l([(X(0), 28), (X(0), 285)]), l([(X(0), y0), (X(9.8), y0)]), l(p, "domaine", 3.5), t(80, Y(S) + 5, "S = 133", "end"), t(80, y0 + 5, "0", "end"), t(80, Y(S - 300) + 5, "−167", "end"),
  l([(X(0), Y(S - 300)), (X(3), Y(S - 300))], "texte", 1.2, "3 4"), t(X(.45), Y(28), "stock", "middle", k=14), t(X(2.42), Y(-42), "attente", "middle", k=14), *[t(X(m) + 6, y0 - 8, f"{m} mois", k=14) for m in (3, 6)], t(X(3) + 8, Y(S) + 2, "livraison : 300 sacs"), t(X(9.8), y0 + 24, "temps", "end"), t(X(0) + 8, 36, "stock, en sacs"))
# 3 et 4. remises
se, pr = [0, 300, 600], [1500, 1440, 1425]; H = lambda c: .12 * c + 120; F = lambda j, q: D * pr[j] + D * K / q + H(pr[j]) * q / 2; a = [0, 18000, 27000]
G = lambda j, q: D * pr[j] + .06 * a[j] + D * (K + a[j]) / q + H(pr[j]) * q / 2
X = lambda q: 100 + (q - 80) * .8
def courbes(f, Y, coupe):
    o = []
    for j in range(3):
        A = lambda u, v: [(X(q), Y(f(j, q))) for q in range(u, v + 1, 5) if Y(f(j, q)) > 40]
        u, v = max(se[j], 95), (se + [800])[j + 1]; o += [l(A(95, 800), "texte2", 1.3, "3 5"), l(A(u, v), "domaine", 4)]
    return [x for x in o if "dasharray" in x] + [x for x in o if "dasharray" not in x]
def cadre(ys, Y): return [l([(100, 25), (100, 335), (725, 335)]), *[t(X(q), 356, str(q), "middle") for q in (100, 200, 300, 400, 500, 600, 700)], *[t(90, Y(v) + 5, nb(v), "end") for v in ys], t(725, 380, "taille de la commande, en sacs", "end"), t(108, 32, "coût total, en dinars par an")]
clip = lambda es: [e for e in es]
Y = lambda c: 325 - (c - 1.765e6) / 480
ecrire("remises", 385, "Remise sur toute la commande. Le coût saute vers le bas à 300 puis à 600 sacs, et son minimum est à 300 sacs", *courbes(F, Y, 1), *cadre((1.78e6, 1.82e6, 1.86e6), Y), *[l([(X(q), Y(F(j - 1, q))), (X(q), Y(F(j, q)))], "domaine", 1.6, "2 4") + f'<circle cx="{X(q):.1f}" cy="{Y(F(j - 1, q)):.1f}" r="5" fill="var(--fond)" stroke="var(--domaine)" stroke-width="2"/>' for j, q in ((1, 300), (2, 600))],
  f'<circle cx="{X(600):.1f}" cy="{Y(F(2, 600)):.1f}" r="5" fill="var(--domaine)"/>', t(X(150), Y(F(0, 200)) + 26, "1 500 DA", k=14), t(X(425), Y(F(1, 430)) - 22, "1 440 DA", k=14), t(X(690), Y(F(2, 690)) + 24, "1 425 DA", k=14), opt(X(300), Y(F(1, 300)), "300 sacs", -62, -14))
Y = lambda c: 320 - (c - 1.845e6) / 145
def cl(p): return [q for q in p if q[1] > 40]
def courbes(f, Y, coupe):
    pts = lambda j, u, v: cl([(X(q), Y(f(j, q))) for q in range(u, v + 1, 5)])
    return [l(pts(j, 95, 800), "texte2", 1.3, "3 5") for j in range(3)] + [l(pts(j, max(se[j], 95), (se + [800])[j + 1]), "domaine", 4) for j in range(3)]
ecrire("tranches", 385, "Remise par tranches. Le coût se plie aux seuils sans sauter, et son minimum est à 434 sacs", *courbes(G, Y, 0), *cadre((1.85e6, 1.86e6, 1.87e6, 1.88e6), Y), *[f'<circle cx="{X(q):.1f}" cy="{Y(G(j, q)):.1f}" r="5.5" fill="var(--texte)"/>' + t(X(q), Y(G(j, q)) - 14, "seuil", "middle", k=14) for j, q in ((1, 300), (2, 600))], opt(X(434), Y(G(1, 434)), "434 sacs", 0, 14))
