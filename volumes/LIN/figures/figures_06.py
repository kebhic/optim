"""Figures du chapitre 6, calculées à partir des données du texte.   python volumes/LIN/figures/figures_06.py"""
from fractions import Fraction as Fr
from itertools import combinations
from traits import *
from figures_01 import A, B, G, gain
from figures_02 import vue, point, O, J_, C_, S_, M1, M2
from figures_03 import fleche
COL = list(zip(*A)); vaut = lambda y: tuple(sum(p * q for p, q in zip(k, y)) for k in COL); cout = lambda y, b=B: sum(p * q for p, q in zip(b, y)); accepte = lambda y: all(v >= g for v, g in zip(vaut(y), G))
def offres():
    """Sommets du problème de l'acheteur : trois égalités parmi les six contraintes, en calcul exact."""
    W = [(list(k), g) for k, g in zip(COL, G)] + [([int(i == j) for j in range(3)], 0) for i in range(3)]; V = set()
    for I in combinations(range(6), 3):
        M = [[Fr(v) for v in W[i][0]] + [Fr(W[i][1])] for i in I]
        for k in range(3):
            p = next((i for i in range(k, 3) if M[i][k]), None)
            if p is None: break
            M[k], M[p] = M[p], M[k]; M[k] = [v / M[k][k] for v in M[k]]
            for i in range(3):
                if i != k: M[i] = [u - M[i][k] * v for u, v in zip(M[i], M[k])]
        else:
            y = tuple(r[3] for r in M)
            if min(y) >= 0 and accepte(y): V.add(y)
    return sorted(V)
def valeur(b): return min(cout(y, b) for y in offres())
def dual_simplexe(T, base):
    """Simplexe dual exact. T : tableau dont la dernière ligne n'a que des gains nets négatifs ou nuls."""
    T = [[Fr(v) for v in r] for r in T]; base = base[:]; L = [([r[:] for r in T], base[:], None)]
    while True:
        s = min(range(len(base)), key=lambda i: T[i][-1])
        if T[s][-1] >= 0: return L, "optimal"
        N = [j for j in range(len(T[0]) - 1) if T[s][j] < 0]
        if not N: return L, "impossible"
        k = min(N, key=lambda j: (T[-1][j] / T[s][j], j)); L[-1] = (*L[-1][:2], (s, k)); p = T[s][k]; T[s] = [v / p for v in T[s]]; base[s] = k
        for i in range(len(T)):
            if i != s: f = T[i][k]; T[i] = [u - f * v for u, v in zip(T[i], T[s])]
        L.append(([r[:] for r in T], base[:], None))
FIN = [[1, 1, 0, 2, -1, 0, 10], [0, 1, 1, -1, 1, 0, 30], [0, 1, 0, -1, 0, 1, 40], [0, -1, 0, -2, -2, 0, -220]]; BFIN = [0, 2, 5]
def ajoute(ligne, b):
    """Ajoute au dernier tableau la contrainte ligne . x <= b, écrite sans les inconnues de base."""
    r = [Fr(v) for v in ligne] + [Fr(0)] * 3 + [Fr(b)]
    for q, k in zip(FIN, BFIN): r = [u - r[k] * v for u, v in zip(r, q)] if r[k] else r
    return [q[:-1] + [0, q[-1]] for q in FIN[:3]] + [r[:-1] + [1, r[-1]]] + [FIN[3][:-1] + [0, FIN[3][-1]]], BFIN + [6]
