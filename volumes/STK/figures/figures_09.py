"""Figures du chapitre 9, calculées à partir des données du texte.   python volumes/STK/figures/figures_09.py"""
from math import sqrt
from traits import *
A = ((1200, 5000, 300, .1), (250, 4000, 200, .04), (160, 5000, 160, .16)); NOMS = ("ciment", "carrelage", "isolant")
q = lambda m: [sqrt(2 * K * D / (h + 2 * m * w)) for D, K, h, w in A]
cout = lambda x: sum(K * D / y + h * y / 2 for y, (D, K, h, w) in zip(x, A)); place = lambda x: sum(a[3] * y for y, a in zip(x, A))
def mult(W):
    """Multiplicateur pour un dépôt de W mètres carrés, par dichotomie."""
    a, b = 0, 1e6
    for _ in range(100):
        m = (a + b) / 2
        if place(q(m)) > W: a = m
        else: b = m
    return b if W < 40 else 0
if __name__ == "__main__":
    # 1. la place occupée
    X = lambda v: 60 + v * 14.6; o = []; m = mult(30); vg = lambda v: f"{v:.1f}".replace(".", ",").replace(",0", "")
    for y, nom, x in ((60, "Quantités économiques : 96 000 DA", q(0)), (158, "Tout réduire de 25 % : 100 000 DA", [.75 * v for v in q(0)]), (256, "Théorème : 99 087 DA", q(m))):
        s = 0; o.append(t(60, y - 12, nom, b=1))
        for v, a, n, c, op in zip(x, A, NOMS, ("domaine", "texte2", "erreur"), (.6, .5, .55)):
            p = v * a[3]; o += [f'<rect x="{X(s):.1f}" y="{y}" width="{p * 14.6 - 2:.1f}" height="44" fill="var(--{c})" fill-opacity="{op}"/>', t(X(s + p / 2), y + 28, vg(p), "middle"), *([t(X(s + p / 2), y + 62, n, "middle", k=14)] if y == 256 else [])]; s += p
    ecrire("depot", 332, "Il faudrait 40 mètres carrés ; avec 30, le théorème donne 16,3 au ciment, 3,5 au carrelage et 10,1 à l'isolant", *o, l([(X(30), 28), (X(30), 304)], "texte", 2.2, "7 5"), t(X(30) + 9, 304, "limite : 30 m²", b=1))
    # 2. la place selon le prix
    X = lambda v: 80 + v * .4; yb = 290; Y = lambda p: yb - (p - 20) * 12.2; L = [k * 10 for k in range(161)]
    ecrire("multiplicateur", 348, "La place occupée descend de 40 à 24,8 mètres carrés quand le prix passe de 0 à 1 600 dinars ; elle vaut 30 pour 745 dinars", l([(80, 25), (80, yb), (X(1600) + 14, yb)]), l([(80, Y(30)), (X(m), Y(30)), (X(m), yb)], "texte", 1.4, "6 5"), l([(X(v), Y(place(q(v)))) for v in L], "domaine", 4), opt(X(m), Y(30), "745 DA", 48, -44), *[t(70, Y(p) + 5, str(p), "end") for p in (20, 25, 30, 35, 40)], *[t(X(v), yb + 21, nb(v) if v else "0", "middle") for v in (0, 400, 1200, 1600)], t(X(1600) + 14, yb + 46, "prix d'un mètre carré, en dinars par an", "end"), t(88, 32, "place occupée, en m²"))
    # 3. la valeur d'un dépôt
    X = lambda W: 105 + (W - 20) * 24; Y = lambda c: 300 - (c - 94000) * .0118; W_ = [20 + k / 4 for k in range(81)]; c0 = cout(q(m)); d = lambda W: c0 - m * (W - 30)
    pt = lambda x, y: f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5.5" fill="var(--domaine)"/>'
    ecrire("valeur", 358, "Le coût minimal descend de 115 938 dinars pour 20 mètres carrés à 96 000 pour 40 ; en 30, la pente est de 745 dinars", l([(105, 25), (105, 300), (X(41) + 10, 300)]), l([(X(W), Y(d(W))) for W in (23.5, 36)], "texte", 2, "7 5"), l([(X(W), Y(cout(q(mult(W))))) for W in W_] + [(X(41), Y(96000))], "domaine", 4), pt(X(40), Y(96000)), opt(X(30), Y(c0), "30 m² : 99 087 DA", 96, -52), t(X(20.6), Y(98400), "pente : 745 DA par m²"), t(X(21.6), Y(112500), "coût minimal"), *[t(95, Y(v) + 5, nb(v), "end") for v in (95000, 100000, 105000, 110000, 115000)], *[t(X(W), 321, str(W), "middle") for W in (20, 25, 30, 35, 40)], t(X(41) + 10, 346, "taille du dépôt, en m²", "end"), t(113, 32, "coût annuel, en dinars"))
