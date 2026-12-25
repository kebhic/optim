"""Figures du chapitre 1, calculées à partir des données du texte.   python volumes/INT/figures/figures_01.py"""
from traits import *
LAIT, TEMPS = 40, 56  # bidons de 6 litres, quarts d'heure
gain = lambda x, y: 300 * x + 800 * y
possible = lambda x, y, m=LAIT, q=TEMPS: x >= 0 and y >= 0 and x + 2 * y <= m and x + 4 * y <= q
PLANS = [(x, y) for x in range(41) for y in range(15) if possible(x, y)]
def meilleur(m, q):
    """Meilleur gain en caisses fractionnaires : l'un des quatre plans de coin."""
    c = [(0, 0), (min(m, q), 0), (0, min(m / 2, q / 4)), (2 * m - q, (q - m) / 2)]
    return max(gain(x, y) for x, y in c if possible(x, y, m + 1e-9, q + 1e-9))
if __name__ == "__main__":
    # 1. les 363 plans selon leur gain
    n = [sum(k * 800 <= gain(*p) < (k + 1) * 800 + (k == 16) for p in PLANS) for k in range(17)]; X = lambda g: 80 + g * .0425; yb = 268; Y = lambda v: yb - v * 5.6; assert sum(n) == 363
    ecrire("plans", 330, "Nombre de plans possibles selon leur gain, de 0 à 13 600 dinars ; aucun ne dépasse 13 600", l([(80, 26), (80, yb), (X(15600), yb)]), *[f'<rect x="{X(k * 800) + 1.5:.1f}" y="{Y(v):.1f}" width="{800 * .0425 - 3:.1f}" height="{yb - Y(v):.1f}" fill="var(--domaine)" fill-opacity=".62"/>' for k, v in enumerate(n)], l([(X(13600), 70), (X(13600), yb)], "texte", 2, "7 5"), opt(X(13600), yb, "13 600 DA", 0, -226), *[t(70, Y(v) + 5, str(v), "end") for v in (0, 10, 20, 30, 40)], *[t(X(v), yb + 23, nb(v) if v else "0", "middle") for v in range(0, 12001, 4000)], t(X(15600), yb + 50, "gain du plan, en dinars", "end"), t(90, 32, "nombre de plans"))
    # 2. les ressources utilisées
    o = []; u = 7.0
    for k, (nom, x, y) in enumerate((("Le vendeur : 11 200 DA", 0, 14), ("Le chef d'atelier : 12 000 DA", 40, 0), ("Le mélange : 13 600 DA", 24, 8))):
        y0 = 30 + k * 106; o.append(t(100, y0, nom, b=1))
        for j, (r, a, b, m) in enumerate((("lait", x, 2 * y, LAIT), ("travail", x, 4 * y, TEMPS))):
            z = y0 + 12 + j * 32; L = 560; f = L / m
            o += [f'<rect x="100" y="{z}" width="{L}" height="25" fill="none" stroke="var(--texte2)" stroke-width="1.6"/>', f'<rect x="100" y="{z}" width="{a * f:.1f}" height="25" fill="var(--domaine)" fill-opacity=".62"/>', f'<rect x="{100 + a * f:.1f}" y="{z}" width="{b * f:.1f}" height="25" fill="var(--texte2)" fill-opacity=".5"/>', t(90, z + 18, r, "end")]
            if a + b < m: o.append(t(100 + (a + b) * f + 8 if (m - a - b) * f > 60 else 668, z + 18, "reste", c="erreur", b=1))
    y0 = 352; o += [f'<rect x="100" y="{y0 - 13}" width="18" height="16" fill="var(--domaine)" fill-opacity=".62"/>', t(126, y0, "pour le yaourt"), f'<rect x="290" y="{y0 - 13}" width="18" height="16" fill="var(--texte2)" fill-opacity=".5"/>', t(316, y0, "pour le fromage")]
    ecrire("ressources", 364, "Le vendeur laisse du lait, le chef d'atelier laisse du travail, le mélange utilise tout", *o)
    # 3. la valeur d'une heure
    X = lambda q: 92 + (q / 4 - 6) * 34; Y = lambda g: 290 - (g - 6000) * .0238; Q = [24 + k for k in range(0, 73)]
    ecrire("heure", 350, "Le meilleur gain monte de 1 200 dinars par heure jusqu'à 10 heures, de 400 jusqu'à 20 heures, puis ne monte plus", l([(92, 22), (92, 290), (X(98), 290)]), l([(X(q), Y(meilleur(LAIT, q))) for q in Q], "domaine", 4), *[l([(X(q), Y(meilleur(LAIT, q))), (X(q), 290)], "texte", 1.2, "5 5") for q in (40, 80)], opt(X(56), Y(13600), "14 heures : 13 600 DA", -30, -58), t(X(41), Y(9000), "avant 10 h : 1 200 DA par heure"), t(X(67), Y(12500), "400 DA par heure", "middle"), t(X(88), Y(16000) - 14, "0 DA par heure", "middle"), *[t(X(4 * h), 312, str(h), "middle") for h in (6, 10, 14, 20, 24)], *[t(82, Y(v) + 5, nb(v), "end") for v in (6000, 8000, 10000, 12000, 14000, 16000)], t(X(98), 338, "heures de travail par jour", "end"), t(102, 28, "meilleur gain, en dinars"))
