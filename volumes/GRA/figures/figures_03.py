"""Figures du chapitre 3 : le trajet de l'ambulance.   python volumes/GRA/figures/figures_03.py"""
from math import inf
from figures_01 import *
from figures_02 import TUY, km, reseau
def dijkstra(L=LONG, dep="R", oriente=0, joint=lambda a, b: a + b):
    """Les étapes : (lieu fixé, étiquettes, lieux d'où l'on vient). À égalité, l'ordre R, A, B, C, D, E, H."""
    S = sorted({x for e in L for x in e}, key=(LIEUX + "PQSTU").find); d = {x: inf for x in S}; d[dep] = 0; av, F, o = {}, [], []
    while len(F) < len(S):
        x = min((y for y in S if y not in F), key=d.get); F.append(x)
        for e, w in L.items():
            y = e[1] if e[0] == x else e[0] if e[1] == x and not oriente else ""
            if y and y not in F and joint(d[x], w) < d[y]: d[y] = joint(d[x], w); av[y] = x
        o.append((x, dict(d), dict(av)))
    return o
def remonter(av, dep, y):
    t = y
    while t[0] != dep: t = av[t[0]] + t
    return t
NEG = dict(PQ=4, PS=6, SQ=-3, QT=2)
def aretes(t, L=LONG): return [a + b if a + b in L else b + a for a, b in zip(t, t[1:])]
def bouts(dist, ou=None):
    """Les distances, écrites à côté des lieux."""
    return [t(pos(x)[0] + dict(R=-34, H=34).get(x, 0), pos(x)[1] + (6 if x in "RH" else -30 if XY[x][1] < 1.5 and x != "C" else 44 if x != "C" else 46), str(dist[x]), "middle" if x not in "RH" else "end" if x == "R" else "start", "domaine", 1, 19) for x in LIEUX]
def fleche(a, b, s, c="texte2", w=3, r=24):
    u = ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** .5; e = ((b[0] - a[0]) / u, (b[1] - a[1]) / u); p, q = (a[0] + e[0] * r, a[1] + e[1] * r), (b[0] - e[0] * (r + 3), b[1] - e[1] * (r + 3)); z = (q[0] - e[0] * 13, q[1] - e[1] * 13)
    return l([p, z], c, w) + poly([q, (z[0] - e[1] * 7, z[1] + e[0] * 7), (z[0] + e[1] * 7, z[1] - e[0] * 7)], c) + etiq(mil(p, z), s, 18, "erreur" if c == "erreur" else "texte", 34)
if __name__ == "__main__":
    E = dijkstra(); d, av = E[-1][1:]; T = remonter(av, "R", "H"); assert T == "RBCDH" and d["H"] == 16
    o, F = [], []
    ORD = "RBACED"; lab = {x: inf for x in LIEUX}; lab["R"] = 0
    for u, x in enumerate(ORD):
        F.append(x)
        for y in voisins()[x]:
            if y not in F: lab[y] = min(lab[y], lab[x] + lg(x + y))
        P = {y: pos(y, 32 + 252 * (u % 3), 64 + 200 * (u // 3), 49, 60) for y in LIEUX}
        o += [arete(P[e[0]], P[e[1]], "filet", 2.5) for e in LONG] + [rond(P[y], "∞" if lab[y] == inf else str(lab[y]), "domaine" if y in F else "texte2", 16, 14) for y in LIEUX] + [t(P["C"][0], 32 + 200 * (u // 3), f"{u + 1}. On fixe {x} : {lab[x]}", "middle", b=1, k=17)]
    ecrire("dijkstra", 414, "Six étapes : on fixe R à 0, B à 6, A à 9, C à 9, E à 9 et D à 14 ; H a alors l'étiquette 16", *o)
    ecrire("chemin", 320, "Le trajet R, B, C, D, H mesure 16 kilomètres ; distances depuis R : A 9, B 6, C 9, D 14, E 9, H 16", *reseau([], aretes(T)), *bouts(d))
    P = dict(P=(120, 140), Q=(380, 60), S=(380, 220), T=(640, 60)); ecrire("negatif", 270, "P vers Q coûte 4, P vers S coûte 6, S vers Q rapporte 3, Q vers T coûte 2", *[fleche(P[e[0]], P[e[1]], str(w).replace("-", "−"), "erreur" if w < 0 else "texte2") for e, w in NEG.items()], *[rond(P[x], x) for x in P])
    ecrire("fermee", 300, "La route CD est fermée : l'ambulance passe par R, B, E et H, pour 18 kilomètres", *reseau([], aretes("RBEH")), (m := mil(pos("C"), pos("D"))) and l([(m[0] - 20, m[1] - 20), (m[0] + 20, m[1] + 20)], "erreur", 6) + l([(m[0] - 20, m[1] + 20), (m[0] + 20, m[1] - 20)], "erreur", 6))
    dc, ac = dijkstra(dep="C")[-1][1:]; dc["C"] = 0; ecrire("centre", 320, "Distances depuis C : R 9, A 1, B 3, D 5, E 6, H 7", *reseau([], sorted({a for x in LIEUX if x != "C" for a in aretes(remonter(ac, "C", x))}), c=lambda x: "texte" if x == "C" else "domaine"), *[b for x, b in zip(LIEUX, bouts(dc)) if x != "C"])
    o = []; A2 = sorted({a for x in LIEUX if x != "R" for a in aretes(remonter(av, "R", x))}); assert km(A2) == 28
    for u, (R_, s) in enumerate(((TUY, "Arbre minimal : 20 km"), (A2, "Trajets depuis R : 28 km"))):
        P = {x: pos(x, 40 + 384 * u, 80, 74, 80) for x in LIEUX}; o += reseau([], R_, nombres=0, P=P, r=18, k=16, larges=6) + [t(P["C"][0], 34, s, "middle", b=1, k=19)]
    ecrire("deux-arbres", 272, "À gauche, l'arbre minimal de 20 kilomètres ; à droite, les plus courts trajets depuis R, 28 kilomètres", *o)
