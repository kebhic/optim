"""Figures du chapitre 5 : trois arbres, cas et calculs, les étapes d'un logiciel.   python volumes/ENT/figures/figures_05.py"""
from math import ceil
import numpy as np
from traits import *
from figures_01 import LIVRER, OUVRIR
from figures_03 import fr
TRI = [(0, 0), (2, 0), (0, 3), (3, 3), (2, 5), (3, 5)]
def relaxation(e, liens=(), tri=False, f=OUVRIR, C=LIVRER):
    """Limite d'un cas avec les liens ajoutés. e[i] = 1, 0 ou None. Rend (limite, y, x) ou None."""
    from scipy.optimize import linprog
    m, n = len(f), len(C[0]); X = lambda i, j: m + i * n + j; E = np.zeros((n, m + m * n)); A = np.zeros((m + len(liens) + tri, m + m * n)); b = np.zeros(len(A))
    for i in range(m):
        A[i, i] = -n
        for j in range(n): A[i, X(i, j)] = 1; E[j, X(i, j)] = 1
    for k, (i, j) in enumerate(liens): A[m + k, i] = -1; A[m + k, X(i, j)] = 1
    if tri:
        A[-1, [0, 2, 3]] = -1; b[-1] = 1
        for i, j in TRI: A[-1, X(i, j)] = 1
    r = linprog(np.r_[f, np.ravel(C)], A, b, E, np.ones(n), bounds=[(0, 1) if v is None else (v, v) for v in e] + [(0, 1)] * (m * n)); return None if r.status else (r.fun, r.x[:m], r.x[m:].reshape(m, n))
def melange(tours, U=39, f=OUVRIR, C=LIVRER):
    """Séparation et coupes : au plus « tours » tours de liens violés par cas. Rend (journal, meilleur coût, nombre de calculs, liens)."""
    m = len(f); P = [[None] * m]; liens = []; J = []; k = 0
    while P:
        e = P.pop(); t_ = 0; H = []
        while 1:
            r = relaxation(e, liens, False, f, C); k += 1
            if r is None: break
            L, y, x = r; H.append(L); V = [(i, j) for i in range(m) for j in range(len(C[0])) if x[i, j] > y[i] + 1e-6]
            if ceil(L - 1e-6) >= U or not V or t_ == tours: break
            liens += V; t_ += 1
        if r is None: J.append((e, H, "impossible")); continue
        q = [i for i in range(m) if 1e-6 < y[i] < 1 - 1e-6]
        if ceil(L - 1e-6) >= U: J.append((e, H, "arrêt")); continue
        if not q: U = round(L); J.append((e, H, "plan")); continue
        i = max(q, key=lambda i: round(y[i], 6)); J.append((e, H, i))
        for v in (0, 1): g = e[:]; g[i] = v; P.append(g)
    return J, U, k, liens
if __name__ == "__main__":
    M = [melange(t_) for t_ in range(4)]; assert [(len(j), k) for j, _, k, _ in M] == [(9, 9), (5, 8), (3, 7), (3, 6)] and all(u == 37 for _, u, _, _ in M)
    def boite(x, y, s, sorte):
        c, w = {"coupe": ("domaine", 2.5), "arrêt": ("texte2", 1.5), "plan": ("erreur", 2.5), "optimum": ("suropt", 2)}[sorte]
        return [f'<rect x="{x - 31}" y="{y - 16}" width="62" height="32" fill="var(--{"optimum" if sorte == "optimum" else "fond"})" stroke="var(--{c})" stroke-width="{w}"' + (' stroke-dasharray="5 3"' if sorte == "arrêt" else "") + "/>", t(x, y + 5.5, s, "middle", "suropt" if sorte == "optimum" else "texte", 1, 15)]
    def arbre(J, P, pere): return [l([(P[p][0], P[p][1] + 16), (P[k][0], P[k][1] - 16)], "texte2", 2) for k, p in pere.items()] + [z for k, (e, H, d) in enumerate(J) for z in boite(*P[k], fr(round(H[-1], 6)), "coupe" if isinstance(d, int) else "optimum" if round(H[-1], 6) == 37 else d)]
    e = arbre(M[0][0], [(185, 86), (105, 158), (47, 230), (143, 230), (95, 302), (178, 302), (276, 158), (232, 230), (318, 230)], {1: 0, 2: 1, 3: 1, 4: 3, 5: 3, 6: 0, 7: 6, 8: 6})
    e += arbre(M[1][0], [(455, 86), (408, 158), (500, 158), (455, 230), (537, 230)], {1: 0, 2: 0, 3: 2, 4: 2}) + arbre(M[2][0], [(668, 86), (628, 158), (708, 158)], {1: 0, 2: 0})
    ecrire("trois-arbres", 334, "Trois arbres pour le même problème : neuf cas sans coupes, cinq cas avec un tour de coupes, trois cas avec deux tours", *e, *[z for x, a, b in ((185, "sans coupes", "9 cas"), (470, "1 tour par cas", "5 cas"), (668, "2 tours", "3 cas")) for z in (t(x, 24, a, "middle", b=1, k=18), t(x, 48, b, "middle", "texte2", k=17))])
    X = lambda k: 150 + 160 * k; Y = lambda v: 220 - 18 * v; e = [l([(60, 220), (740, 220)], "texte", 2)]
    for k, (j, _, n, _) in enumerate(M):
        for d, v, c in ((-52, len(j), "domaine"), (4, n, "texte2")): e += [f'<rect x="{X(k) + d}" y="{Y(v)}" width="48" height="{18 * v}" fill="var(--{c})"/>', t(X(k) + d + 24, Y(v) - 8, str(v), "middle", b=1, k=18)]
        e.append(t(X(k), 246, ["aucun tour", "1 tour", "2 tours", "3 tours"][k], "middle", k=17))
    ecrire("cas-calculs", 262, "Nombre de cas et de calculs : 9 et 9 sans coupes, 5 et 8 avec un tour, 3 et 7 avec deux tours, 3 et 6 avec trois tours", *e, *[z for x, c, s in ((330, "domaine", "cas"), (440, "texte2", "calculs")) for z in (f'<rect x="{x}" y="10" width="18" height="18" fill="var(--{c})"/>', t(x + 26, 25, s, k=17))])
    B = [(100, "Simplifier", "le modèle"), (290, "Chercher", "un bon plan"), (480, "Ajouter", "des coupes"), (660, "Couper", "en deux cas")]; e = []
    for k, (x, a, b) in enumerate(B): e += [f'<rect x="{x - 76}" y="30" width="152" height="74" fill="var(--fond)" stroke="var(--domaine)" stroke-width="2.5"/>', t(x, 62, a, "middle", b=1, k=19), t(x, 87, b, "middle", "texte2", k=17)] + ([l([(x + 76, 67), (B[k + 1][0] - 82, 67)], "texte2", 2.5), poly([(B[k + 1][0] - 90, 60), (B[k + 1][0] - 77, 67), (B[k + 1][0] - 90, 74)], "texte2")] if k < 3 else [])
    e += [l([(660, 104), (660, 150), (290, 150), (290, 116)], "texte2", 2.5), poly([(283, 118), (290, 105), (297, 118)], "texte2"), t(475, 176, "pour chaque nouveau cas", "middle", "texte2", k=17)]
    ecrire("etapes-logiciel", 190, "Les quatre étapes d'un logiciel : simplifier, chercher un bon plan, ajouter des coupes, couper en deux ; les trois dernières recommencent pour chaque nouveau cas", *e)
