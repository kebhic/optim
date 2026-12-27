"""Figures du chapitre 2 : la limite faible, la limite forte et les formulations.   python volumes/ENT/figures/figures_02.py"""
from fractions import Fraction as F
from traits import *
from figures_01 import CHOIX, LIVRER, OUVRIR, cout
PRIX = [4, 9, 6, 3, 9, 5]
def faible(M=6, D=range(4), f=OUVRIR, c=LIVRER):
    """Limite avec un lien par dépôt : (limite, dépôt choisi par commune, y)."""
    n = len(c[0]); q = [min(D, key=lambda i: c[i][j] + F(f[i], M)) for j in range(n)]
    return sum(c[i][j] + F(f[i], M) for j, i in enumerate(q)), q, [F(q.count(i), M) for i in range(len(f))]
def gains(v, c=LIVRER): return [[max(0, p - x) for p, x in zip(v, l_)] for l_ in c]
def permis(v, f=OUVRIR, c=LIVRER): return all(sum(g) <= k for g, k in zip(gains(v, c), f))
DEMI = [F(1, 2), 0, F(1, 2), F(1, 2)]
def remplir(y, c=LIVRER):
    """Meilleures livraisons quand x_ij <= y_i : {(i, j): part}."""
    x = {}
    for j in range(len(c[0])):
        r = F(1)
        for i in sorted(range(len(y)), key=lambda i: c[i][j]):
            q = min(r, y[i])
            if q: x[i, j] = q; r -= q
        assert r == 0
    return x
def valeur(x, y): return sum(a * b for a, b in zip(OUVRIR, y)) + sum(q * LIVRER[i][j] for (i, j), q in x.items())
def voisins(S):
    """Ajouter, enlever ou échanger un dépôt."""
    S = set(S); A = [S | {i} for i in range(4) if i not in S]; E = [S - {i} for i in S if len(S) > 1]; return A, E, [(S - {i}) | {k} for i in S for k in range(4) if k not in S]
def descente(S, echanges=True):
    t_ = [tuple(sorted(S))]
    while 1:
        A, E, X = voisins(S); L = A + E + (X if echanges else []); B = min(L, key=lambda s: cout(tuple(sorted(s)))[0])
        if cout(tuple(sorted(B)))[0] >= cout(tuple(sorted(S)))[0]: return t_
        S = B; t_.append(tuple(sorted(S)))
if __name__ == "__main__":
    a, q, y = faible(); assert a == F(155, 6) and q == [2, 3, 3, 0, 0, 3] and y == [F(1, 3), 0, F(1, 6), F(1, 2)]
    x = remplir(DEMI); assert valeur(x, DEMI) == 36 and permis(PRIX) and sum(PRIX) == 36 and [cout(S)[0] for S in descente((0,))] == [39, 38, 37]
    X = lambda v: 60 + (v - 24) * 41; e = [l([(40, 120), (735, 120)], "texte", 2)] + [z for v in range(24, 41) for z in (l([(X(v), 114), (X(v), 126)], "texte", 1.5),) + ((t(X(v), 150, str(v), "middle", k=17),) if v % 4 == 0 else ())]
    e += [poly([(X(36), 112), (X(37), 112), (X(37), 128), (X(36), 128)], "optimum")]
    for v, s, u, c in ((155 / 6, "limite faible : 25,83", 62, "domaine"), (36, "limite forte : 36", 62, "domaine")): e += [l([(X(v), 118), (X(v), u + 8)], c, 3), t(X(v), u, s, "middle" if v < 30 else "end", c, 1, 18)]
    for v, s, u, a in ((39, "D1 : 39", 188, "start"), (38, "D1 et D4 : 38", 214, "start"), (37, "D3 et D4 : 37", 240, "end")): e += [l([(X(v), 122), (X(v), u - 8)], "erreur", 3), t(X(v) + (6 if a == "start" else -6), u, s, a, "erreur", 1, 18)]
    ecrire("bornes", 262, "Une droite graduée : les limites 25,83 et 36 viennent de la gauche ; les plans 39, 38 et 37 viennent de la droite", t(40, 24, "Personne ne fait moins", c="domaine", b=1, k=18), t(40, 244, "Des plans possibles", c="erreur", b=1, k=18), *e)
    A = [(200, 55 + 75 * i) for i in range(4)]; B = [(560, 38 + 51 * j) for j in range(6)]; e = [l([A[i], B[j]], "domaine", 3, "9 6") for i, j in x]
    for i, p in enumerate(A): o = DEMI[i] > 0; e += ([f'<rect x="{p[0] - 30}" y="{p[1] - 22}" width="60" height="44" fill="var(--fond)" stroke="var(--{"domaine" if o else "texte2"})" stroke-width="2"' + ("" if o else ' stroke-dasharray="5 4"') + '/>'] + ([f'<rect x="{p[0] - 30}" y="{p[1]}" width="60" height="22" fill="var(--domaine)" fill-opacity=".45"/>'] if o else []) + [t(p[0], p[1] + 6, f"D{i + 1}", "middle", "texte" if o else "texte2", 1, 18), t(p[0] - 42, p[1] + 6, "ouvert à moitié" if o else "fermé", "end", "texte2", k=16)])
    ecrire("moities", 330, "D1, D3 et D4 sont ouverts à moitié ; chaque commune est livrée à moitié par deux dépôts", *e, *[z for j, p in enumerate(B) for z in (f'<circle cx="{p[0]}" cy="{p[1]}" r="19" fill="var(--texte)"/>', t(p[0], p[1] + 5, f"C{j + 1}", "middle", "fond", 1, 15))], t(596, 170, "chaque commune", k=16, c="texte2"), t(596, 192, "a deux moitiés", k=16, c="texte2"))
    P = lambda u, v, x0: (x0 + 78 * u, 274 - 78 * v); S = [(u, v) for u in range(3) for v in range(3) if u + v <= 3]; assert all(u <= 2.6 and v <= 2.7 and u + v <= 3.5 for u, v in S) and len(S) == 8 and [(u, v) for u in range(5) for v in range(5) if u <= 2.6 and v <= 2.7 and u + v <= 3.5] == S
    def des(x0, C, titre, sous):
        return [t(x0 + 110, 24, titre, "middle", b=1, k=18), t(x0 + 110, 46, sous, "middle", "texte2", k=15), poly([P(*p, x0) for p in C], "domaine", .22), l([P(*p, x0) for p in C + C[:1]], "domaine", 3)] + [f'<circle cx="{P(u, v, x0)[0]}" cy="{P(u, v, x0)[1]}" r="{6 if u + v <= 3 and max(u, v) < 3 else 3}" fill="var(--{"texte" if u + v <= 3 and max(u, v) < 3 else "texte2"})"/>' for u in range(4) for v in range(3)]
    ecrire("formulations", 300, "Deux polygones contiennent les mêmes huit points entiers ; celui de droite est plus petit, et ses coins sont des points entiers", *des(70, [(0, 0), (2.6, 0), (2.6, .9), (.8, 2.7), (0, 2.7)], "Une formulation large", "des coins fractionnaires"), *des(450, [(0, 0), (2, 0), (2, 1), (1, 2), (0, 2)], "Une formulation serrée", "des coins entiers"))
