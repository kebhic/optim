"""Figures du chapitre 5 : l'eau la moins chère.   python volumes/GRA/figures/figures_05.py"""
from math import inf
from figures_04 import *
CAP5 = {**CAP, "EH": 6}; PRIX = LONG
def cout(f, K=PRIX): return sum(f[e] * K[e] for e in f)
def restes(f, C, K):
    """Arcs du réseau des restes : (x, y, place, coût)."""
    return [(e[0], e[1], C[e] - f[e], K[e]) for e in C if f[e] < C[e]] + [(e[1], e[0], f[e], -K[e]) for e in C if f[e] > 0]
def moins_cher(C=CAP5, K=PRIX, v=10, s="R", h="H"):
    """Trajets successifs les moins chers : (flot, étapes) ; étape = (trajet, prix, quantité). None si la demande est impossible."""
    f = dict.fromkeys(C, 0); o = []; n = 0; S = {x for e in C for x in e}
    while n < v:
        d = {x: (inf, "") for x in S}; d[s] = (0, s); A = restes(f, C, K)
        for _ in S:
            for x, y, _, k in A:
                if d[x][0] + k < d[y][0]: d[y] = (d[x][0] + k, d[x][1] + y)
        p, t = d[h]
        if p == inf: return None
        P = {(x, y): q for x, y, q, _ in A}; m = min([v - n] + [P[a] for a in zip(t, t[1:])]); n += m; o.append((t, p, m))
        for a, b in zip(t, t[1:]):
            if a + b in C: f[a + b] += m
            else: f[b + a] -= m
    return f, o
def prix_lieux(f, C=CAP5, K=PRIX, s="R", loin=inf):
    """Coût du trajet le moins cher vers chaque lieu ; `loin` est le prix de l'arc imaginaire vers un lieu isolé."""
    S = {x for e in C for x in e}; d = {x: loin for x in S}; d[s] = 0
    for _ in S:
        for x, y, _, k in restes(f, C, K): d[y] = min(d[y], d[x] + k)
    return d
F5, E5 = moins_cher(); PETIT = dict(PQ=1, PS=4, QS=1, QT=5, ST=1)
def eau5(f): return tuyaux(lambda e: f"{f[e]} / {CAP5[e]}", lambda e: "erreur" if f[e] == CAP5[e] else "domaine" if f[e] else "texte2", lambda e: 6 if f[e] else 2, larg=50, tr=lambda e: "" if f[e] else "6 5")
if __name__ == "__main__":
    assert cout(F5) == 172 and cout(F10) == 175 and [(t, p, m) for t, p, m in E5] == [("RBCDH", 16, 3), ("RACDH", 17, 2), ("RBEH", 18, 5)]
    ecrire("prix", 300, "Capacité et prix des dix tuyaux : " + ", ".join(f"{e} {CAP5[e]} à {PRIX[e]}" for e in CAP5), *tuyaux(lambda e: f"{CAP5[e]} à {PRIX[e]}", larg=54))
    ecrire("moins-cher", 300, "Le flot le moins cher : " + ", ".join(f"{e} {F5[e]} sur {CAP5[e]}" for e in CAP5), *eau5(F5))
    P = dict(P=(120, 140), Q=(380, 50), S=(380, 230), T=(640, 140)); ecrire("retour", 280, "P vers Q 1, P vers S 4, Q vers S 1, Q vers T 5, S vers T 1", *[fleche(P[e[0]], P[e[1]], str(w)) for e, w in PETIT.items()], *[rond(P[x], x) for x in P])
    plus, moins = ("RB", "BE", "EH"), ("RA", "AD", "DH"); assert sum(PRIX[e] for e in plus) - sum(PRIX[e] for e in moins) == -1 and all(F10[e] + 3 <= CAP5[e] for e in plus) and {e: F10[e] + 3 * (e in plus) - 3 * (e in moins) for e in CAP5} == F5
    ecrire("echange", 300, "On ajoute 3 dans RB, BE et EH ; on retire 3 dans RA, AD et DH ; le gain est de 3 dinars", *tuyaux(lambda e: "+3" if e in plus else "−3" if e in moins else str(F10[e]), lambda e: "domaine" if e in plus else "erreur" if e in moins else "filet", lambda e: 6 if e in plus + moins else 2.5, larg=34))
    m = [p for t, p, q in moins_cher(v=14)[1] for _ in range(q)]; X = lambda n: 90 + 42 * n; Y = lambda p: 240 - 48 * (p - 15); assert m == [16] * 3 + [17] * 2 + [18] * 6 + [19] * 3
    ecrire("escalier", 300, "Le prix de chaque mètre cube : 16 pour les 3 premiers, 17 pour les 2 suivants, 18 pour les 6 suivants, 19 pour les 3 derniers ; le camion vend à 17,5", *[poly([(X(i), Y(15)), (X(i), Y(p)), (X(i + 1), Y(p)), (X(i + 1), Y(15))], "domaine", .28 if p < 17.5 else .1) for i, p in enumerate(m)], l([(X(0), 30), (X(0), Y(15)), (X(14) + 16, Y(15))], "texte"), *[t(X(0) - 10, Y(p) + 5, str(p), "end") for p in range(15, 20)], *[t(X(n), 262, str(n), "middle") for n in (0, 3, 5, 10, 11, 14)], l([z for i, p in enumerate(m) for z in ((X(i), Y(p)), (X(i + 1), Y(p)))], "domaine", 4), l([(X(0), Y(17.5)), (X(14) + 16, Y(17.5))], "erreur", 2.5, "8 6"), etiq((X(12.75), Y(17.5)), "camion : 17,5", 15, "erreur", 112), l([(X(10), 40), (X(10), Y(15))], "texte", 1.5, "3 4"), t(X(10), 32, "demande : 10", "middle", b=1), t(X(0) - 40, 18, "Dinars par m³", b=1), t(X(14) + 16, 286, "Mètres cubes par heure", "end", b=1))
