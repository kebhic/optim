"""Figures du chapitre 4, calculées à partir des données du texte.   python volumes/LIN/figures/figures_04.py"""
from fractions import Fraction as Fr
from itertools import combinations
from traits import *
from figures_01 import A, B, G, gain
from figures_02 import vue, dessin, point, O, J_, C_, S_, M1, M2
from figures_03 import fleche
CONTRATS = [([0, 1, 0], ">", 5), ([1, 1, 0], ">", 15)]
def deux_phases(lignes, c):
    """lignes : (coefficients, signe, membre de droite). Colonnes : produits, écarts, surplus ; les artificielles ne sont que dans la base.
    Chaque étape contient la base, le tableau, avec ses deux dernières lignes (manque, gain), et la phase."""
    m, n = len(lignes), len(c); nx = [f"x{j + 1}" for j in range(n)]; aux, L = [], []
    lignes = [([-v for v in a], {"<": ">", ">": "<", "=": "="}[s], -b) if b < 0 else (a, s, b) for a, s, b in lignes]
    for i, (a, s, b) in enumerate(lignes):
        if s == "<": aux.append((f"e{sum(z[0] == 'e' for z, _, _ in aux) + 1}", i, 1))
    for i, (a, s, b) in enumerate(lignes):
        if s == ">": aux.append((f"s{sum(z[0] == 's' for z, _, _ in aux) + 1}", i, -1))
    noms = nx + [z for z, _, _ in aux]; T, base, na = [], [], 0
    for i, (a, s, b) in enumerate(lignes):
        T.append([Fr(v) for v in a] + [Fr(q if k == i else 0) for _, k, q in aux] + [Fr(b)])
        if s == "<": base.append(next(z for z, k, _ in aux if k == i))
        else: na += 1; base.append(f"a{na}")
    T.append([sum(T[i][j] for i in range(m) if base[i][0] == "a") for j in range(len(noms) + 1)]); T.append([Fr(v) for v in c] + [Fr(0)] * (len(aux) + 1)); ph = 1; F = lambda: L.append((base[:], [t_[:] for t_ in T], ph)); F()
    for _ in range(60):
        z = T[m] if ph == 1 else T[m + 1]; N = [j for j in range(len(noms)) if z[j] > 0]
        if ph == 1 and (T[m][-1] == 0 or not N):
            if T[m][-1] > 0: return noms, L, "impossible"
            ph = 2; L[-1] = (*L[-1][:2], 2); continue
        if not N: return noms, L, "optimal"
        e = min(N, key=lambda j: (-z[j], j)); R = [(T[i][-1] / T[i][e], base[i][0] != "a", i) for i in range(m) if T[i][e] > 0]
        if not R: return noms, L, "sans limite"
        i = min(R)[2]; p = T[i][e]; T[i] = [v / p for v in T[i]]; base[i] = noms[e]
        for q in range(m + 2):
            if q != i: f = T[q][e]; T[q] = [u - f * v for u, v in zip(T[q], T[i])]
        F()
def lire(etape, n=3): return tuple(next((etape[1][i][-1] for i, z in enumerate(etape[0]) if z == f"x{j + 1}"), Fr(0)) for j in range(n))
def latex(noms, etape, manque=True, pivot=None):
    f = lambda v: str(v) if v.denominator == 1 else (("-" if v < 0 else "") + r"\frac{%d}{%d}" % (abs(v.numerator), v.denominator)); g = lambda z: f"{z[0]}_{z[1]}"; base, T, _ = etape; m = len(base)
    q = [[(r"\mathbf{%s}" % f(v)) if pivot == (base[i] if i < m else "", noms[j] if j < len(noms) else "") else f(v) for j, v in enumerate(r)] for i, r in enumerate(T)]
    return r"$$\begin{array}{c|" + "c" * len(noms) + "|c}&" + "&".join(map(g, noms)) + r"&\\\hline " + r"\\".join("&".join([g(z)] + r) for z, r in zip(base, q)) + r"\\\hline " + (r"\text{manque}&" + "&".join(q[m]) + r"\\" if manque else "") + r"\text{gain}&" + "&".join(q[m + 1]) + r"\end{array}$$"
