"""Figures du chapitre 5, calculées à partir des données du texte.   python volumes/LIN/figures/figures_05.py"""
from fractions import Fraction as Fr
from math import log10
from traits import *
from figures_01 import A, B, G
from figures_03 import fleche
def revise(A, b, c, inverse=None):
    """Simplexe révisé exact. Chaque étape : base, inverse, plan, prix, gains nets, entrante, colonne, sortante."""
    m, n = len(A), len(c); K = [[Fr(v) for v in r] + [Fr(int(i == j)) for j in range(m)] for i, r in enumerate(A)]; c = [Fr(v) for v in c] + [Fr(0)] * m; base = list(range(n, n + m)); V = [[Fr(int(i == j)) for j in range(m)] for i in range(m)]; L = []
    while True:
        x = [sum(u * v for u, v in zip(r, b)) for r in V]; y = [sum(c[base[i]] * V[i][j] for i in range(m)) for j in range(m)]; r = [c[j] - sum(y[i] * K[i][j] for i in range(m)) for j in range(n + m)]; e = max(range(n + m), key=lambda j: (r[j], -j))
        if r[e] <= 0: L.append((base[:], [q[:] for q in V], x, y, r, None, None, None)); return L
        d = [sum(u * K[i][e] for i, u in enumerate(q)) for q in V]; s = min((x[i] / d[i], base[i], i) for i in range(m) if d[i] > 0)[2]; L.append((base[:], [q[:] for q in V], x, y, r, e, d, s)); V = pivoter(V, d, s); base[s] = e
