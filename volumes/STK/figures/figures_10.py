"""Figures du chapitre 10, calculées à partir des données du texte.   python volumes/STK/figures/figures_10.py"""
from math import log, sqrt
from traits import *
D, H, K0, BETA, S0, S1 = 1200, 300, 5000, 6000, 12.7, 4.7  # réserves du chapitre 6 : 15 jours, puis 2 jours
lot = lambda K: sqrt(2 * K * D / H); cout = lambda K: sqrt(2 * K * D * H); effort = lambda K: BETA * log(K0 / K); total = lambda K: cout(K) + effort(K)
def manque(s, Q, m): return (max(m - s, 0)**2 - max(m - s - Q, 0)**2) / (2 * Q)
def stock(Q, s, d, debut, duree, fin, phase=0):
    """Courbe du stock : ventes de d par jour, rien n'arrive pendant le blocage. Une livraison retardée arrive à la fin."""
    p, x, t0 = [], s + Q - d * phase, 0.0
    p.append((0, x))
    while t0 < fin:
        dt = (x - s) / d if x > s else 0; q = t0 + dt
        if debut <= q < debut + duree: q = debut + duree
        if q > fin: p.append((fin, max(x - d * (fin - t0), 0))); break
        y = x - d * (q - t0)
        if y < 0: p.append((t0 + x / d, 0)); y = 0
        p.append((q, y)); x = s + Q; p.append((q, x)); t0 = q
    return p
if __name__ == "__main__":
    # 1. jusqu'où réduire K (échelle logarithmique)
    X = lambda K: 95 + (log(K / 20) / log(250)) * 610; yb = 300; Y = lambda c: yb - c * .0043; L = [20 * 250**(k / 120) for k in range(121)]
    ecrire("investir", 362, "Le coût total descend de 60 000 dinars à 31 313 pour un coût de commande de 200 dinars, puis remonte", l([(95, 22), (95, yb), (715, yb)]), l([(X(K), Y(cout(K))) for K in L], "texte2", 2.4, "8 5"), l([(X(K), Y(effort(K))) for K in L], "erreur", 2.4, "3 4"), l([(X(K), Y(total(K))) for K in L], "domaine", 4), opt(X(200), Y(total(200)), "200 DA", 0, -52), t(X(1500), Y(12000), "effort", c="erreur"), t(X(24), Y(14500), "commandes et stock", c="texte2"), t(X(1700), Y(58000), "coût total", "middle", c="domaine", b=1), *[t(X(v), yb + 22, nb(v), "middle") for v in (20, 50, 200, 1000, 5000)], *[t(85, Y(v) + 5, nb(v), "end") for v in (20000, 40000, 60000)], t(715, yb + 48, "coût d'une commande, en dinars (échelle logarithmique)", "end"), t(104, 28, "coût annuel, en dinars"))
    # 2. le circuit des étiquettes
    def bac(x, y, plein=1, e=1, n=5):
        o = [f'<rect x="{x}" y="{y}" width="58" height="42" fill="none" stroke="var(--texte)" stroke-width="2"/>', f'<rect x="{x + 4}" y="{y + 4 + 34 * (1 - plein):.1f}" width="50" height="{34 * plein:.1f}" fill="var(--domaine)" fill-opacity=".55"/>']
        if e: o.append(f'<rect x="{x + 17}" y="{y + 13}" width="24" height="15" fill="var(--fond)" stroke="var(--erreur)" stroke-width="2.4"/>')
        return "".join(o)
    fl = lambda p, c="texte": l(p, c, 2.4) + poly([(p[-1][0], p[-1][1]), *([(p[-1][0] - 13, p[-1][1] - 7), (p[-1][0] - 13, p[-1][1] + 7)] if p[-1][0] > p[-2][0] else [(p[-1][0] - 7, p[-1][1] + 13), (p[-1][0] + 7, p[-1][1] + 13)] if p[-1][1] < p[-2][1] else [(p[-1][0] - 7, p[-1][1] - 13), (p[-1][0] + 7, p[-1][1] - 13)])], c)
    cad = lambda x, w, n: f'<rect x="{x}" y="96" width="{w}" height="78" fill="none" stroke="var(--texte)" stroke-width="2"/>' + t(x + w / 2, 141, n, "middle", b=1)
    eti = lambda x, y: f'<rect x="{x}" y="{y}" width="24" height="15" fill="var(--fond)" stroke="var(--erreur)" stroke-width="2.4"/>'
    ecrire("kanban", 300, "Les bacs pleins vont du fournisseur au poste ; les étiquettes détachées reviennent au fournisseur", cad(20, 130, "fournisseur"), cad(610, 130, "poste"), fl([(150, 135), (214, 135)]), bac(222, 114), bac(292, 114), bac(362, 114), fl([(428, 135), (492, 135)]), bac(500, 114, .45, 0), fl([(560, 135), (606, 135)]), t(320, 82, "bacs pleins, avec étiquette", "middle"), t(529, 82, "bac ouvert", "middle"), l([(529, 158), (529, 236)], "erreur", 2.4, "7 5"), l([(529, 236), (85, 236)], "erreur", 2.4, "7 5"), fl([(85, 236), (85, 176)], "erreur"), eti(330, 228), eti(200, 228), t(310, 274, "les étiquettes détachées retournent au fournisseur", "middle", c="erreur"))
    # 3. le blocage
    X = lambda j: 70 + j * 7.4; o = []; fin = 88
    for y0, Q, s, nom, ph, k in ((172, 200, S0, "Lots de 200 sacs", 22, .62), (362, 40, S1, "Lots de 40 sacs", 5, .62)):
        Y = lambda v, y0=y0: y0 - v * k; c = stock(Q, s, 4, 32, 20, fin, ph); o += [f'<rect x="{X(32):.1f}" y="{y0 - 134}" width="{20 * 7.4:.1f}" height="134" fill="var(--erreur)" fill-opacity=".13"/>', l([(70, y0 - 138), (70, y0), (X(fin) + 6, y0)]), l([(X(a), Y(b)) for a, b in c], "domaine", 3.2), t(80, y0 - 144, nom, b=1)]
        z = [(a, b) for a, b in c if 32 <= a <= 52 and b == 0]
        if z: o.append(l([(X(z[0][0]), y0 - 3), (X(52), y0 - 3)], "erreur", 7) + t((X(z[0][0]) + X(52)) / 2, y0 - 16, "plus rien", "middle", c="erreur", b=1))
        o += [t(60, Y(v) + 5, str(v), "end") for v in ((0, 100, 200) if Q == 200 else (0, 100))]
    ecrire("blocage", 418, "Pendant un blocage de 20 jours, le grand stock tient ; avec les petits lots, le dépôt est vide pendant plusieurs jours", *o, t(X(42), 34, "route coupée", "middle", c="erreur", b=1), *[t(X(v), 383, str(v), "middle") for v in (0, 20, 40, 60, 80)], t(X(fin) + 6, 406, "jours", "end"))
