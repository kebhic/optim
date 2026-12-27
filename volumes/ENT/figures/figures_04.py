"""Figures du chapitre 4 : deux coupes dans l'atelier, une coupe pour les dépôts, la limite qui monte.   python volumes/ENT/figures/figures_04.py"""
from fractions import Fraction as F
from traits import *
from figures_01 import LIVRER, OUVRIR
GAIN, BOIS, HEURES = (2, 5), (1, 3, 8), (2, 4, 11)
COUPES = [(1, 2, 5), (0, 1, 2)]
TRI = {"C1": (0, 2), "C4": (0, 3), "C6": (2, 3)}  # commune : ses deux dépôts dans la coupe
def sommets(K):
    """Sommets du domaine a x + b y <= c, avec x, y >= 0, dans l'ordre du tour."""
    K = [(-1, 0, 0), (0, -1, 0)] + list(K); S = set()
    for i, (a, b, c) in enumerate(K):
        for d, e, g in K[:i]:
            D = a * e - b * d
            if D:
                p = (F(c * e - b * g, D), F(a * g - c * d, D))
                if all(u * p[0] + v * p[1] <= w for u, v, w in K): S.add(p)
    from math import atan2
    x0 = sum(p[0] for p in S) / len(S); y0 = sum(p[1] for p in S) / len(S); return sorted(S, key=lambda p: atan2(p[1] - y0, p[0] - x0))
def meilleur(K, g=GAIN): return max((g[0] * p[0] + g[1] * p[1], p) for p in sommets(K))
def entiers(K): return [(x, y) for x in range(12) for y in range(12) if all(a * x + b * y <= c for a, b, c in K)]
if __name__ == "__main__":
    K = [BOIS, HEURES]; H = [F(1, 2), F(5, 2)]; assert meilleur(K) == (F(27, 2), tuple(H)) and meilleur(K + COUPES[:1]) == (F(25, 2), (0, F(5, 2))) and meilleur(K + COUPES) == (12, (1, 2)) and entiers(K) == entiers(K + COUPES)
    e = []
    for k, (ti, so) in enumerate((("Au départ", "gain 13,5"), ("x + 2y ≤ 5", "gain 12,5"), ("y ≤ 2", "gain 12"))):
        x0 = 26 + 252 * k; P = lambda p: (x0 + 37 * float(p[0]), 196 - 47 * float(p[1])); Q = K + COUPES[:k]; S = sommets(Q); g, m = meilleur(Q); m = P(m)
        if k: e.append(l([P(p) for p in sommets(K + COUPES[:k - 1])] + [P(sommets(K + COUPES[:k - 1])[0])], "texte2", 1.5, "5 4"))
        e += [poly([P(p) for p in S], "domaine", .22), l([P(p) for p in S + S[:1]], "domaine", 3)] + [f'<circle cx="{P(p)[0]:.1f}" cy="{P(p)[1]:.1f}" r="5" fill="var(--texte)"/>' for p in entiers(K)]
        e += [f'<circle cx="{m[0]:.1f}" cy="{m[1]:.1f}" r="8.5" fill="var(--{"optimum" if k == 2 else "fond"})" stroke="var(--{"suropt" if k == 2 else "erreur"})" stroke-width="3"/>', t(x0, 26, ti, b=1, k=18), t(x0, 48, so, c="texte2", k=17)] + [t(P((v, 0))[0], 220, str(v), "middle", "texte2", k=15) for v in range(6)]
    ecrire("coupe-atelier", 232, "Trois dessins du domaine : deux coupes enlèvent les solutions en fractions et gardent les treize points entiers" if len(entiers(K)) == 13 else f"Trois dessins du domaine : deux coupes enlèvent les solutions en fractions et gardent les {len(entiers(K))} points entiers", *e)
    D = {0: (380, 48), 2: (170, 300), 3: (590, 300)}; C = {"C1": (275, 174), "C4": (485, 174), "C6": (380, 300)}; e = [l([D[i], C[c]], "domaine", 3.5, "9 6") for c, v in TRI.items() for i in v]
    for i, p in D.items(): e += [f'<rect x="{p[0] - 34}" y="{p[1] - 24}" width="68" height="48" fill="var(--fond)" stroke="var(--domaine)" stroke-width="2.5"/>', f'<rect x="{p[0] - 34}" y="{p[1]}" width="68" height="24" fill="var(--domaine)" fill-opacity=".45"/>', t(p[0], p[1] + 7, f"D{i + 1}", "middle", b=1, k=20)]
    for c, p in C.items(): e += [f'<circle cx="{p[0]}" cy="{p[1]}" r="21" fill="var(--texte)"/>', t(p[0], p[1] + 6, c, "middle", "fond", 1, 17)]
    ecrire("coupe-depots", 336, "Un triangle : D1 et D3 livrent chacun une moitié de C1, D1 et D4 une moitié de C4, D3 et D4 une moitié de C6", *e)
    X = lambda k: 120 + 145 * k; Y = lambda v: 250 - (v - 23.2) * 15.5; L = [25.83, 31.83, 35, 36, 37]; N = ["aucun lien", "6 liens", "8 liens", "12 liens", "1 coupe de plus"]
    e = [l([(70, Y(37)), (735, Y(37))], "texte2", 2, "6 5"), t(70, Y(37) - 12, "le minimum : 37", c="texte2", k=17), l([(70, 250), (735, 250)], "texte", 2), l([(X(k), Y(v)) for k, v in enumerate(L)], "domaine", 3.5)]
    for k, v in enumerate(L): e += [f'<circle cx="{X(k)}" cy="{Y(v):.1f}" r="{8 if k < 4 else 9}" fill="var(--{"domaine" if k < 4 else "optimum"})"' + (' stroke="var(--suropt)" stroke-width="2"' if k == 4 else "") + '/>', t(X(k) + (10 if k < 4 else 0), Y(v) + (24 if k < 4 else 34), str(v).replace(".", ","), "start" if k < 4 else "middle", b=1, k=19), t(X(k), 276, N[k], "middle", k=16)]
    ecrire("limite-monte", 290, "La limite monte de 25,83 à 31,83, 35 et 36 avec douze liens, puis à 37 avec une coupe de plus", *e)
