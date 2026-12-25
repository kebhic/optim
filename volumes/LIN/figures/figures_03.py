"""Figures du chapitre 3, calculées à partir des données du texte.   python volumes/LIN/figures/figures_03.py"""
from fractions import Fraction as Fr
from math import cos, sin, pi
from traits import *
from figures_01 import A, B, G, gain
from figures_02 import vue, dessin, point, O, J_, C_, S_, M1, M2
def simplexe(A, b, c, regle="dantzig", premier=None, borne=40):
    """Méthode des tableaux, en calcul exact. Renvoie la liste des étapes (base, valeurs, gains nets, gain), et l'issue."""
    m, n = len(A), len(c); T = [[Fr(v) for v in A[i]] + [Fr(int(i == j)) for j in range(m)] + [Fr(b[i])] for i in range(m)] + [[Fr(v) for v in c] + [Fr(0)] * (m + 1)]; base = list(range(n, n + m)); L = []; vues = set()
    for k in range(borne):
        L.append((tuple(base), [t_[-1] for t_ in T[:m]], T[m][:-1], -T[m][-1], [t_[:] for t_ in T]))
        if frozenset(base) in vues: return L, "cycle"
        vues.add(frozenset(base)); N = [j for j in range(n + m) if T[m][j] > 0]
        if not N: return L, "optimal"
        e = premier if premier is not None and k == 0 else min(N) if regle == "bland" else min(N, key=lambda j: (-T[m][j], j)); R = [(T[i][-1] / T[i][e], base[i], i) for i in range(m) if T[i][e] > 0]
        if not R: return L, "sans limite"
        i = min(R)[2]; p = T[i][e]; T[i] = [v / p for v in T[i]]; base[i] = e
        for q in range(m + 1):
            if q != i: f = T[q][e]; T[q] = [u - f * v for u, v in zip(T[q], T[i])]
    return L, "arrêt"
def plan(etape, n): x = [Fr(0)] * n; [x.__setitem__(j, v) for j, v in zip(etape[0], etape[1]) if j < n]; return tuple(x)
CYC = ([[Fr(1, 2), Fr(-11, 2), Fr(-5, 2), 9], [Fr(1, 2), Fr(-3, 2), Fr(-1, 2), 1], [1, 0, 0, 0]], [0, 0, 1], [10, -57, -9, -24])
KM = ([[1, 0, 0], [4, 1, 0], [8, 4, 1]], [5, 25, 125], [4, 2, 1])
def fleche(a, b, c="texte", w=3.5, court=12):
    d = ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** .5; u = ((b[0] - a[0]) / d, (b[1] - a[1]) / d); p = (a[0] + u[0] * court, a[1] + u[1] * court); q = (b[0] - u[0] * court, b[1] - u[1] * court); r = (q[0] - u[0] * 11, q[1] - u[1] * 11)
    return l([p, r], c, w) + poly([q, (r[0] - u[1] * 6.5, r[1] + u[0] * 6.5), (r[0] + u[1] * 6.5, r[1] - u[0] * 6.5)], c)
