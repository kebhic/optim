"""Figures du chapitre 6, calculées à partir des données du texte.   python volumes/INT/figures/figures_06.py"""
from traits import *
DEM = (10, 20, 15, 35); COUT, POINTS, BUDGET = (30, 40, 70, 80), (22, 19, 28, 30), 180
PLANS = [(x, y) for x in range(8) for y in range(6) if x + y <= 6 and 5 * x + 9 * y <= 36]
def stocks(p, d=DEM):
    s, S = 0, []
    for a, b in zip(p, d): s += a - b; S.append(s)
    return S
def tard(d, C):
    """Production la plus tardive possible, et stock nécessaire au départ."""
    r, P = 0, []
    for b in reversed(d): q = max(0, b + r - C); P.append(b + r - q); r = q
    return P[::-1], r
cout = lambda p, F=500, h=10: F * sum(a > 0 for a in p) + h * sum(stocks(p))
if __name__ == "__main__":
    # 1. quatre semaines
    o = []; yb = 226; u = 4.7
    for g, (p, nom) in enumerate((((10, 20, 15, 25), "Au jour le jour"), (tard(DEM, 25)[0], "Préparer la semaine 4"))):
        x0 = 44 + g * 376; o += [t(x0, 22, nom, b=1), l([(x0, 42), (x0, yb), (x0 + 322, yb)]), l([(x0, yb - 25 * u), (x0 + 322, yb - 25 * u)], "texte2", 1.3, "6 5"), t(x0 - 7, yb - 25 * u + 5, "25", "end", k=13)]
        for k, (a, d) in enumerate(zip(p, DEM)):
            X = x0 + 14 + k * 78; o += [f'<rect x="{X}" y="{yb - a * u:.1f}" width="56" height="{a * u:.1f}" fill="var(--domaine)" fill-opacity=".62"/>', f'<rect x="{X}" y="{yb - d * u:.1f}" width="56" height="{d * u:.1f}" fill="none" stroke="var(--texte)" stroke-width="1.6" stroke-dasharray="5 4"/>', t(X + 28, yb + 20, f"sem. {k + 1}", "middle", k=13), t(X + 28, yb - 9, str(a), "middle", b=1)]
        if g == 0: o.append(t(x0 + 14 + 3 * 78 + 28, yb - 30 * u + 5, "− 10", "middle", "erreur", 1))
        else: X = x0 + 14 + 2 * 78; o += [l([(X + 28, yb - 25 * u - 6), (X + 28, yb - 32 * u), (X + 70, yb - 32 * u)], "domaine", 2.5), poly([(X + 78, yb - 32 * u), (X + 67, yb - 33.4 * u), (X + 67, yb - 30.6 * u)], "domaine"), t(X + 22, yb - 32 * u + 5, "10 en stock", "end", "domaine", 1)]
    o += [f'<rect x="44" y="266" width="18" height="16" fill="var(--domaine)" fill-opacity=".62"/>', t(70, 279, "production"), f'<rect x="200" y="266" width="18" height="16" fill="none" stroke="var(--texte)" stroke-width="1.5" stroke-dasharray="4 3"/>', t(226, 279, "demande"), l([(330, 274), (366, 274)], "texte2", 1.3, "6 5"), t(374, 279, "capacité")]
    ecrire("semaines", 292, "Au jour le jour, il manque 10 caisses la quatrième semaine ; en fabriquant 25 la troisième, tout est livré", *o)
    # 2. la grille des camions
    P = lambda x, y: (76 + 88 * x, 276 - 54 * y); assert len(PLANS) == 20
    o = [poly([P(0, 0), P(6, 0), P(4.5, 1.5), P(0, 4)], "domaine", .22), l([P(0, 4.6), P(0, 0), P(7.4, 0)]), l([P(0, 28.5 / 7), P(7.125, 0)], "texte2", 1.5, "7 5")]
    o += [f'<circle cx="{P(*p)[0]:.1f}" cy="{P(*p)[1]:.1f}" r="5" fill="var(--texte)"/>' for p in PLANS] + [t(P(x, 0)[0], P(x, 0)[1] + 20, str(x), "middle", k=13) for x in range(8)] + [t(P(0, y)[0] - 10, P(0, y)[1] + 5, str(y), "end", k=13) for y in range(1, 5)]
    a = P(4.5, 1.5); o += [f'<circle cx="{a[0]:.1f}" cy="{a[1]:.1f}" r="7" fill="var(--fond)" stroke="var(--erreur)" stroke-width="3"/>', t(a[0] + 14, a[1] - 9, "(4,5 ; 1,5) : 28,5", c="erreur", b=1), t(P(5, 1)[0] - 6, P(5, 1)[1] + 22, "(5, 1) : 27", "end"), opt(*P(0, 4), "(0, 4) : 28", 92, -33), t(P(7.4, 0)[0], P(7.4, 0)[1] + 42, "petits camions", "end"), t(86, 14, "grands camions")]
    ecrire("arrondi", 326, "Vingt plans entiers ; le sommet fractionnaire (4,5 ; 1,5) est loin du meilleur plan entier (0, 4)", *o)
    # 3. lancements ou stock
    o = []; X0 = 210; f = .235
    for k, p in enumerate((DEM, (10, 35, 0, 35), (40, 0, 40, 0))):
        y = 28 + k * 66; a, b = 500 * sum(v > 0 for v in p), 10 * sum(stocks(p)); o += [t(X0 - 12, y + 27, ", ".join(map(str, p)), "end", b=1), f'<rect x="{X0}" y="{y}" width="{a * f:.1f}" height="42" fill="var(--domaine)" fill-opacity=".62"/>', f'<rect x="{X0 + a * f:.1f}" y="{y}" width="{b * f:.1f}" height="42" fill="var(--texte2)" fill-opacity=".5"/>']
        o.append(f'<rect x="{X0 + (a + b) * f + 16:.1f}" y="{y + 7}" width="62" height="28" fill="var(--optimum)"/>' + t(X0 + (a + b) * f + 47, y + 26, nb(a + b), "middle", "suropt", 1) if k == 1 else t(X0 + (a + b) * f + 10, y + 27, nb(a + b), b=1))
    o += [f'<rect x="{X0}" y="232" width="18" height="16" fill="var(--domaine)" fill-opacity=".62"/>', t(X0 + 26, 245, "lancements"), f'<rect x="{X0 + 160}" y="232" width="18" height="16" fill="var(--texte2)" fill-opacity=".5"/>', t(X0 + 186, 245, "stockage"), t(X0 + 520, 245, "en dinars", "end")]
    ecrire("lancements", 258, "Quatre lancements : 2 000 ; trois : 1 650 ; deux : 1 750 dinars", *o)
    # 4. l'arbre
    B = {"r": (380, 42, "limite 84", "A, B, C, ½ D"), "s": (190, 142, "69 points", "A, B, C"), "a": (560, 142, "limite 83", "D, A, B, 3/7 C"), "as": (430, 246, "71 points", "A, B, D"), "aa": (660, 246, "80 points", "A, C, D")}
    o = [l([(B[i][0], B[i][1] + 26), (B[j][0], B[j][1] - 26)], "texte", 1.8) for i, j in (("r", "s"), ("r", "a"), ("a", "as"), ("a", "aa"))] + [t(x, y, s, a) for x, y, s, a in ((262, 88, "sans D", "end"), (496, 88, "avec D", "start"), (478, 194, "sans C", "end"), (624, 194, "avec C", "start"))]
    for k, (x, y, a, b) in B.items(): c = "optimum" if k == "aa" else "fond"; o += [f'<rect x="{x - 72}" y="{y - 26}" width="144" height="52" fill="var(--{c})" stroke="var(--{"suropt" if k == "aa" else "domaine" if k in "ra" else "texte"})" stroke-width="2"/>', t(x, y - 4, a, "middle", "suropt" if k == "aa" else "texte", 1), t(x, y + 16, b, "middle", "suropt" if k == "aa" else "texte", k=14)]
    ecrire("arbre", 282, "Cinq problèmes : limite 84, puis 69 sans D, limite 83 avec D, 71 sans C, 80 avec C et D", *o)
