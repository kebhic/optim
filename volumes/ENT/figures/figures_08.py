"""Figures du chapitre 8 : les charges, les limites, la taille et le nombre de dépôts.   python volumes/ENT/figures/figures_08.py"""
from fractions import Fraction as F
from itertools import combinations, product
from traits import *
from figures_01 import LIVRER, OUVRIR, cout
from figures_03 import fr
CAMIONS, TAILLE = [6, 4, 3, 7, 2, 4], 14
CHOIX = [S for k in range(1, 5) for S in combinations(range(4), k)]
def charges(a, d=CAMIONS): return [sum(d[j] for j, i in enumerate(a) if i == k) for k in range(4)]
def seul(S, u=TAILLE, d=CAMIONS, c=LIVRER, f=OUVRIR):
    """Meilleur plan sans partage pour les dépôts S : (coût, dépôt de chaque commune), ou None."""
    u = [u] * 4 if isinstance(u, int) else u; B = None
    for a in product(S, repeat=len(d)):
        if all(q <= v for q, v in zip(charges(a, d), u)):
            z = sum(f[i] for i in S) + sum(c[i][j] for j, i in enumerate(a))
            if B is None or z < B[0]: B = (z, a)
    return B
def sans_partage(u=TAILLE): return min((seul(S, u)[0], S) for S in CHOIX if seul(S, u))
if __name__ == "__main__":
    assert cout((2, 3))[0] == 37 and seul((2, 3)) == (40, (2, 3, 3, 3, 2, 2)) and seul((0, 3))[0] == 41 and sans_partage() == (40, (2, 3))
    P = [("Chapitre 1 : 37", [(2, [(0, 6), (4, 2)]), (3, [(1, 4), (2, 3), (3, 7), (5, 4)])], 0), ("Avec partage : 38", [(0, [(0, 6), (4, 2), (3, 6)]), (3, [(3, 1), (1, 4), (2, 3), (5, 4)])], 1), ("Sans partage : 40", [(2, [(0, 6), (4, 2), (5, 4)]), (3, [(1, 4), (2, 3), (3, 7)])], 1)]
    X = lambda v: 268 + 25.5 * v; e = []
    for n, (titre, D, ok) in enumerate(P):
        y = 14 + 96 * n; e.append(t(12, y + 42, titre, b=1, k=18))
        for r, (i, L) in enumerate(D):
            yy, s = y + 38 * r, 0; e.append(t(256, yy + 21, f"D{i + 1}", "end", b=1, k=17))
            for j, q in L:
                c = "erreur" if s + q > TAILLE else "domaine" if j != 3 else "texte2"; e.append(f'<rect x="{X(s)}" y="{yy}" width="{25.5 * q - 2}" height="30" fill="var(--{c})"/>'); e += [t(X(s + q / 2) - 1, yy + 21, f"C{j + 1}", "middle", "fond", 1, 15)] if q > 1 else []; s += q
        e.append(l([(X(TAILLE), y - 6), (X(TAILLE), y + 74)], "texte", 3.5))
    ecrire("charges", 304, "Trois plans : D4 déborde avec 18 camions ; avec partage D1 et D4 font 14 et 12 ; sans partage D3 et D4 font 12 et 14", *e, *[t(X(v), 298, str(v), "middle", k=16) for v in (0, 7, 14, 18)])
    V = [("tailles seules", 34.71, 0), ("avec les liens", 37.5, 0), ("au moins deux dépôts", 37.67, 0), ("coupe C1, C4, C5", 39.95, 0), ("le minimum", 40, 1)]; X = lambda v: 270 + 72 * (v - 34); e = []
    for k, (s, v, o) in enumerate(V): y = 12 + 42 * k; e += [t(256, y + 21, s, "end", b=o, k=17), l([(270, y + 15), (740, y + 15)], "texte2", 1, "2 5"), f'<circle cx="{X(v):.1f}" cy="{y + 15}" r="9" fill="var(--{"optimum" if o else "domaine"})" stroke="var(--{"suropt" if o else "domaine"})" stroke-width="2"/>', f'<rect x="{X(v) - 78:.1f}" y="{y + 1}" width="62" height="26" fill="var(--fond)"/>' if v > 36 else f'<rect x="{X(v) + 14:.1f}" y="{y + 1}" width="62" height="26" fill="var(--fond)"/>', t(X(v) - 18 if v > 36 else X(v) + 18, y + 21, f"{v}".replace(".", ","), "end" if v > 36 else "start", b=1, k=17)]
    ecrire("limites-taille", 254, "Les limites 34,71, puis 37,5, 37,67 et 39,95, puis le minimum 40", *e, l([(270, 222), (735, 222)], "texte", 2), *[t(X(v), 244, str(v), "middle", k=16) for v in range(34, 41)])
    U = list(range(13, 20)); S_ = [sans_partage(u)[0] for u in U]; A = [38, 38, 38, 38, 37.75, 37, 37]; assert S_ == [44, 40, 38, 38, 38, 37, 37]; X = lambda u: 90 + 100 * (u - 13); Y = lambda v: 236 - 27 * (v - 36); m = lambda L: [p for u, v in zip(U, L) for p in ((X(u), Y(v)), (X(u + 1) if u < 19 else X(19.5), Y(v)))]
    ecrire("cout-taille", 300, "Le coût minimum selon la taille : sans partage 44, 40, 38 puis 37 ; avec partage 38 puis 37", l([(90, 236), (745, 236)], "texte", 2), l([(90, 236), (90, 10)], "texte", 2), *[t(X(u), 259, str(u), "middle", k=16) for u in U], *[z for v in (36, 38, 40, 42, 44) for z in (l([(84, Y(v)), (90, Y(v))], "texte", 1.5), t(76, Y(v) + 6, str(v), "end", k=16))], l(m(A), "texte2", 3, "7 5"), l(m(S_), "domaine", 3.5), t(X(14) + 12, Y(42), "sans partage", c="domaine", b=1, k=18), t(X(15) + 12, Y(38) + 30, "avec partage", "start", "texte2", b=1, k=18), t(415, 290, "taille de chaque dépôt", "middle", "texte2", k=16))
    N = [min((cout(S)[0], S) for S in CHOIX if len(S) == p) for p in range(1, 5)]; e = []; assert [z for z, _ in N] == [39, 37, 45, 54]
    for p, (z, S) in enumerate(N):
        o, y = sum(OUVRIR[i] for i in S), 12 + 50 * p; W = lambda v: 9.8 * v; m2 = z == 37; e += [t(150, y + 24, f"{p + 1} dépôt{'s' if p else ''}", "end", b=1, k=17), f'<rect x="164" y="{y}" width="{W(o)}" height="34" fill="var(--texte2)"/>', t(164 + W(o) / 2, y + 23, str(o), "middle", "fond", 1, 17), f'<rect x="{164 + W(o) + 2}" y="{y}" width="{W(z - o)}" height="34" fill="var(--domaine)"/>', t(166 + W(o) + W(z - o) / 2, y + 23, str(z - o), "middle", "fond", 1, 17)] + ([f'<rect x="{164 + W(z) + 10}" y="{y + 2}" width="46" height="30" fill="var(--optimum)"/>'] if m2 else []) + [t(164 + W(z) + 32, y + 23, str(z), "middle", "suropt" if m2 else "texte", 1, 18)]
    ecrire("nombre-depots", 250, "Avec un dépôt le total est 39, avec deux 37, avec trois 45, avec quatre 54", *e, '<rect x="164" y="222" width="18" height="18" fill="var(--texte2)"/>', t(190, 237, "ouvrir", k=17), '<rect x="300" y="222" width="18" height="18" fill="var(--domaine)"/>', t(326, 237, "livrer", k=17))
