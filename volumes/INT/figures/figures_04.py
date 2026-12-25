"""Figures du chapitre 4, calculées à partir des données du texte.   python volumes/INT/figures/figures_04.py"""
from itertools import combinations
from traits import *
LAITERIE = ((1, 2, 40), (3, 14, 168), (-1, 0, 0), (0, -1, 0)); CANTINE = ((-2, -1, -8), (-1, -2, -10), (-1, -6, -18), (-1, 0, 0), (0, -1, 0))
def sommets(C):
    """Croisements réalisables des droites a x + b y = c, prises deux à deux."""
    S = set()
    for (a, b, c), (d, e, f) in combinations(C, 2):
        D = a * e - b * d
        if D:
            x, y = (c * e - b * f) / D, (a * f - c * d) / D
            if all(p * x + q * y <= r + 1e-9 for p, q, r in C): S.add((round(x, 9) + 0., round(y, 9) + 0.))
    return sorted(S)
DOM = [(0, 0), (40, 0), (28, 6), (0, 12)]
def repere(x0, y0, u, v, X, Y, gx=(), gy=(), k=13):
    """Un repère : la fonction de placement et les axes."""
    P = lambda x, y: (x0 + u * x, y0 - v * y)
    return P, [l([P(0, Y), P(0, 0), P(X, 0)]), *[t(*[a + b for a, b in zip(P(g, 0), (0, 18))], str(g), "middle", k=k) for g in gx], *[t(x0 - 7, P(0, g)[1] + 5, str(g), "end", k=k) for g in gy]]
