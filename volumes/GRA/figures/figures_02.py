"""Figures du chapitre 2 : relier les sept lieux avec le moins de tuyau.   python volumes/GRA/figures/figures_02.py"""
from itertools import combinations
from figures_01 import *
def kruskal(L=LONG):
    """Les arêtes prises, de la plus courte à la plus longue, sauf celles qui ferment un cycle."""
    T = []
    for e in sorted(L, key=L.get):
        if e[1] not in atteint(e[0], T): T.append(e)
    return T
def prim(L=LONG, dep="R"):
    """Les étapes : (sommets reliés, arêtes qui sortent, choix)."""
    S, o, n = [dep], [], len({x for e in L for x in e})
    while len(S) < n: s = [e for e in L if (e[0] in S) != (e[1] in S)]; c = min(s, key=L.get); o.append(("".join(S), s, c)); S.append(c[0] if c[1] in S else c[1])
    return o
def km(c, L=LONG): return sum(L[e] for e in c)
def arbres(L=LONG): S = sorted({x for e in L for x in e}); return sorted(((km(c, L), c) for c in combinations(L, len(S) - 1) if len(atteint(S[0], c)) == len(S)), key=lambda a: a[0])
def chaine(T, x, y):
    f = [x]
    while f:
        p = f.pop(0)
        if p[-1] == y: return p
        f += [p + z for z in [e.replace(p[-1], "") for e in T if p[-1] in e] if z not in p]
def pire(c, L=LONG): return max(lg(p, L) for p in map("".join, zip(c, c[1:])))
TUY = kruskal(); BOUCLE = "RACDHEBR"
def trait(a, b, c, w, d=""): return l([a, b], c, w, d)
def reseau(pris, vif=(), rouge=(), nombres=1, c=lambda x: "domaine", P=None, r=22, k=18, larges=7, hors="6 6"):
    P = P or {x: pos(x) for x in LIEUX}; o = [trait(P[e[0]], P[e[1]], "texte2", 2, hors) for e in LONG if e not in pris and e not in vif and e not in rouge] + [trait(P[e[0]], P[e[1]], "texte", larges - 2) for e in pris if e not in vif] + [trait(P[e[0]], P[e[1]], "erreur", larges) for e in rouge] + [trait(P[e[0]], P[e[1]], "domaine", larges) for e in vif]
    return o + ([etiq(mil(P[e[0]], P[e[1]]), str(w), c="erreur" if e in rouge else "texte") for e, w in LONG.items()] if nombres else []) + [rond(P[x], x, c(x), r, k) for x in LIEUX]
if __name__ == "__main__":
    assert TUY == ["AC", "DH", "BC", "BE", "CD", "RB"] and km(TUY) == 20
    ecrire("arbre", 300, "Le réseau le plus court : AC, DH, BC, BE, CD et RB, pour 20 kilomètres", *reseau([], TUY))
    o = []
    for u, e in enumerate(TUY):
        P = {x: pos(x, 28 + 252 * (u % 3), 62 + 196 * (u // 3), 50, 60) for x in LIEUX}; o += reseau(TUY[:u], [e], nombres=0, P=P, r=13, k=14, larges=6, hors="4 5") + [t(P["C"][0], 30 + 196 * (u // 3), f"{u + 1}. {e} : {LONG[e]} km", "middle", b=1, k=17)]
    ecrire("kruskal", 402, "Les six étapes de la règle de Kruskal : AC, DH, BC, BE, CD, puis RB", *o)
    tr = [e for e in LONG if (e[0] in "AC") != (e[1] in "AC")]; assert min(tr, key=LONG.get) == "BC" and len(tr) == 5; P = {x: pos(x) for x in LIEUX}
    ecrire("coupe", 300, "Un groupe avec A et C, un groupe avec les autres : cinq routes traversent, et la plus courte est BC, avec 3 kilomètres", l([P["A"], P["C"]], "filet", 78).replace("/>", ' stroke-linecap="round"/>'), *[trait(P[e[0]], P[e[1]], "domaine" if e == "BC" else "erreur" if e in tr else "texte2", 7 if e == "BC" else 4 if e in tr else 2, "" if e in tr else "6 6") for e in LONG], *[etiq(mil(P[e[0]], P[e[1]]), str(LONG[e])) for e in tr], *[rond(P[x], x, "texte" if x in "AC" else "domaine") for x in LIEUX])
    c = chaine(TUY, "R", "A"); assert c == "RBCA" and pire(c) == 6
    ecrire("cycle", 300, "La route RA, 9 kilomètres, ferme un cycle avec RB, BC et AC, de 6, 3 et 1 kilomètres", *reseau([e for e in TUY if e not in ("RB", "BC", "AC")], ["RB", "BC", "AC"], ["RA"]))
    o = []
    for u, (T, s) in enumerate(((["".join(p) if "".join(p) in LONG else p[1] + p[0] for p in zip(BOUCLE, BOUCLE[1:])], "Une boucle : 35 km"), (TUY[:5], "Deux réservoirs : 14 km"))):
        assert km(T) == (35, 14)[u]; P = {x: pos(x, 40 + 384 * u, 80, 74, 80) for x in LIEUX}; o += reseau([], T, nombres=0, P=P, r=18, k=16, larges=6, c=lambda x: "texte" if x == "R" or (u and x == "H") else "domaine") + [t(P["C"][0], 34, s, "middle", b=1, k=19)]
    ecrire("decisions", 272, "À gauche, une boucle de 35 kilomètres par les sept lieux ; à droite, deux réservoirs R et H, et 14 kilomètres de tuyau", *o)
