"""Figures du chapitre 4 : les durées incertaines de la crèche.   python volumes/PRJ/figures/figures_04.py"""
from math import erf, exp, gamma, pi, sqrt
import numpy as np
from figures_03 import *
TROIS = dict(A=(2, 3, 4), B=(3, 4, 8), C=(7, 8, 12), D=(1, 2, 3), E=(4, 6, 11), F=(3, 5, 10), G=(3, 3, 3), H=(1, 2, 3), I=(3, 4, 5), J=(1, 1, 1))
def moy(g=TROIS): return {x: (a + 4 * m + b) / 6 for x, (a, m, b) in g.items()}
def var(g=TROIS): return {x: ((b - a) / 6) ** 2 for x, (a, m, b) in g.items()}
def phi(z): return .5 * (1 + erf(z / sqrt(2)))
def chemin(c, g=TROIS): """Moyenne et écart-type d'un chemin, par la règle de PERT."""; return sum(moy(g)[x] for x in c), sqrt(sum(var(g)[x] for x in c))
def formes(a, m, b): return 1 + 4 * (m - a) / (b - a), 1 + 4 * (b - m) / (b - a)
def tirer(n, g=TROIS, graine=1, av=AVANT):
    """Tire n projets : longueur de chaque chemin."""
    r = np.random.default_rng(graine); d = {x: np.full(n, float(a)) if a == b else a + (b - a) * r.beta(*formes(a, m, b), n) for x, (a, m, b) in g.items()}
    return {c: sum(d[x] for x in c) for c in chemins(av)}
