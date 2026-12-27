"""Figures du chapitre 3 : l'arbre des cas et l'écart qui se ferme.   python volumes/ENT/figures/figures_03.py"""
from fractions import Fraction as F
from math import ceil, floor
from traits import *
from figures_01 import LIVRER, OUVRIR, cout
def limite(e, f=OUVRIR, c=LIVRER):
    """Limite faible d'un cas. e[i] = 1 (ouvert), 0 (fermé), None (libre). Rend (limite, y), ou None si tout est fermé."""
    m, n = len(f), len(c[0]); D = [i for i in range(m) if e[i] != 0]
    if not D: return None
    p = lambda i, j: c[i][j] + (F(f[i], n) if e[i] is None else 0); q = [min(D, key=lambda i: p(i, j)) for j in range(n)]
    return sum(f[i] for i in D if e[i]) + sum(p(i, j) for j, i in enumerate(q)), [F(q.count(i), n) if e[i] is None else F(e[i]) for i in range(m)]
ouvert = lambda y, L: max(L, key=lambda i: y[i])
premier = lambda y, L: L[0]
def recherche(U=39, choix=ouvert, dabord=1, ordre="profondeur", arrondir=True, f=OUVRIR, c=LIVRER, lim=limite):
    """Liste des étapes (cas, limite, décision, y) et meilleur coût."""
    m = len(f); P = [([None] * m, lim([None] * m, f, c))]; T = []
    while P:
        if ordre == "limite": P.sort(key=lambda q: -(q[1][0] if q[1] else 10 ** 9))
        e, r = P.pop()
        if r is None: T.append((e, None, "impossible", None)); continue
        L, y = r; L = L if isinstance(L, F) else round(L, 7); fr = [i for i in range(m) if e[i] is None and 0 < y[i] < 1]
        if (ceil(L) if arrondir else L) >= U: T.append((e, L, "arrêt", y)); continue
        if not fr: U = L; T.append((e, L, "plan", y)); continue
        i = choix(y, fr); T.append((e, L, i, y))
        for v in (1 - dabord, dabord): g = e[:]; g[i] = v; P.append((g, lim(g, f, c)))
    return T, U
def nom(e): return ", ".join([f"D{i + 1} ouvert" for i in range(len(e)) if e[i] == 1] + [f"D{i + 1} fermé" for i in range(len(e)) if e[i] == 0]) or "tout est libre"
fr = lambda x, k=2: (f"{float(x):.{k}f}".rstrip("0").rstrip(".")).replace(".", ",")
def ecarts():
    """Meilleur plan et limite générale après chaque coupure, quand on calcule tout de suite la limite des deux nouveaux cas."""
    T, _ = recherche(); U = 39; att = [[None] * 4]; R = [(U, ceil(limite(att[0])[0]))]
    for e, L, d, y in T:
        if not isinstance(d, int): continue
        att.remove(e)
        for v in (1, 0):
            g = e[:]; g[d] = v; a, z = limite(g)
            if all(q in (0, 1) for q in z): U = min(U, a)
            else: att.append(g)
        att = [g for g in att if ceil(limite(g)[0]) < U]; R.append((int(U), min([ceil(limite(g)[0]) for g in att] + [int(U)])))
    return R
if __name__ == "__main__":
    T, U = recherche(); assert U == 37 and [fr(x[1]) for x in T] == ["25,83", "30,17", "38", "31", "37", "37,67", "33,67", "36,5", "41,67"] and ecarts() == [(39, 26), (39, 31), (38, 31), (37, 34), (37, 37)]
    def boite(x, y, s, n, sorte, sous=""):
        c, w = {"coupe": ("domaine", 3), "arrêt": ("texte2", 2), "plan": ("erreur", 3), "optimum": ("suropt", 2.5)}[sorte]
        return [f'<rect x="{x - 40}" y="{y - 21}" width="80" height="42" fill="var(--{"optimum" if sorte == "optimum" else "fond"})" stroke="var(--{c})" stroke-width="{w}"' + (' stroke-dasharray="6 4"' if sorte == "arrêt" else "") + "/>", t(x, y + 7, s, "middle", "suropt" if sorte == "optimum" else "texte", 1, 20), t(x - 47, y - 9, str(n), "end", "texte2", k=16)] + ([t(x, y + 40, sous, "middle", "texte2", k=16)] if sous else [])
    def arc(a, b, s): g = b[0] < a[0]; return [l([(a[0], a[1] + 21), (b[0], b[1] - 21)], "texte2", 2), t((a[0] + b[0]) / 2 + (-20 if g else 20), (a[1] + b[1]) / 2 + 1, s, "end" if g else "start", k=16)]
    P = [(400, 34), (215, 134), (75, 234), (290, 234), (195, 334), (385, 334), (590, 134), (505, 234), (675, 234)]
    ecrire("arbre-cas", 384, "L'arbre des neuf cas : quatre sont coupés en deux, deux donnent un plan, à 38 et à 37, et trois sont arrêtés", *arc(P[0], P[1], "D4 ouvert"), *arc(P[0], P[6], "D4 fermé"), *arc(P[1], P[2], "D1 ouvert"), *arc(P[1], P[3], "D1 fermé"), *arc(P[3], P[4], "D3 ouvert"), *arc(P[3], P[5], "D3 fermé"), *arc(P[6], P[7], "D1 ouvert"), *arc(P[6], P[8], "D1 fermé"),
        *[z for k, (e, L, d, y) in enumerate(T) for z in boite(*P[k], fr(L), k + 1, "coupe" if isinstance(d, int) else "optimum" if L == 37 else d, "" if isinstance(d, int) else "arrêt" if d == "arrêt" else "plan")])
    Q = [(380, 34), (220, 134), (540, 134)]
    ecrire("arbre-fort", 184, "Avec la limite forte, trois cas suffisent : 36, puis 38 si D1 est ouvert et 37 si D1 est fermé", *arc(Q[0], Q[1], "D1 ouvert"), *arc(Q[0], Q[2], "D1 fermé"), *boite(*Q[0], "36", 1, "coupe"), *boite(*Q[1], "38", 2, "plan", "plan"), *boite(*Q[2], "37", 3, "optimum", "plan"))
    X = lambda k: 130 + 140 * k; Y = lambda v: 262 - (v - 25) * 15; E = ecarts(); A = lambda i: [p for k in range(5) for p in ([(X(k), Y(E[k - 1][i])), (X(k), Y(E[k][i]))] if k else [(X(0), Y(E[0][i]))])] + [(X(4) + 60, Y(37))]
    e = [poly(A(0) + A(1)[::-1], "domaine", .13), l([(80, 262), (760 - 20, 262)], "texte", 2)] + [z for v in (26, 31, 34, 37, 39) for z in (l([(74, Y(v)), (80, Y(v))], "texte", 1.5), t(66, Y(v) + 6, str(v), "end", k=16))] + [l(A(0), "erreur", 3.5), l(A(1), "domaine", 3.5)] + [t(X(k), 286, str(k), "middle", k=17) for k in range(5)]
    ecrire("ecart-ferme", 322, "Après chaque coupure, le meilleur plan descend de 39 à 37 et la limite monte de 26 à 37", *e, f'<circle cx="{X(4)}" cy="{Y(37)}" r="8" fill="var(--optimum)" stroke="var(--suropt)" stroke-width="2"/>', t(X(0) + 14, Y(39) - 12, "meilleur plan", c="erreur", b=1, k=17), t(X(1) + 14, Y(31) + 26, "limite", c="domaine", b=1, k=17), t(X(2), 312, "nombre de coupures", "middle", "texte2", k=16))