def pivoter(V, d, s): p = [v / d[s] for v in V[s]]; return [p if i == s else [u - d[i] * v for u, v in zip(q, p)] for i, q in enumerate(V)]
def tableau(m, n): return (m + 1) * (n + m + 1)
def compte(m, n, k): return n * k + m * k + (m + 1) ** 2
if __name__ == "__main__":
    L = revise(A, B, G); assert [e[5] for e in L] == [1, 2, 0, None] and [[int(2 * v) for v in e[3]] for e in L] == [[0, 0, 0], [9, 0, 0], [0, 6, 0], [4, 4, 0]]
    # 1. ce qui sert dans le tableau
    c = 40; X = 150; Y = 40; R = lambda x, y, w, h, k, o: f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="var(--{k})" fill-opacity="{o}"/>'; N = ("x", "x", "x", "e", "e", "e", "")
    o = [R(X + c * j, Y + 32 * i, c - 3, 29.5, "texte2", .2) for i in range(4) for j in (0, 2)] + [R(X + c * j, Y + 32 * i, c - 3, 29.5, "domaine", .55) for i in range(4) for j in (3, 4, 5, 6)] + [R(X + c, Y + 32 * i, c - 3, 29.5, "erreur", .55) for i in range(4)]
    o += [t(X + c * j + 18, 30, q, "middle") for j, q in enumerate(("x₁", "x₂", "x₃", "e₁", "e₂", "e₃", "plan"))] + [t(X - 10, Y + 32 * 3 + 20, "gain", "end")]
    o += [fleche((444, 104), (512, 104), court=4)] + [R(528 + c * j, Y + 32 * i, c - 3, 29.5, "domaine", .55) for i in range(4) for j in range(4)] + [R(528 + c * 4 + 12, Y + 32 * i, c - 3, 29.5, "erreur", .55) for i in range(4)]
    o += [R(X, 190, 20, 16, "domaine", .55), t(X + 28, 203, "on le garde"), R(X + 150, 190, 20, 16, "erreur", .55), t(X + 178, 203, "on la calcule"), R(X + 310, 190, 20, 16, "texte2", .2), t(X + 338, 203, "on s'en passe")]
    ecrire("utile", 216, "Du tableau complet, on garde les colonnes des écarts et la dernière colonne ; on calcule la colonne qui entre", *o)
    # 2. la boucle
    o = []; Q = (("les prix", "avec l'inverse"), ("les gains nets", "qui entre ?"), ("une colonne", "l'effet d'un lot"), ("les quotients", "qui sort ?"))
    for k, (a, b) in enumerate(Q): x = 8 + 192 * k; o += [R(x, 20, 158, 62, "domaine", .3), t(x + 79, 47, a, "middle", b=1), t(x + 79, 69, b, "middle")] + ([fleche((x + 158, 51), (x + 192, 51), court=4)] if k < 3 else [])
    o += [l([(663, 82), (663, 150), (476, 150)], w=3.5), fleche((500, 150), (462, 150), court=2), R(290, 118, 172, 64, "domaine", .55), t(376, 146, "nouvel inverse", "middle", b=1), t(376, 168, "un seul pivot", "middle"), l([(290, 150), (87, 150), (87, 104)], w=3.5), fleche((87, 122), (87, 82), court=2)]
    ecrire("boucle", 196, "Prix, gains nets, colonne, quotients, puis mise à jour de l'inverse, et l'on recommence", *o)
    # 3. le compte
    T_, C1, C2 = tableau(50, 5000), compte(50, 5000, 4), compte(50, 5000, 50); assert (T_, C1, C2) == (257601, 22801, 255101); o = []
    for k, (n, v, q) in enumerate((("tableau complet", T_, "texte2"), ("révisé, peu de zéros : aucun", C2, "texte2"), ("révisé, 4 ressources par produit", C1, "domaine"))):
        y = 14 + 62 * k; n = n.replace("peu de zéros : aucun", "aucun zéro"); w = v / T_ * 350; o += [t(268, y + 24, n, "end"), R(280, y, round(w, 1), 37, q, .55), t(280 + w + 10, y + 24, nb(v), b=1)]
    ecrire("compte", 196, f"Multiplications par pas : {nb(T_)} pour le tableau, {nb(C2)} pour le simplexe révisé sans zéros, {nb(C1)} avec quatre ressources par produit", *o)
    # 4. les arrondis
    import numpy as np
    h = np.random.default_rng(5); m = 50; M = h.integers(1, 10, (m, 400)) * (h.random((m, 400)) < .2) * 1.0; E = np.eye(m); I = np.eye(m); J = np.eye(m); U, W = [], []
    def maj(I, a, s): d = I @ a; p = I[s] / d[s]; Z = I - np.outer(d, p); Z[s] = p; return Z
    for k in range(1, 1001):
        s = h.integers(m); a = M[:, h.integers(400)]
        while abs((I @ a)[s]) < 1e-3: s = h.integers(m); a = M[:, h.integers(400)]
        I = maj(I, a, s); J = maj(J, a, s); E[:, s] = a
        if k % 50 == 0: J = np.linalg.inv(E)
        if k % 10 == 0: U.append(abs(I @ E - np.eye(m)).max()); W.append(abs(J @ E - np.eye(m)).max())
    print("médiane sans / avec", np.median(U), np.median(W), np.median(U) / np.median(W), max(U), max(W)); X = lambda k: 84 + 62 * k / 100; Y = lambda e: 24 + (-9 - log10(e)) * 32; D = lambda V: [(X(10 * (i + 1)), Y(v)) for i, v in enumerate(V)]
    o = [l([(84, 14), (84, 244), (712, 244)]), l(D(U), "erreur", 2.5), l(D(W), "domaine", 2.5)] + [t(74, Y(10.0 ** -k) + 5, f"10⁻{''.join('⁰¹²³⁴⁵⁶⁷⁸⁹'[int(z)] for z in str(k))}", "end") for k in (9, 11, 13, 15)] + [t(X(k), 264, nb(k), "middle") for k in (0, 250, 500, 750, 1000)] + [t(712, 290, "nombre de pas", "end"), t(700, 24, "jamais recalculé", "end", "erreur", 1), t(700, 234, "recalculé tous les 50 pas", "end", "domaine", 1)]
    ecrire("arrondis", 300, "L'erreur sur l'inverse, sans recalcul puis avec un recalcul tous les cinquante pas", *o)