if __name__ == "__main__":
    L = tirer(1_000_000); D = np.max(list(L.values()), 0); mu, sg = chemin("ABCHJ"); assert mu == 19 and round(sg, 2) == 1.27
    f = lambda x: exp(-((x - mu) / sg) ** 2 / 2) / sg / sqrt(2 * pi)
    # les trois durées de l'autorisation
    a, m, b = TROIS["B"]; p, q = formes(a, m, b); de = lambda x: gamma(p + q) / gamma(p) / gamma(q) * ((x - a) / 5) ** (p - 1) * ((b - x) / 5) ** (q - 1) / 5
    X = lambda x: 60 + 640 * (x - 2.5) / 6; Y = lambda y: 236 - 420 * y; z = [a + 5 * i / 200 for i in range(1, 200)]; o = [poly([(X(a), Y(0))] + [(X(x), Y(de(x))) for x in z] + [(X(b), Y(0))], "domaine", .25), l([(X(a), Y(0))] + [(X(x), Y(de(x))) for x in z] + [(X(b), Y(0))], "domaine", 3), l([(X(2.5), Y(0)), (X(8.5), Y(0))], "texte2", 1.5)]
    o += [t(X(k), 258, str(k), "middle") for k in range(3, 9)] + [t(X(3), 284, "optimiste", "middle", b=1), t(X(8), 284, "pessimiste", "middle", b=1), l([(X(4), Y(de(4))), (X(4), Y(0))], "texte", 2), t(X(4) - 10, 30, "la plus probable : 4", "end", b=1), l([(X(4) - 6, 34), (X(4), Y(de(4)))], "texte2", 1.2), l([(X(4.5), Y(de(4.5))), (X(4.5), Y(0))], "erreur", 2.5, "6 4"), t(X(4.5) + 34, 56, "moyenne : 4,5", c="erreur", b=1), l([(X(4.5) + 30, 58), (X(4.5) + 2, Y(de(4.5)))], "erreur", 1.2)]
    ecrire("trois-durees", 296, "Courbe des durées possibles de l’autorisation, entre 3 et 8 semaines, la plus probable 4, la moyenne 4,5", *o)
    # la loi normale du chemin critique
    X = lambda x: 60 + 640 * (x - 14.5) / 9; Y = lambda y: 240 - 620 * y; z = [14.5 + 9 * i / 180 for i in range(181)]; u = [x for x in z if x <= 20]
    o = [poly([(X(14.5), Y(0))] + [(X(x), Y(f(x))) for x in u] + [(X(20), Y(0))], "domaine", .3), l([(X(x), Y(f(x))) for x in z], "domaine", 3), l([(X(14.5), Y(0)), (X(23.5), Y(0))], "texte2", 1.5)] + [t(X(k), 262, str(k), "middle") for k in range(15, 24)] + [l([(X(19), Y(f(19))), (X(19), Y(0))], "texte", 2, "6 4"), l([(X(20), Y(f(20))), (X(20), Y(0))], "erreur", 3), t(X(19), 36, "moyenne : 19", "middle", b=1), t(X(18.35), 180, "78 %", "middle", "texte", 1, 24), t(X(20.5), 116, "date promise : 20", c="erreur", b=1), t(380, 288, "durée du chemin critique, en semaines", "middle", "texte2")]
    ecrire("cloche", 300, "Loi normale de moyenne 19 et d’écart-type 1,27 ; l’aire à gauche de 20 vaut 78 %", *o)
    # la simulation
    h, e = np.histogram(D, np.arange(14.5, 24.01, .25), density=True); Y = lambda y: 240 - 620 * y
    X = lambda x: 60 + 640 * (x - 14.5) / 9.5; o = [f'<rect x="{X(v) + .7:.1f}" y="{Y(k):.1f}" width="{X(.25) - X(0) - 1.4:.1f}" height="{240 - Y(k):.1f}" fill="var(--domaine)" fill-opacity=".55"/>' for v, k in zip(e, h) if k > .0005] + [l([(X(x), Y(f(x))) for x in [14.5 + 9.5 * i / 190 for i in range(191)]], "erreur", 3), l([(X(14.5), Y(0)), (X(24), Y(0))], "texte2", 1.5)] + [t(X(k), 262, str(k), "middle") for k in range(15, 25)] + [t(X(20.4), 60, "courbe : calcul PERT", c="erreur", b=1), t(X(20.4), 84, "barres : simulation", c="domaine", b=1), t(380, 288, "durée du projet, en semaines", "middle", "texte2")]
    ecrire("simulation", 300, "Histogramme d’un million de projets simulés, un peu décalé à droite de la loi normale de PERT", *o)
    # la chance d'être critique
    k = np.max(list(L.values()), 0) - 1e-9; I = {x: sum((v >= k) for c, v in L.items() if x in c).mean() for x in AVANT}; o = []
    for i, x in enumerate(AVANT): y = 14 + 29 * i; pc = 100 * I[x]; o += [t(44, y + 16, x, "end", b=1), f'<rect x="60" y="{y}" width="{max(1.5, 5.6 * pc):.1f}" height="22" fill="var(--domaine)" fill-opacity="{1 if pc > 50 else .55}"/>', t(68 + 5.6 * pc, y + 16, ("moins de 1 %" if 0 < pc < .95 else "plus de 99 %" if 99 < pc < 99.99 else f"{pc:.0f} %"), b=1)]
    ecrire("souvent", 312, "Part des tirages où chaque tâche est critique : A et J toujours, B presque toujours, C et H 89 %, F et G 11 %", *o)
    # quelle date annoncer
    X = lambda x: 90 + 88 * (x - 17); Y = lambda y: 260 - 230 * y; z = [17 + 7 * i / 140 for i in range(141)]; S = np.sort(D); g = lambda x: np.searchsorted(S, x) / len(S); q9 = np.quantile(D, .9)
    o = [l([(X(17), Y(v / 5)), (X(24), Y(v / 5))], "filet", 1.2) for v in range(6)] + [t(80, Y(v / 5) + 5, f"{20 * v} %", "end") for v in range(6)] + [t(X(v), 284, str(v), "middle") for v in range(17, 25)] + [l([(X(x), Y(phi((x - mu) / sg))) for x in z], "erreur", 2.5, "7 5"), l([(X(x), Y(g(x))) for x in z], "domaine", 3.5), l([(X(17), Y(.9)), (X(q9), Y(.9)), (X(q9), Y(0))], "texte", 1.8), f'<circle cx="{X(q9):.1f}" cy="{Y(.9):.1f}" r="6" fill="var(--texte)"/>', t(X(17) + 8, Y(.9) - 8, "90 %", b=1), t(X(q9) + 10, Y(.12), "presque 21", b=1), t(X(21.7), Y(.62), "trait plein : simulation", c="domaine", b=1), t(X(21.7), Y(.5), "pointillé : PERT", c="erreur", b=1), t(X(20.5), 310, "date annoncée, en semaines", "middle", "texte2")]
    ecrire("annoncer", 322, "Chance de tenir la date selon la date annoncée ; 90 % à presque 21 semaines", *o)