if __name__ == "__main__":
    assert sorted(DOM) == sommets(LAITERIE)
    pt = lambda p, c="texte": f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="5" fill="var(--{c})"/>'
    # 1. une contrainte, puis toutes
    o = []; P, a = repere(40, 262, 6.6, 10, 47, 22, (0, 20, 40), (10, 20)); o += [t(40, 20, "Le lait seul", b=1), poly([P(0, 0), P(40, 0), P(0, 20)], "domaine", .28), *a, l([P(0, 20), P(40, 0)], "domaine", 3), pt(P(30, 12), "erreur"), t(P(30, 12)[0], P(30, 12)[1] - 12, "(30, 12) : non", "middle", "erreur"), pt(P(8, 6)), t(P(8, 6)[0] + 9, P(8, 6)[1] + 5, "(8, 6) : oui"), t(P(5, 19)[0], P(5, 19)[1], "x + 2y = 40", c="domaine")]
    P, a = repere(426, 262, 6.6, 10, 47, 22, (0, 20, 40), (10, 20)); o += [t(426, 20, "Toutes les contraintes", b=1), poly([P(*p) for p in DOM], "domaine", .28), *a, l([P(0, 20), P(40, 0)], "domaine", 2, "6 4"), l([P(0, 12), P(42, 3)], "domaine", 2, "6 4"), l([P(0, 12), P(28, 6), P(40, 0)], "domaine", 3), *[pt(P(*p)) for p in DOM], t(P(28, 6)[0] + 10, P(28, 6)[1] - 8, "(28, 6)", b=1), t(P(0, 12)[0] + 12, P(0, 12)[1] - 8, "(0, 12)"), t(P(40, 0)[0] + 7, P(40, 0)[1] - 7, "(40, 0)", k=13), t(P(8, 16.7)[0], P(8, 16.7)[1], "lait", c="domaine"), t(P(45, 3.6)[0], P(45, 3.6)[1] - 7, "travail", "middle", c="domaine")]
    ecrire("domaine", 296, "Le lait seul donne un triangle ; toutes les contraintes donnent un domaine à quatre sommets", *o)
    # 2. la droite de gain
    P, a = repere(70, 268, 14, 14, 47, 18, (0, 10, 20, 30, 40), (6, 12)); o = [poly([P(*p) for p in DOM], "domaine", .28), *a, l([P(0, 12), P(28, 6), P(40, 0)], "domaine", 3)]
    for g, w in ((4800, 1.6), (9600, 1.6), (13200, 3)): o.append(l([P(0, g / 800), P(g / 300, 0)], "texte", w, "" if g == 13200 else "7 5"))
    o += [t(P(5.5, 3)[0], P(5.5, 3)[1] + 26, "4 800"), t(P(15, 5.7)[0], P(15, 5.7)[1] + 24, "9 600"), t(P(4, 15.4)[0], P(4, 15.4)[1], "droite des 13 200 DA", b=1), opt(*P(28, 6), "(28, 6) : 13 200 DA", 108, -48), t(P(47, 0)[0], P(47, 0)[1] - 26, "yaourt", "end"), t(80, 24, "fromage")]
    ecrire("gain", 296, "Trois droites de gain parallèles ; la dernière touche le domaine en (28, 6)", *o)
    # 3. la cantine
    P, a = repere(70, 268, 30, 24, 21, 10.3, (0, 5, 10, 15, 20), (4, 8)); assert sommets(CANTINE) == [(0, 8), (2, 4), (6, 2), (18, 0)]
    o = [poly([P(*p) for p in ((0, 10), (0, 8), (2, 4), (6, 2), (18, 0), (20.7, 0), (20.7, 10))], "domaine", .28), *a, l([P(0, 8), P(2, 4), P(6, 2), P(18, 0)], "domaine", 3), l([P(0, 8), P(320 / 30, 0)], "texte", 1.6, "7 5"), l([P(0, 5.5), P(22 / 3, 0)], "texte", 3), opt(*P(2, 4), "(2, 4) : 220 DA", 96, -56), t(P(6.9, 3.1)[0], P(6.9, 3.1)[1], "320 DA"), t(P(13, 6)[0], P(13, 6)[1], "domaine réalisable", "middle", "domaine", 1), pt(P(6, 2)), pt(P(0, 8)), pt(P(18, 0)), t(P(21, 0)[0], P(21, 0)[1] - 10, "aliment 1", "end"), t(80, 20, "aliment 2")]
    ecrire("menu", 296, "Domaine ouvert vers le haut ; la droite de coût 220 le touche en (2, 4)", *o)
    # 4. les cas particuliers
    o = []; u, v = 4.5, 9.5
    P, a = repere(20, 222, u, v, 46, 17); o += [t(20, 22, "Plusieurs solutions", b=1), poly([P(*p) for p in DOM], "domaine", .28), *a, l([P(12, 14), P(28, 6)], "texte", 1.6, "7 5"), l([P(28, 6), P(40, 0)], "optimum", 9), l([P(28, 6), P(40, 0)], "texte", 2), pt(P(28, 6)), pt(P(40, 0)), t(20, 250, "tout un côté : 16 000 DA", k=14)]
    P, a = repere(275, 222, u, v, 46, 17); o += [t(275, 22, "Aucune solution", b=1), poly([P(*p) for p in DOM], "domaine", .28), poly([P(0, 13), P(45, 13), P(45, 17), P(0, 17)], "erreur", .35), *a, t(P(22, 14.4)[0], P(22, 14.4)[1], "au moins 13", "middle"), t(275, 250, "rien de commun", k=14)]
    P, a = repere(530, 222, u, v, 46, 17); o += [t(530, 22, "Gain sans limite", b=1), poly([P(0, 0), P(45, 15), P(45, 17), P(0, 17)], "domaine", .28), *a, l([P(0, 0), P(45, 15)], "domaine", 3), *[l([P(0, g), P(min(g * 8 / 3, 45), max(0, g - 45 * 3 / 8))], "texte", 1.6, "7 5") for g in (5, 10, 15)], t(530, 250, "la droite avance sans fin", k=14)]
    ecrire("cas", 262, "Un côté entier optimal, un domaine vide, un domaine où le gain n'a pas de limite", *o)