if __name__ == "__main__":
    print("offres", [(tuple(map(str, y)), str(cout(y))) for y in offres()])
    # 1. deux côtés, un seul nombre
    P = [(160, "jus seul"), (180, "concentré seul"), (210, "sauce seule")]; Q = [((6, 0, 0), 240), ((1, 3, 0), 250), ((0, 4, 0), 280)]; assert all(accepte(y) and cout(y) == v for y, v in Q) and accepte((2, 2, 0)) and cout((2, 2, 0)) == 220 == gain((10, 0, 30)); X = lambda v: 60 + (v - 150) * 4.75
    o = [l([(X(150), 130), (X(290), 130)], w=2)] + [f'<circle cx="{X(v):.1f}" cy="130" r="8" fill="var(--domaine)"/>' + t(X(v), 158, str(v), "middle", b=1) for v, _ in P] + [f'<circle cx="{X(v):.1f}" cy="130" r="8" fill="var(--erreur)"/>' + t(X(v), 158, str(v), "middle", b=1) for _, v in Q]
    o += [t(X(180), 100, "les plans de l'usine", "middle", "domaine", 1), fleche((X(158), 78), (X(205), 78), "domaine", court=2), t(X(262), 100, "les offres acceptées", "middle", "erreur", 1), fleche((X(284), 78), (X(236), 78), "erreur", court=2), opt(X(220), 130, "220", 0, -86)]
    ecrire("rencontre", 176, "Les gains des plans montent jusqu'à 220, et les offres acceptées descendent jusqu'à 220", *o)
    # 2. le gain selon les tomates
    V = lambda u: valeur((u, 70, 80)); assert [V(u) for u in (0, 35, 40, 70, 90)] == [0, 210, 220, 280, 280]; X = lambda u: 70 + 7.1 * u; Y = lambda g: 262 - .78 * g
    o = [l([(70, 18), (70, 262), (X(93), 262)]), l([(X(35), Y(210)), (X(50), Y(300))], "texte2", 1.5, "6 5"), l([(X(0), Y(140)), (X(35), Y(210))], "texte2", 1.5, "6 5"), l([(X(70), Y(280)), (X(80), Y(300))], "texte2", 1.5, "6 5"), l([(X(25), Y(280)), (X(70), Y(280))], "texte2", 1.5, "6 5"), l([(X(0), Y(0)), (X(35), Y(210)), (X(70), Y(280)), (X(92), Y(280))], "domaine", 5)]
    o += [t(X(18), Y(66), "une tonne vaut 6"), t(X(46), Y(206), "une tonne vaut 2"), t(X(80), Y(252), "elle vaut 0", "middle"), opt(X(40), Y(220), "220", 0, 22)] + [t(X(u), 282, str(u), "middle") for u in (0, 35, 40, 70)] + [t(X(92), 306, "tonnes de tomates", "end"), t(62, Y(0) + 4, "0", "end"), t(62, Y(140) + 5, "140", "end"), t(62, Y(280) + 5, "280", "end"), t(80, 24, "gain")]
    ecrire("valeur", 316, "Le gain monte de 6 par tonne jusqu'à 35 tonnes, de 2 jusqu'à 70 tonnes, puis ne monte plus", *o)
    # 3. écarts complémentaires
    y = (2, 2, 0); x = (10, 0, 30); e = [b - sum(p * q for p, q in zip(r, x)) for r, b in zip(A, B)]; r = [v - g for v, g in zip(vaut(y), G)]; assert e == [0, 0, 40] and r == [0, 1, 0]
    def ligne(x0, y0, n, a, b, z): return t(x0, y0, n) + t(x0 + 178, y0, a, "middle", b=1) + t(x0 + 262, y0, b, "middle", b=1)
    o = [t(8, 24, "ressource", c="texte2"), t(186, 24, "reste", "middle", "texte2"), t(270, 24, "prix", "middle", "texte2"), t(414, 24, "produit", c="texte2"), t(592, 24, "surcoût", "middle", "texte2"), t(686, 24, "lots", "middle", "texte2")]
    for i in range(3):
        h = 58 + 40 * i; o += [f'<rect x="0" y="{h - 24}" width="340" height="35" fill="var(--domaine)" fill-opacity="{.4 if e[i] else .15}"/>', f'<rect x="406" y="{h - 24}" width="340" height="35" fill="var(--domaine)" fill-opacity="{.4 if r[i] else .15}"/>', t(8, h, ("tomates", "cuisson", "mise en boîte")[i]), t(186, h, str(e[i]), "middle", b=1), t(270, h, str(y[i]), "middle", b=1), t(414, h, ("jus", "concentré", "sauce")[i]), t(592, h, str(r[i]), "middle", b=1), t(686, h, str(x[i]), "middle", b=1)]
    ecrire("complementaires", 162, "Dans chaque ligne, l'un des deux nombres est nul : reste et prix d'une ressource, surcoût et lots d'un produit", *o)
    # 4. un contrat arrive
    P = vue(330, 252, 1); N = [(0, 5, 0), (30, 5, 0), (5, 5, 25), (0, 5, 27.5)]; assert all(sum(p * q for p, q in zip(k, n)) <= b for n in N for k, b in zip(A, B)) and gain((5, 5, 25)) == 215
    o = [poly([P(p) for p in q], "texte2", .1) for q in ([J_, C_, M2, M1], [S_, M1, M2])] + [l([P(a), P(b)], "texte2", 1.4, "6 5") for a, b in ((O, J_), (O, C_), (O, S_))] + [l([P(a), P(b)], "texte2", 1.4) for a, b in ((J_, C_), (C_, M2), (M2, S_), (S_, M1), (M1, J_), (M1, M2))]
    o += [poly([P(p) for p in q], "domaine", .28) for q in ([N[1], C_, M2, N[2]], [N[2], M2, N[3]])] + [l([P(p) for p in q], "domaine", 2.5) for q in ([N[0], N[1], N[2], N[3], N[0]], [N[1], C_, M2, N[2]], [M2, N[3]], [N[0], C_])]
    o += [fleche(P(M1), P(N[2]), court=10), point(P(M1), "erreur"), t(P(M1)[0] - 14, P(M1)[1] + 2, "220, interdit", "end", "erreur", 1), opt(*P(N[2]), "215", 74, -40)]
    ecrire("contrat-dual", 370, "Le contrat interdit le sommet 220 ; un seul pas mène au sommet 215", *o)
