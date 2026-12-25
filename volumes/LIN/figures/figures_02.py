"""Figures du chapitre 2, calculées à partir des données du texte.   python volumes/LIN/figures/figures_02.py"""
from itertools import combinations
from fractions import Fraction as Fr
from traits import *
from figures_01 import A, B, G, gain
NOM = ("x₁", "x₂", "x₃", "e₁", "e₂", "e₃")
def resoudre(J, b=B):
    """Solution de base pour les trois inconnues J ; None si les colonnes sont dépendantes. Calcul exact."""
    M = [[Fr(A[i][j]) if j < 3 else Fr(int(j - 3 == i)) for j in J] + [Fr(b[i])] for i in range(3)]
    for k in range(3):
        p = next((i for i in range(k, 3) if M[i][k]), None)
        if p is None: return None
        M[k], M[p] = M[p], M[k]; M[k] = [v / M[k][k] for v in M[k]]
        for i in range(3):
            if i != k: M[i] = [u - M[i][k] * v for u, v in zip(M[i], M[k])]
    x = [Fr(0)] * 6
    for j, r in zip(J, M): x[j] = r[3]
    return x
def choix(b=B): return [(J, resoudre(J, b)) for J in combinations(range(6), 3)]
def sommets(b=B):
    S = {}
    for J, x in choix(b):
        if x and min(x) >= 0: S.setdefault(tuple(int(v) if v.denominator == 1 else v for v in x[:3]), []).append(J)
    return S
def vue(x0, y0, f):
    """Projection : le jus vient vers nous à gauche, le concentré va à droite, la sauce monte."""
    return lambda p: (x0 - 4.3 * f * p[0] + 12.2 * f * p[1], y0 + 2.5 * f * p[0] + 2.0 * f * p[1] - 6.1 * f * p[2])
O, J_, C_, S_, M1, M2 = (0, 0, 0), (40, 0, 0), (0, 20, 0), (0, 0, 35), (10, 0, 30), (0, 10, 20)
def solide(P, faces, sommets_):
    """Deux faces visibles de face ; les arêtes qui partent de l'origine sont derrière, en pointillé."""
    e = {frozenset(a) for F in faces for a in zip(F, F[1:] + F[:1])}
    return [poly([P(p) for p in F], "domaine", a) for F, a in zip(faces, (.3, .55))] + [l([P(O), P(q)], "texte2", 1.4, "6 5") for q in sommets_] + [l([P(p) for p in a], "domaine", 3) for a in sorted(map(sorted, e))]
dessin = lambda P: solide(P, ([J_, C_, M2, M1], [S_, M1, M2]), (J_, C_, S_))
point = lambda p, c="texte", r=6: f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="var(--{c})"/>'
if __name__ == "__main__":
    assert set(sommets()) == {O, J_, C_, S_, M1, M2} and sorted(map(gain, sommets())) == [0, 160, 180, 210, 210, 220]
    # 1. le solide des plans
    P = vue(330, 252, 1); o = dessin(P); E = {O: (12, -10, "start", "(0, 0, 0) : 0"), J_: (-12, 6, "end", "jus seul : 160"), C_: (12, 5, "start", "concentré seul : 180"), S_: (0, -14, "middle", "sauce seule : 210"), M2: (14, -4, "start", "(0, 10, 20) : 210")}
    for p, (dx, dy, a, s) in E.items(): assert s.split(": ")[1] == str(gain(p)); q = P(p); o += [point(q), t(q[0] + dx, q[1] + dy, s, a, b=int(p != O))]
    q = P(M1); o += [opt(*q, "(10, 0, 30) : 220", -118, -40)]; ecrire("solide", 370, "Le solide des plans de la conserverie a six sommets ; le meilleur, (10, 0, 30), rapporte 220", *o)
    # 2. les vingt choix
    L = choix(); assert (sum(x is None for _, x in L), sum(bool(x) and min(x) < 0 for _, x in L), sum(bool(x) and min(x) >= 0 for _, x in L)) == (2, 12, 6); o = []; L.sort(key=lambda c: (0 if c[1] and min(c[1]) >= 0 else 1 if c[1] else 2, -gain(c[1][:3]) if c[1] else 0))
    for k, (J, x) in enumerate(L):
        X, Y = 6 + 150 * (k % 5), 8 + 66 * (k // 5); nul = ", ".join(NOM[j] for j in range(6) if j not in J); bon = x and min(x) >= 0; best = bon and gain(x[:3]) == 220
        o += [f'<rect x="{X}" y="{Y}" width="142" height="58" fill="var(--{"optimum" if best else "domaine" if bon else "texte2"})" fill-opacity="{1 if best else .6 if bon else .14}"/>', t(X + 71, Y + 24, nul, "middle", "suropt" if best else "texte", 1), t(X + 71, Y + 46, f"gain {gain(x[:3])}" if bon else "impossible" if x else "pas de solution", "middle", "suropt" if best else "texte" if bon else "texte2")]
    ecrire("choix", 274, "Vingt façons de choisir trois inconnues nulles : six donnent un plan, douze sont impossibles, deux n'ont pas de solution unique", *o)
    # 3. la marche vers un sommet
    o = dessin(P); a, b, c = (10, 5, 20), (5, 5, 25), M1; assert (gain(a), gain(b), gain(c)) == (205, 215, 220)
    pa, pb, pc = P(a), P(b), P(c); o += [l([pa, pb, pc], "texte", 3.5), point(pa, "texte", 7), point(pb, "texte", 7), t(pa[0] - 14, pa[1] + 14, "205", "end", b=1), t(pb[0] + 14, pb[1] + 2, "215", b=1), opt(*pc, "sommet : 220", -110, -40)]
    ecrire("marche", 370, "D'un plan qui rapporte 205, on marche vers un plan à 215, puis vers le sommet à 220", *o)
    # 4. la dégénérescence
    b6 = (40, 60, 80); D = sommets(b6); assert set(D) == {O, J_, C_, (0, 0, 30), (20, 0, 20)} and len(D[C_]) == 4 and len(sommets()[C_]) == 1
    P1, P2 = vue(196, 190, .66), vue(566, 190, .66); S6, N = (0, 0, 30), (20, 0, 20); o = dessin(P1) + [point(P1(p), "texte", 5) for p in (O, J_, S_, M1)] + [point(P1(C_), "erreur", 7), point(P1(M2), "erreur", 7)]
    o += solide(P2, ([J_, C_, N], [S6, N, C_]), (J_, C_, S6)) + [point(P2(p), "texte", 5) for p in (O, J_, S6, N)] + [point(P2(C_), "erreur", 8)]
    o += [t(196, 22, "70 heures de cuisson", "middle", b=1), t(566, 22, "60 heures de cuisson", "middle", b=1), t(196, 282, "deux sommets voisins", "middle", "erreur", 1), t(566, 282, "un seul point, quatre choix", "middle", "erreur", 1)]
    ecrire("degenere", 294, "Quand la cuisson passe de 70 à 60 heures, deux sommets se confondent en un seul", *o)
