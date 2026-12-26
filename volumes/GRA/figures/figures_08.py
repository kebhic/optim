"""Figures du chapitre 8 : cinq étudiants et cinq stages.   python volumes/GRA/figures/figures_08.py"""
from traits import *
from figures_01 import arete, rond
ACCORDS = {"A": [1, 2], "B": [1, 4, 5], "C": [3], "D": [3, 4], "E": [3, 4]}
def explorer(g, x, qui):
    """Cherche un chemin de x vers un stage libre : (stage libre ou None, d'où l'on vient, personnes vues)."""
    vient, file = {}, [x]
    for e in file:
        for s in g[e]:
            if s not in vient:
                vient[s] = e
                if s not in qui: return s, vient, file
                file.append(qui[s])
    return None, vient, file
def echanger(x, s, vient, qui):
    """Suit le chemin à l'envers et rend la liste (personne, stage) des nouveaux accords."""
    c = []
    while 1:
        e = vient[s]; avant = next((k for k, v in qui.items() if v == e), None); c.append((e, s)); qui[s] = e
        if e == x: return c[::-1]
        s = avant
def couplage(g):
    """(stage -> personne, personnes bloquées)."""
    qui, bloques = {}, []
    for x in g:
        s, v, _ = explorer(g, x, qui)
        if s is None: bloques.append(x)
        else: echanger(x, s, v, qui)
    return qui, bloques
def marques(g, qui):
    """Marque à partir de toutes les personnes non placées : (personnes, stages)."""
    L = [x for x in g if x not in qui.values()]; K = set()
    for e in L:
        for s in g[e]:
            if s not in K:
                K.add(s)
                if s in qui and qui[s] not in L: L.append(qui[s])
    return set(L), K
def premier(g):
    qui = {}
    for x in g:
        s = next((s for s in g[x] if s not in qui), None)
        if s: qui[s] = x
    return qui
def stable(P, S):
    """Gale et Shapley, les personnes demandent : (stage -> personne, tours)."""
    qui, k, libres, tours = {}, {x: 0 for x in P}, list(P), []
    while libres:
        t_ = []; suite = []
        for x in libres: s = P[x][k[x]]; k[x] += 1; t_.append((x, s))
        for x, s in t_:
            y = qui.get(s)
            if y is None: qui[s] = x
            elif S[s].index(x) < S[s].index(y): qui[s] = x; suite.append(y)
            else: suite.append(x)
        tours.append((t_, dict(qui))); libres = sorted(suite)
    return qui, tours
DEBUT = premier(ACCORDS); FIN, BLOQUES = couplage(ACCORDS)
def biparti(x0, y0, larg, haut, forts=(), moins=(), plus=(), cercles=(), titre=None, r=20, gris=()):
    n = 5; A = {x: (x0, y0 + haut * (i + .5) / n) for i, x in enumerate(ACCORDS)}; B = {s: (x0 + larg, y0 + haut * (s - .5) / n) for s in range(1, 6)}
    e = [] if titre is None else [t(x0 + larg / 2, y0 - 8, titre, "middle", b=1, k=18)]
    for x in ACCORDS:
        for s in ACCORDS[x]:
            z = (x, s); c, w, d = ("erreur", 5, "") if z in moins else ("domaine", 5, "10 6") if z in plus else ("domaine", 5, "") if z in forts else ("texte2", 1.6, "")
            e.append(l([A[x], B[s]], c, w, d))
    e += [f'<circle cx="{(A | B)[c][0]:.1f}" cy="{(A | B)[c][1]:.1f}" r="{r + 6}" fill="var(--fond)" stroke="var(--erreur)" stroke-width="4"/>' for c in cercles]
    return e + [rond(p, x, "texte2" if x in gris else "texte", r, 17) for x, p in A.items()] + [rond(p, f"S{s}", "texte2" if s in gris else "domaine", r, 15) for s, p in B.items()]
if __name__ == "__main__":
    p = lambda q: [(x, s) for s, x in q.items()]
    assert DEBUT == {1: "A", 4: "B", 3: "C"} and FIN == {1: "A", 5: "B", 3: "C", 4: "D"} and BLOQUES == ["E"] and marques(ACCORDS, FIN) == ({"C", "D", "E"}, {3, 4})
    ecrire("accords", 320, "Cinq étudiants A à E à gauche, cinq stages S1 à S5 à droite ; dix accords", t(210, 20, "Étudiants", "middle", b=1), t(550, 20, "Stages", "middle", b=1), *biparti(210, 28, 340, 288, r=22))
    ecrire("ameliorer", 330, "À gauche, trois étudiants placés et un chemin de D vers S4, B, puis S5 ; à droite, quatre étudiants placés", *biparti(60, 36, 220, 290, forts=[("A", 1), ("C", 3)], moins=[("B", 4)], plus=[("D", 4), ("B", 5)], titre="3 placés, et un chemin"), *biparti(480, 36, 220, 290, forts=p(FIN), titre="4 placés"))
    ecrire("obstacle", 330, "À gauche, C, D et E n'ont que S3 et S4 ; à droite, les quatre sommets A, B, S3 et S4 touchent toutes les arêtes", *biparti(60, 36, 220, 290, forts=[("C", 3), ("D", 3), ("D", 4), ("E", 3), ("E", 4)], gris=["A", "B", 1, 2, 5], titre="Trois étudiants, deux stages"), *biparti(480, 36, 220, 290, forts=p(FIN), cercles=["A", "B", 3, 4], titre="Quatre sommets suffisent"))
    T = {"P": (380, 40), "Q": (270, 190), "R": (490, 190)}
    ecrire("triangle", 230, "Trois personnes P, Q et R, qui peuvent toutes travailler ensemble ; une seule équipe est possible", arete(T["P"], T["Q"], "domaine", 6), arete(T["Q"], T["R"], "texte2", 2), arete(T["P"], T["R"], "texte2", 2), *[rond(p_, x, "texte", 24, 19) for x, p_ in T.items()])
