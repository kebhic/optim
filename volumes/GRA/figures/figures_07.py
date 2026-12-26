"""Figures du chapitre 7 : quatre techniciens et quatre réparations.   python volumes/GRA/figures/figures_07.py"""
from itertools import permutations
from traits import *
from figures_01 import arete, etiq, mil, rond
HEURES = [[7, 3, 5, 4], [2, 7, 3, 5], [2, 3, 5, 8], [9, 7, 3, 6]]
def total(c, p): return sum(c[i][j] for i, j in enumerate(p))
def tous(c): return sorted((total(c, p), p) for p in permutations(range(len(c))))
def tour(c):
    """Chacun son tour : la case libre la plus petite de sa ligne."""
    p = []
    for l_ in c: p.append(min((j for j in range(len(c)) if j not in p), key=lambda j: l_[j]))
    return tuple(p)
def retirer(c):
    u = [min(l_) for l_ in c]; a = [[x - y for x in l_] for l_, y in zip(c, u)]; v = [min(k) for k in zip(*a)]; return u, v, a, [[x - y for x, y in zip(l_, v)] for l_ in a]
def zeros(a):
    """Le plus grand choix de zéros : {colonne: ligne}, puis les lignes et les colonnes marquées."""
    n = len(a); qui = {}
    def placer(i, vus):
        for j in range(n):
            if a[i][j] == 0 and j not in vus:
                vus.add(j)
                if j not in qui or placer(qui[j], vus): qui[j] = i; return True
        return False
    for i in range(n): placer(i, set())
    L, K = set(range(n)) - set(qui.values()), set()
    while 1:
        k = {j for i in L for j in range(n) if a[i][j] == 0} - K
        if not k: return qui, L, K
        K |= k; L |= {qui[j] for j in k if j in qui}
def hongroise(c):
    """(choix, u, v, étapes) ; étape = (tableau, zéros choisis, lignes marquées, colonnes marquées, d)."""
    n = len(c); u, v, _, a = retirer(c); e = []
    while 1:
        q, L, K = zeros(a)
        if len(q) == n: return tuple(j for _, j in sorted((i, j) for j, i in q.items())), u, v, a, e
        d = min(a[i][j] for i in L for j in range(n) if j not in K); e.append((a, q, L, K, d)); u = [x + d * (i in L) for i, x in enumerate(u)]; v = [x - d * (j in K) for j, x in enumerate(v)]; a = [[c[i][j] - u[i] - v[j] for j in range(n)] for i in range(n)]
CHOIX, U, W, FIN, ETAPES = hongroise(HEURES)
def table(a, x0, y0, titre, cw=44, ch=40, droite=None, bas=None, choisis=(), traits_l=(), traits_c=(), fond=(), opti=()):
    n = len(a); e = [t(x0 + n * cw / 2, y0 - 34, titre, "middle", b=1, k=16)] + [t(x0 + cw * (j + .5), y0 - 9, f"R{j + 1}", "middle", "texte2", k=14) for j in range(n)] + [t(x0 - 10, y0 + ch * (i + .5) + 5, "ABCD"[i], "end", b=1, k=16) for i in range(n)]
    e += [poly([(x0 - 6, y0 + ch * i + 9), (x0 + n * cw + 10, y0 + ch * i + 9), (x0 + n * cw + 10, y0 + ch * (i + 1) - 9), (x0 - 6, y0 + ch * (i + 1) - 9)], "erreur", .3) for i in traits_l] + [poly([(x0 + cw * j + 11, y0 - 5), (x0 + cw * (j + 1) - 11, y0 - 5), (x0 + cw * (j + 1) - 11, y0 + n * ch + 9), (x0 + cw * j + 11, y0 + n * ch + 9)], "erreur", .3) for j in traits_c]
    for i in range(n):
        for j in range(n):
            X, Y = x0 + cw * j, y0 + ch * i
            if (i, j) in opti: e.append(poly([(X, Y), (X + cw, Y), (X + cw, Y + ch), (X, Y + ch)], "optimum"))
            elif (i, j) in fond: e.append(poly([(X, Y), (X + cw, Y), (X + cw, Y + ch), (X, Y + ch)], "domaine", .2))
            e.append(l([(X, Y), (X + cw, Y), (X + cw, Y + ch), (X, Y + ch), (X, Y)], "filet", 1.2))
            if (i, j) in choisis: e.append(f'<circle cx="{X + cw / 2:.1f}" cy="{Y + ch / 2:.1f}" r="15" fill="none" stroke="var(--domaine)" stroke-width="3"/>')
            z = a[i][j] == 0; e.append(t(X + cw / 2, Y + ch / 2 + 6, str(a[i][j]), "middle", "suropt" if (i, j) in opti else "domaine" if z else "texte", z or (i, j) in opti, 18))
    if droite: e += [t(x0 + n * cw + 10, y0 + ch * (i + .5) + 6, s, "start", "erreur", 1, 16) for i, s in enumerate(droite)]
    if bas: e += [t(x0 + cw * (j + .5), y0 + n * ch + 20, s, "middle", "erreur", 1, 16) for j, s in enumerate(bas)]
    return e
