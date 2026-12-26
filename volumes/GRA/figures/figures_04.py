"""Figures du chapitre 4 : l'eau de l'hôpital.   python volumes/GRA/figures/figures_04.py"""
from itertools import combinations
from figures_03 import *
CAP = dict(RA=5, RB=9, AC=7, BC=3, AD=3, BE=6, CD=5, CE=4, DH=9, EH=2)
def flot_max(C=CAP, s="R", h="H"):
    """Méthode de Ford-Fulkerson, trajet au moins d'arcs : (valeur, flot, lieux marqués, trajets)."""
    r = {}; T = []
    for e, c in C.items(): r[e] = c; r.setdefault(e[::-1], 0)
    while 1:
        p = [s]
        for q in p:
            for e, c in r.items():
                if e[0] == q[-1] and c > 0 and all(z[-1] != e[1] for z in p): p.append(q + e[1])
        t = next((q for q in p if q[-1] == h), None)
        if not t: return sum(m for _, m in T), {e: C[e] - r[e] for e in C}, {q[-1] for q in p}, T
        A = [a + b for a, b in zip(t, t[1:])]; m = min(r[e] for e in A); T.append((t, m))
        for e in A: r[e] -= m; r[e[::-1]] += m
def coupes(C=CAP, s="R", h="H"):
    V = sorted({x for e in C for x in e} - {s, h}); return sorted((sum(c for e, c in C.items() if e[0] in S and e[1] not in S), "".join(S)) for k in range(len(V) + 1) for v in combinations(V, k) for S in [(s,) + v])
def suivre(L, C=CAP):
    """Le flot obtenu avec une liste de (trajet, quantité) ; un arc pris à l'envers baisse."""
    f = dict.fromkeys(C, 0)
    for t, m in L:
        for a, b in zip(t, t[1:]):
            if a + b in C: f[a + b] += m
            else: f[b + a] -= m
    return f
F7 = suivre([("RACDH", 5), ("RBEH", 2)]); F10 = suivre([("RACDH", 5), ("RBEH", 2), ("RBCADH", 3)])
def tuyaux(lab, col=lambda e: "texte2", ep=lambda e: 3, c=lambda x: "domaine", P=None, r=22, k=18, ke=17, larg=26, tr=lambda e: ""):
    P = P or {x: pos(x) for x in LIEUX}; o = []
    for e in CAP:
        a, b = P[e[0]], P[e[1]]; u = ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** .5; d = ((b[0] - a[0]) / u, (b[1] - a[1]) / u); q = (b[0] - d[0] * (r + 2), b[1] - d[1] * (r + 2)); w = 6 + ep(e); z = (q[0] - d[0] * w * 1.5, q[1] - d[1] * w * 1.5)
        o += [l([a, z], col(e), ep(e), tr(e)), poly([q, (z[0] - d[1] * w * .8, z[1] + d[0] * w * .8), (z[0] + d[1] * w * .8, z[1] - d[0] * w * .8)], col(e))]
    return o + ([etiq(mil(P[e[0]], P[e[1]], .47), lab(e), ke, "erreur" if col(e) == "erreur" else "texte", larg) for e in CAP] if lab else []) + [rond(P[x], x, c(x), r, k) for x in LIEUX]
def eau(f): return tuyaux(lambda e: f"{f[e]} / {CAP[e]}", lambda e: "erreur" if f[e] == CAP[e] else "domaine" if f[e] else "texte2", lambda e: 6 if f[e] else 2, larg=50, tr=lambda e: "" if f[e] else "6 5")
if __name__ == "__main__":
    assert flot_max()[0] == 10 == coupes()[0][0] == coupes()[1][0] < coupes()[2][0] and {S for _, S in coupes()[:2]} == {"RBE", "RABCE"}
    ecrire("capacites", 300, "Les dix tuyaux et leur capacité : " + ", ".join(f"{e} {c}" for e, c in CAP.items()), *tuyaux(lambda e: str(CAP[e])))
    ecrire("bloque", 300, "Un flot de 7 : 5 par R, A, C, D, H et 2 par R, B, E, H ; RA, CD et EH sont pleins", *eau(F7))
    ecrire("flot", 300, "Un flot de 10 : " + ", ".join(f"{e} {F10[e]} sur {CAP[e]}" for e in CAP), *eau(F10))
    o = []
    for u, S in enumerate(("RBE", "RABCE")):
        P = {x: pos(x, 40 + 384 * u, 80, 74, 80) for x in LIEUX}; tr = [e for e in CAP if e[0] in S and e[1] not in S]; o += tuyaux(None, lambda e: "erreur" if e in tr else "filet", lambda e: 5 if e in tr else 2.5, lambda x: "texte" if x in S else "domaine", P, 17, 15) + [etiq(mil(P[e[0]], P[e[1]], .47), str(CAP[e]), 16, "erreur", 22) for e in tr] + [t(P["C"][0], 34, f"{' + '.join(str(CAP[e]) for e in tr)} = 10", "middle", b=1, k=19)]
    ecrire("coupes", 272, "Deux coupes de capacité 10 : à gauche RA, BC et EH ; à droite AD, CD et EH", *o)
    G = [(c, flot_max({**CAP, "EH": c})[0]) for c in range(2, 10)]; assert [g for _, g in G] == [10, 11, 12, 13, 14, 14, 14, 14]; X = lambda c: 90 + 78 * (c - 1.4); Y = lambda v: 250 - 42 * (v - 9.5)
    ecrire("agrandir", 300, "Le flot maximal selon la capacité de EH : 10 pour 2, 11 pour 3, 12 pour 4, 13 pour 5, 14 pour 6, puis toujours 14", l([(X(1.4), 40), (X(1.4), 250), (X(9.4), 250)], "texte"), *[l([(X(1.4), Y(v)), (X(9.4), Y(v))], "filet", 1) for v in range(10, 15)], *[t(X(1.4) - 10, Y(v) + 5, str(v), "end") for v in range(10, 15)], *[t(X(c), 272, str(c), "middle") for c, _ in G], l([(X(c), Y(v)) for c, v in G], "domaine", 4), *[f'<circle cx="{X(c):.1f}" cy="{Y(v):.1f}" r="5" fill="var(--domaine)"/>' for c, v in G], opt(X(6), Y(14), "EH à 6 : flot 14", 90, 14), t(X(1.4), 26, "Flot maximal (m³ par heure)", b=1), t(X(9.4), 294, "Capacité de EH", "end", b=1))