if __name__ == "__main__":
    # 1. le chemin du simplexe
    L, s = simplexe(A, B, G); ch = [plan(e, 3) for e in L]; assert ch == [O, C_, M2, M1] and [e[3] for e in L] == [0, 180, 210, 220] and s == "optimal"
    L2, _ = simplexe(A, B, G, premier=2); assert [plan(e, 3) for e in L2] == [O, S_, M1]
    P = vue(330, 252, 1); o = dessin(P); q = [P(p) for p in ch]; o += [fleche(a, b) for a, b in zip(q, q[1:])] + [fleche(P(O), P(S_), "texte2", 2.5), fleche(P(S_), P(M1), "texte2", 2.5, 10)]
    for k, (a, b, dx, dy) in enumerate(zip(q, q[1:], (6, 32, -4), (24, -4, 24)), 1): X, Y = (a[0] + b[0]) / 2 + dx, (a[1] + b[1]) / 2 + dy; o += [f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="13" fill="var(--texte)"/>', t(X, Y + 5.5, str(k), "middle", "fond", 1)]
    o += [point(P(O)), point(P(S_)), point(P(M2)), point(P(C_)), t(P(O)[0] - 12, P(O)[1] - 8, "0", "end", b=1), t(P(C_)[0] + 14, P(C_)[1] + 5, "180", b=1), t(P(M2)[0] + 14, P(M2)[1] - 4, "210", b=1), t(P(S_)[0], P(S_)[1] - 14, "210", "middle", b=1), opt(*P(M1), "220", -76, -36)]
    ecrire("chemin", 370, "Le chemin du simplexe passe par les gains 0, 180, 210 et 220 ; un chemin plus court passe par la sauce", *o)
    # 2. la première ressource épuisée
    o = []; X0 = 150; f = 19.5; R = [Fr(b, r[1]) for b, r in zip(B, A)]; assert min(R) == 20
    for k, (n, v, u, b) in enumerate(zip(("Tomates", "Cuisson", "Mise en boîte"), R, (2, 3, 3), B)): y = 12 + 58 * k; o += [t(X0 - 12, y + 25, n, "end"), f'<rect x="{X0}" y="{y}" width="{float(v) * f:.1f}" height="39" fill="var(--{"erreur" if v == 20 else "domaine"})" fill-opacity="{.45 if v == 20 else .4}"/>', t(X0 + 12, y + 25, f"{b} ÷ {u} = {f'{float(v):.1f}'.replace('.', ',') if v.denominator > 1 else v} lots", b=1)]
    o += [l([(X0 + 20 * f, 6), (X0 + 20 * f, 184)], "texte", 2, "6 5"), t(X0 + 20 * f, 204, "on s'arrête à 20", "middle", b=1)]; ecrire("quotients", 214, "Les tomates permettent 20 lots de concentré, la cuisson 23,3 et la mise en boîte 26,7 : on s'arrête à 20", *o)
    # 3. le cube où l'on visite tout
    L, s = simplexe(*KM); assert len(L) == 8 and s == "optimal" and [e[3] for e in L] == [0, 20, 30, 50, 75, 95, 105, 125]; assert len(simplexe(*KM, premier=2)[0]) == 2
    bits = [tuple(int(v > 0) for v in plan(e, 3)) for e in L]; assert len(set(bits)) == 8; Q = lambda b: (190 + 250 * b[0] + 130 * b[1], 262 - 74 * b[1] - 150 * b[2]); o = []
    from itertools import product
    for a in product((0, 1), repeat=3):
        for k in range(3):
            if not a[k]: b = tuple(v + (i == k) for i, v in enumerate(a)); o.append(l([Q(a), Q(b)], "texte2", 1.6))
    q = [Q(b) for b in bits]; o += [fleche(a, b, court=13) for a, b in zip(q, q[1:])]; D = {0: (-16, 6, "end"), 1: (0, 28, "middle"), 2: (16, 6, "start"), 3: (-14, -10, "end"), 4: (0, -16, "middle"), 5: (16, 6, "start"), 6: (-14, -14, "end")}
    o += [point(p, "texte", 7) for p in q[:-1]] + [t(q[k][0] + dx, q[k][1] + dy, str(L[k][3]), a, b=1) for k, (dx, dy, a) in D.items()] + [opt(*q[-1], "125", -58, -14)]; ecrire("cube", 306, "Le simplexe visite les huit sommets du cube, avec les gains 0, 20, 30, 50, 75, 95, 105 et 125", *o)
    # 4. tourner en rond
    L, s = simplexe(*CYC); assert s == "cycle" and len(L) == 7 and all(e[3] == 0 for e in L); Lb, sb = simplexe(*CYC, regle="bland"); assert sb == "optimal" and len(Lb) == 8 and Lb[-1][3] == 1 and [frozenset(e[0]) for e in Lb[:6]] == [frozenset(e[0]) for e in L[:6]]
    N = ("x₁", "x₂", "x₃", "x₄", "e₁", "e₂", "e₃"); nom = lambda e: ", ".join(N[j] for j in sorted(e[0]) if j != 6); C = [(226 + 172 * cos(pi * (k + 1) / 3), 150 + 122 * sin(pi * (k + 1) / 3)) for k in range(6)]; o = []
    bo = lambda x, y, s1, c="domaine", w=84, op=.3: f'<rect x="{x - w / 2:.1f}" y="{y - 19:.1f}" width="{w}" height="38" fill="var(--{c})" fill-opacity="{op}"/>' + t(x, y + 5.5, s1, "middle", "suropt" if c == "optimum" else "texte", 1)
    o += [fleche(C[k], C[(k + 1) % 6], "erreur", 3, 52 if k in (0, 3) else 34) for k in range(6)] + [bo(*C[k], nom(L[k])) for k in range(6)] + [t(226, 146, "gain 0", "middle", "erreur", 1), t(226, 166, "à chaque étape", "middle", "erreur")]
    Z = [(570, 150), (570, 256)]; o += [fleche(C[5], Z[0], "domaine", 3, 46), t(486, 112, "règle de Bland", "middle", "domaine", 1), t(312, 298, "départ", "middle"), bo(*Z[0], nom(Lb[6])), bo(*Z[1], nom(Lb[7]), "optimum", 118, 1), fleche(Z[0], Z[1], "domaine", 3, 24), t(640, 261, "gain 1", b=1)]
    ecrire("cycle", 310, "Six bases se suivent avec un gain nul, puis on revient au départ ; la règle de Bland en sort et trouve le gain 1", *o)