def biparti(p, x0, y0, larg, haut, c="domaine", r=19):
    A = [(x0, y0 + haut * (i + .5) / 4) for i in range(4)]; B = [(x0 + larg, y0 + haut * (j + .5) / 4) for j in range(4)]
    return [arete(A[i], B[j], "filet", 1.3) for i in range(4) for j in range(4) if p[i] != j] + [arete(A[i], B[j], c, 5) for i, j in enumerate(p)] + [etiq(mil(A[i], B[j], .38 if j - i == 3 else .24), str(HEURES[i][j]), 16, "texte", 22) for i, j in enumerate(p)] + [rond(z, s, "texte", r, 16) for z, s in zip(A, "ABCD")] + [rond(z, f"R{j + 1}", "domaine", r, 14) for j, z in enumerate(B)]
if __name__ == "__main__":
    u, v, a, b = retirer(HEURES); assert (u, v) == ([3, 2, 2, 3], [0, 0, 0, 1]) and tour(HEURES) == (1, 0, 2, 3) and total(HEURES, CHOIX) == 12
    m = lambda x: f"−{x}" if x else ""
    ecrire("retirer", 250, "Trois tableaux : les heures, puis après avoir retiré 3, 2, 2, 3 aux lignes, puis après avoir retiré 1 à la colonne R4", *table(HEURES, 34, 56, "Les heures", droite=[m(x) for x in u]), *table(a, 292, 56, "Après les lignes", bas=[m(x) for x in v]), *table(b, 550, 56, "Après la colonne"))
    a, q, L, K, d = ETAPES[0]; assert (L, K, d, len(ETAPES)) == ({1, 2}, {0}, 1, 1); mini = [(i, j) for i in L for j in range(4) if j not in K and a[i][j] == d]
    ecrire("trois-traits", 250, "À gauche, trois traits couvrent tous les zéros : les lignes A et D et la colonne R1 ; à droite, le tableau corrigé, avec quatre zéros bien placés", *table(a, 130, 56, "Trois traits suffisent", choisis=[(i, j) for j, i in q.items()], traits_l=sorted(set(range(4)) - L), traits_c=sorted(K), fond=mini), *table(FIN, 450, 56, "Après la correction", opti=list(enumerate(CHOIX))))
    ecrire("qui-fait-quoi", 290, "À gauche, chacun son tour : 16 heures ; à droite, le meilleur choix : A R4, B R1, C R2, D R3, 12 heures", t(170, 24, "Chacun son tour : 16 h", "middle", b=1, k=18), *biparti(tour(HEURES), 60, 36, 220, 250, "texte2"), t(590, 24, "Le meilleur choix : 12 h", "middle", b=1, k=18), *biparti(CHOIX, 480, 36, 220, 250))
