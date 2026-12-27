"""Figures du chapitre 9 : le nombre de lots, les lots par semaine et les limites.   python volumes/ENT/figures/figures_09.py"""
from fractions import Fraction as F
from itertools import combinations
from traits import *
from figures_03 import fr
VENTE, LANCER, GARDER = [40, 50, 40, 60, 40], 120, 2
def lot(a, b, d=VENTE, f=LANCER, h=GARDER):
    """Coût d'un lot fait en semaine a pour les semaines a à b (numéros à partir de 1)."""
    return (f[a - 1] if isinstance(f, list) else f) + sum(h * (k - a) * d[k - 1] for k in range(a, b + 1))
def cout(S, d=VENTE, f=LANCER, h=GARDER): S = list(S) + [len(d) + 1]; return sum(lot(a, b - 1, d, f, h) for a, b in zip(S, S[1:]))
def plans(n=5): return [(1,) + S for k in range(n) for S in combinations(range(2, n + 1), k)]
def exacte(d=VENTE, f=LANCER, h=GARDER):
    """G(0..n), et le tableau des essais."""
    G, T = [0], []
    for t_ in range(1, len(d) + 1): T.append([G[a - 1] + lot(a, t_, d, f, h) for a in range(1, t_ + 1)]); G.append(min(T[-1]))
    return G, T
def pressee(d=VENTE, f=LANCER, h=GARDER):
    """Règle du coût moyen par semaine."""
    S, a = [], 1
    while a <= len(d):
        b = a
        while b < len(d) and F(lot(a, b + 1, d, f, h), b + 2 - a) <= F(lot(a, b, d, f, h), b + 1 - a): b += 1
        S.append(a); a = b + 1
    return tuple(S)
if __name__ == "__main__":
    M = min((cout(S), S) for S in plans()); assert M == (520, (1, 2, 4)) and exacte()[0] == [0, 120, 220, 320, 440, 520] and pressee() == (1, 3, 5) and cout(pressee()) == 580
    N = [min((cout(S), S) for S in plans() if len(S) == k) for k in range(1, 6)]; assert [z for z, _ in N] == [1060, 580, 520, 560, 600]; W = lambda v: .47 * v; e = []
    for k, (z, S) in enumerate(N):
        o, y = 120 * (k + 1), 8 + 46 * k; m = z == 520; e += [t(118, y + 23, f"{k + 1} lot{'s' if k else ''}", "end", b=1, k=17), f'<rect x="132" y="{y}" width="{W(o):.1f}" height="33" fill="var(--texte2)"/>', t(132 + W(o) / 2, y + 23, str(o), "middle", "fond", 1, 16)] + ([f'<rect x="{134 + W(o):.1f}" y="{y}" width="{W(z - o):.1f}" height="33" fill="var(--domaine)"/>'] if z > o else []) + ([t(134 + W(o) + W(z - o) / 2, y + 23, str(z - o), "middle", "fond", 1, 16)] if z - o > 100 else []) + ([f'<rect x="{132 + W(z) + 12:.1f}" y="{y + 1}" width="54" height="31" fill="var(--optimum)"/>'] if m else []) + [t(132 + W(z) + 39, y + 23, nb(z), "middle", "suropt" if m else "texte", 1, 17)]
    ecrire("nombre-lots", 274, "Le coût selon le nombre de lots : 1060, 580, 520, 560 et 600", *e, '<rect x="132" y="246" width="18" height="18" fill="var(--texte2)"/>', t(158, 261, "lancer", k=17), '<rect x="268" y="246" width="18" height="18" fill="var(--domaine)"/>', t(294, 261, "garder", k=17))
    X = lambda k: 170 + 112 * (k - 1); e = [t(X(k) + 53, 24, f"semaine {k}", "middle", "texte2", k=16) for k in range(1, 6)]
    for r, (nom_, S) in enumerate((("la règle", pressee()), ("le meilleur", M[1]))):
        y = 42 + 82 * r; T = list(S) + [6]; o = r == 1; e += [t(150, y + 26, nom_, "end", b=1, k=18), t(150, y + 48, str(cout(S)), "end", "texte2", k=17)]
        for a, b in zip(T, T[1:]): e += [f'<rect x="{X(a) + 2}" y="{y}" width="{112 * (b - a) - 6}" height="56" fill="var(--{"domaine" if o else "texte2"})"/>', t(X(a) + 56 * (b - a) - 1, y + 35, f"{sum(VENTE[a - 1:b - 1])}", "middle", "fond", 1, 20)]
    ecrire("lots-semaines", 190, "La règle fait trois lots de 90, 100 et 40 ; le meilleur plan fait 40, 90 et 100", *e)
    V = [("un seul grand M", F(120), 0), ("un M par semaine", F(27873, 100), 0), ("une part par semaine", F(520), 1)]; X = lambda v: 252 + .84 * float(v); e = []
    for k, (s, v, o) in enumerate(V): y = 12 + 46 * k; e += [t(238, y + 22, s, "end", b=o, k=17), f'<rect x="252" y="{y}" width="{X(v) - 252:.1f}" height="32" fill="var(--{"optimum" if o else "domaine"})"/>', t(X(v) - 10, y + 22, fr(v), "end", "suropt" if o else "fond", 1, 17)]
    ecrire("limites-lots", 186, "Les limites 120, 278,73 et 520, qui est le minimum", *e, l([(252, 152), (735, 152)], "texte", 2), *[t(X(v), 174, str(v), "middle", k=16) for v in range(0, 501, 100)])