def amende(M):
    """Meilleur plan quand chaque lot manquant coûte M : essai de tous les sommets utiles, par le solveur exact des deux phases."""
    L = [(list(a) + [0, 0], "<", b) for a, b in zip(A, B)] + [([0, 1, 0, 1, 0], ">", 5), ([1, 1, 0, 0, 1], ">", 15)]; n, E, s = deux_phases(L, [*G, -M, -M]); return lire(E[-1], 5)
if __name__ == "__main__":
    noms, L, s = deux_phases([(a, "<", b) for a, b in zip(A, B)] + CONTRATS, G); ch = [lire(e) for e in L]; assert ch == [(0, 0, 0), (0, 5, 0), (10, 5, 0), (10, 5, 20)] and [int(e[1][5][-1]) for e in L] == [20, 10, 0, 0] and gain(ch[-1]) == 205 and s == "optimal"
    # 1. le solide et les contrats
    P = vue(330, 252, 1); W = [(r, b) for r, b in zip(A, B)] + [((-1, 0, 0), 0), ((0, -1, 0), 0), ((0, 0, -1), 0), ((0, -1, 0), -5), ((-1, -1, 0), -15)]; V = set()
    def croise(I):
        M = [[Fr(v) for v in W[i][0]] + [Fr(W[i][1])] for i in I]
        for k in range(3):
            p = next((i for i in range(k, 3) if M[i][k]), None)
            if p is None: return None
            M[k], M[p] = M[p], M[k]; M[k] = [v / M[k][k] for v in M[k]]
            for i in range(3):
                if i != k: M[i] = [u - M[i][k] * v for u, v in zip(M[i], M[k])]
        return tuple(r[3] for r in M)
    for I in combinations(range(len(W)), 3):
        x = croise(I)
        if x and all(sum(a * v for a, v in zip(r, x)) <= b for r, b in W): V.add(x)
    serre = lambda x: {i for i, (r, b) in enumerate(W) if sum(a * v for a, v in zip(r, x)) == b}; E = [(u, v) for u, v in combinations(sorted(V), 2) if len(serre(u) & serre(v)) >= 2]
    face = lambda i: sorted((x for x in V if i in serre(x)), key=lambda x: __import__("math").atan2(P(x)[1] - sum(P(y)[1] for y in V if i in serre(y)) / len([y for y in V if i in serre(y)]), P(x)[0] - sum(P(y)[0] for y in V if i in serre(y)) / len([y for y in V if i in serre(y)])))
    print("sommets avec contrats", [tuple(map(str, x)) for x in sorted(V)]); o = [poly([P(p) for p in q], "texte2", .1) for q in ([J_, C_, M2, M1], [S_, M1, M2])] + [l([P(a), P(b)], "texte2", 1.4, "6 5") for a, b in ((O, J_), (O, C_), (O, S_))] + [l([P(a), P(b)], "texte2", 1.4) for a, b in ((J_, C_), (C_, M2), (M2, S_), (S_, M1), (M1, J_), (M1, M2))]
    o += [poly([P(p) for p in face(i)], "domaine", .22) for i in (0, 1, 7) if len(face(i)) > 2] + [l([P(a), P(b)], "domaine", 2.5) for a, b in E]; q = [P(p) for p in ch]; o += [fleche(a, b, "erreur" if k < 2 else "texte", 3.5, 8 if k == 0 else 11) for k, (a, b) in enumerate(zip(q, q[1:]))]
    o += [point(q[0], "erreur"), point(q[1], "erreur"), point(q[2]), t(q[0][0] - 12, q[0][1] - 8, "départ interdit", "end", "erreur", 1), t(q[2][0] + 14, q[2][1] + 19, "un vrai plan", b=1), opt(*q[3], "205", 70, -52)]
    ecrire("contrats", 370, "Les contrats ne gardent qu'une partie du solide ; on y entre en deux pas, puis on monte jusqu'à 205", *o)
    # 2. ce qui manque
    o = []; X0 = 210; f = 22; R = (("Départ : (0, 0, 0)", 5, 10, 5), ("Pas 1 : (0, 5, 0)", 0, 10, 0), ("Pas 2 : (10, 5, 0)", 0, 0, 0))
    D = [(max(0, 5 - x[1]), max(0, 15 - x[0] - x[1])) for x in ch[:3]]; assert D == [(5, 15), (0, 10), (0, 0)]
    for k, ((n, *_), (u, v)) in enumerate(zip(R, D)): y = 14 + 56 * k; o += [t(X0 - 12, y + 25, n, "end")] + ([f'<rect x="{X0}" y="{y}" width="{float(u) * f}" height="38" fill="var(--erreur)" fill-opacity=".55"/>', t(X0 + float(u) * f / 2, y + 25, str(u), "middle", b=1)] if u else []) + ([f'<rect x="{X0 + float(u) * f}" y="{y}" width="{float(v) * f}" height="38" fill="var(--texte2)" fill-opacity=".45"/>', t(X0 + (float(u) + float(v) / 2) * f, y + 25, str(v), "middle", b=1)] if v else []) + ([] if u + v else [t(X0 + 4, y + 25, "rien ne manque : c'est un vrai plan", b=1, c="domaine")])
    o += [f'<rect x="{X0}" y="190" width="20" height="16" fill="var(--erreur)" fill-opacity=".55"/>', t(X0 + 28, 203, "1er contrat"), f'<rect x="{X0 + 150}" y="190" width="20" height="16" fill="var(--texte2)" fill-opacity=".45"/>', t(X0 + 178, 203, "2e contrat")]
    ecrire("manque", 216, "Le manque total passe de 20 à 10, puis à 0", *o)
    # 3. les deux phases
    bo = lambda x, y, w, a, b_="", c="domaine", op=.3: f'<rect x="{x}" y="{y}" width="{w}" height="60" fill="var(--{c})" fill-opacity="{op}"/>' + t(x + w / 2, y + (26 if b_ else 36), a, "middle", "suropt" if c == "optimum" else "texte", 1) + (t(x + w / 2, y + 47, b_, "middle", "suropt" if c == "optimum" else "texte") if b_ else "")
    o = [bo(4, 20, 202, "Phase 1", "réduire le manque"), fleche((206, 50), (312, 50), court=8), bo(312, 20, 206, "Phase 2", "augmenter le gain"), fleche((518, 50), (600, 50), court=8), bo(600, 20, 156, "meilleur plan", "", "optimum", 1), t(259, 14, "manque 0", "middle", "domaine", 1), fleche((105, 80), (105, 158), "erreur", court=8), t(118, 124, "manque positif", c="erreur", b=1), bo(4, 158, 202, "aucun plan", "et l'on sait pourquoi", "erreur"), fleche((415, 80), (415, 158), "texte2", court=8), t(428, 124, "rien n'arrête la montée", c="texte2"), bo(312, 158, 206, "gain sans limite", "une règle est oubliée", "texte2", .22)]
    ecrire("phases", 226, "La phase 1 réduit le manque ; s'il reste positif, aucun plan n'existe ; sinon, la phase 2 augmente le gain", *o)
    # 4. l'amende
    assert amende(Fr(1, 2)) == (10, 0, 30, 5, 5) and amende(Fr(3, 2)) == (5, 5, 25, 0, 5) and amende(3) == (10, 5, 20, 0, 0); X = lambda M: 84 + 168 * M; Y = lambda q: 266 - 17 * q
    o = [l([(84, 36), (84, 266), (X(3.85), 266)]), l([(X(0), Y(10)), (X(1), Y(10))], "erreur", 5), l([(X(1), Y(5)), (X(2), Y(5))], "erreur", 5), l([(X(2), Y(0)), (X(3.8), Y(0))], "domaine", 6), l([(X(1), Y(10)), (X(1), Y(0))], "texte2", 1.3, "5 5"), l([(X(2), Y(5)), (X(2), Y(0))], "texte2", 1.3, "5 5")]
    o += [t(X(.5), Y(10) - 14, "gain 220", "middle", b=1), t(X(1.5), Y(5) - 14, "gain 215", "middle", b=1), opt(X(2.9), Y(0), "205, contrats respectés", 0, -52)] + [t(X(k), 286, str(k), "middle") for k in range(4)] + [t(74, Y(k) + 5, str(k), "end") for k in (0, 5, 10)] + [t(X(3.85), 312, "amende par lot manquant, M", "end"), t(76, 24, "lots manquants", "start")]
    ecrire("amende", 322, "Avec une amende inférieure à 1, il manque 10 lots ; entre 1 et 2, il en manque 5 ; au-dessus de 2, les contrats sont respectés", *o)
