"""Figures du chapitre 1 : quatre dépôts et six communes.   python volumes/ENT/figures/figures_01.py"""
from itertools import product
from traits import *
OUVRIR = [10, 8, 9, 12]
LIVRER = [[3, 9, 5, 2, 2, 8], [4, 10, 8, 8, 8, 10], [2, 10, 6, 12, 3, 4], [8, 6, 2, 2, 11, 1]]
def qui(S, c=LIVRER): return [min(S, key=lambda i: c[i][j]) for j in range(len(c[0]))]
def cout(S, f=OUVRIR, c=LIVRER):
    """(total, ouverture, livraison) pour les dépôts ouverts S (numéros à partir de 0)."""
    o = sum(f[i] for i in S); d = sum(c[i][j] for j, i in enumerate(qui(S, c))); return o + d, o, d
CHOIX = [tuple(i for i in range(4) if y[i]) for y in product((0, 1), repeat=4) if any(y)]
nom = lambda S: " et ".join(f"D{i + 1}" for i in S) if len(S) < 3 else ", ".join(f"D{i + 1}" for i in S)
def meilleur(regle=lambda y: True, plus=lambda y: 0):
    """Meilleur choix qui respecte une règle : (coût, dépôts, nombre de choix permis). y est la liste des 0 et des 1."""
    L = [(cout(S)[0] + plus(y), S) for S in CHOIX for y in [[int(i in S) for i in range(4)]] if regle(y)]; return (*min(L), len(L))
def reseau(S, x0, y0, larg, haut, titre, sous, r=20):
    A = [(x0, y0 + haut * (i + .5) / 4) for i in range(4)]; B = [(x0 + larg, y0 + haut * (j + .5) / 6) for j in range(6)]; q = qui(S)
    e = [t(x0 + larg / 2, y0 - 24, titre, "middle", b=1, k=18), t(x0 + larg / 2, y0 - 5, sous, "middle", "texte2", k=14)]
    for j, i in enumerate(q): e.append(l([A[i], B[j]], "domaine", 4)); w = .52 if S == (2, 3) and j == 4 else .74; m = (A[i][0] + (B[j][0] - A[i][0]) * w, A[i][1] + (B[j][1] - A[i][1]) * w); e += [f'<rect x="{m[0] - 10:.1f}" y="{m[1] - 12:.1f}" width="20" height="24" fill="var(--fond)"/>', t(m[0], m[1] + 6, str(LIVRER[i][j]), "middle", b=1, k=16)]
    for i, p in enumerate(A):
        o = i in S; e += [f'<rect x="{p[0] - r:.1f}" y="{p[1] - r + 3:.1f}" width="{2 * r}" height="{2 * r - 6}" ' + ('fill="var(--domaine)"/>' if o else 'fill="var(--fond)" stroke="var(--texte2)" stroke-width="1.5" stroke-dasharray="5 4"/>'), t(p[0], p[1] + 6, f"D{i + 1}", "middle", "fond" if o else "texte2", 1, 16)] + ([t(p[0] - r - 8, p[1] + 6, str(OUVRIR[i]), "end", b=1, k=16)] if o else [])
    return e + [x for j, p in enumerate(B) for x in (f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="16" fill="var(--texte)"/>', t(p[0], p[1] + 5, f"C{j + 1}", "middle", "fond", 1, 13))]
def carre(x0, y0, titre, formule, interdit, droite, a=120):
    """Les quatre cas (y1, y4) et la droite qui coupe le mauvais."""
    P = {(u, v): (x0 + a * u, y0 + a * (1 - v)) for u in (0, 1) for v in (0, 1)}; f = lambda u, v: (x0 + a * u, y0 + a * (1 - v))
    e = [t(x0 + a / 2, y0 - 50, titre, "middle", b=1, k=17), t(x0 + a / 2, y0 - 30, formule, "middle", "texte2", k=15), l([f(0, 0), f(1, 0), f(1, 1), f(0, 1), f(0, 0)], "filet", 1.5), poly([f(*interdit), f(1 - interdit[0], interdit[1]), f(interdit[0], 1 - interdit[1])], "erreur", .16), l([f(*p) for p in droite], "erreur", 3)]
    for p, (x, y) in P.items(): e.append(f'<circle cx="{x}" cy="{y}" r="9" fill="var(--domaine)"/>' if p != interdit else f'<circle cx="{x}" cy="{y}" r="9" fill="var(--fond)" stroke="var(--erreur)" stroke-width="3"/>' + l([(x - 5, y - 5), (x + 5, y + 5)], "erreur", 3) + l([(x - 5, y + 5), (x + 5, y - 5)], "erreur", 3))
    return e + [t(x0, y0 + a + 34, "0", "middle", "texte2"), t(x0 + a, y0 + a + 34, "1", "middle", "texte2"), t(x0 + a / 2, y0 + a + 34, "D1", "middle", b=1), t(x0 - 28, y0 + a + 5, "0", "middle", "texte2"), t(x0 - 28, y0 + 5, "1", "middle", "texte2"), t(x0 - 28, y0 + a / 2 + 5, "D4", "middle", b=1)]
if __name__ == "__main__":
    assert meilleur() == (37, (2, 3), 15) and cout((0,)) == (39, 10, 29) and cout((2, 3)) == (37, 21, 16)
    ecrire("deux-choix", 320, "À gauche, D1 seul : 10 d'ouverture et 29 de livraison ; à droite, D3 et D4 : 21 d'ouverture et 16 de livraison", *reseau((0,), 80, 58, 220, 255, "D1 seul : 39", "ouvrir 10, livrer 29"), *reseau((2, 3), 490, 58, 220, 255, "D3 et D4 : 37", "ouvrir 21, livrer 16"))
    L = sorted(CHOIX, key=lambda S: cout(S)); X = lambda v: 225 + v * 8; e = []
    for k, S in enumerate(L):
        T, o, d = cout(S); y = 46 + 34 * k; e += [t(214, y + 19, nom(S), "end", k=20), f'<rect x="{X(0)}" y="{y}" width="{o * 8:.1f}" height="25" fill="var(--domaine)"/>', f'<rect x="{X(o):.1f}" y="{y}" width="{d * 8:.1f}" height="25" fill="var(--texte2)" fill-opacity=".55"/>'] + ([f'<rect x="{X(T) + 6:.1f}" y="{y - 1}" width="42" height="27" fill="var(--optimum)"/>', t(X(T) + 27, y + 20, str(T), "middle", "suropt", 1, 21)] if k == 0 else [t(X(T) + 10, y + 19, str(T), k=20)])
    ecrire("quinze-choix", 560, "Le coût des quinze choix, du moins cher au plus cher : D3 et D4 coûtent 37, D2 seul coûte 56", f'<rect x="225" y="8" width="20" height="20" fill="var(--domaine)"/>', t(252, 25, "ouvrir", k=20), f'<rect x="340" y="8" width="20" height="20" fill="var(--texte2)" fill-opacity=".55"/>', t(367, 25, "livrer", k=20), *e)
    ecrire("trois-regles", 245, "Trois règles sur D1 et D4 ; chaque droite laisse un seul point du mauvais côté", *carre(70, 70, "Pas les deux", "y₁ + y₄ ≤ 1", (1, 1), [(-.16, 1.16), (1.16, -.16)]), *carre(320, 70, "Au moins un", "y₁ + y₄ ≥ 1", (0, 0), [(-.16, 1.16), (1.16, -.16)]), *carre(570, 70, "Si D4, alors D1", "y₄ ≤ y₁", (0, 1), [(-.16, -.16), (1.16, 1.16)]))
