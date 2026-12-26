"""Figures du chapitre 1 : le plan des routes de la société des eaux.   python volumes/GRA/figures/figures_01.py"""
from collections import Counter
from traits import *
LONG = dict(RA=9, RB=6, AC=1, BC=3, AD=8, BE=3, CD=5, CE=7, DH=2, EH=9); LIEUX = "RABCDEH"
XY = dict(R=(0, 1), A=(1, 0), B=(1, 2), C=(2, 1), D=(3, 0), E=(3, 2), H=(4, 1))
def voisins(R=LONG): 
    v = {x: "" for e in R for x in e}
    for e in R: v[e[0]] += e[1]; v[e[1]] += e[0]
    return {x: "".join(sorted(v[x], key=lambda y: (LIEUX + "XYZ").find(y))) for x in v}
def degres(aretes): d = Counter(); [d.update(e[:2]) for e in aretes]; return d
def impairs(aretes): d = degres(aretes); return "".join(sorted((x for x in d if d[x] % 2), key=LIEUX.find))
def atteint(depart, aretes, sommets=None):
    """Marque les sommets que l'on peut atteindre."""
    m, f = [depart], [depart]
    while f:
        x = f.pop(0)
        for e in aretes:
            if x in e[:2]:
                y = e[1] if e[0] == x else e[0]
                if y not in m: m.append(y); f.append(y)
    return m
def distances(L=LONG):
    """La plus courte distance et une chaîne, pour chaque paire (Floyd)."""
    S = sorted({x for e in L for x in e}, key=LIEUX.find); d = {(x, y): (0, x) if x == y else (float("inf"), "") for x in S for y in S}
    for e, w in L.items(): d[e[0], e[1]] = min(d[e[0], e[1]], (w, e)); d[e[1], e[0]] = min(d[e[1], e[0]], (w, e[::-1]))
    for k in S:
        for i in S:
            for j in S:
                if d[i, k][0] + d[k, j][0] < d[i, j][0]: d[i, j] = (d[i, k][0] + d[k, j][0], d[i, k][1] + d[k, j][1][1:])
    return d
def paires(s):
    """Toutes les façons de ranger un nombre pair de sommets deux par deux."""
    if not s: yield (); return
    for k in range(1, len(s)):
        for p in paires(s[1:k] + s[k + 1:]): yield ((s[0], s[k]),) + p
def postier(L=LONG, T=None):
    d = distances(L); T = impairs(L) if T is None else T; return sorted((sum(d[p][0] for p in q), q) for q in paires(T))
def tour(depart, aretes):
    """Un tour eulérien (Hierholzer) ; les arêtes peuvent être répétées."""
    r, p, o = list(aretes), [depart], []
    while p:
        x = p[-1]; e = next((e for e in r if x in e), None)
        if e: r.remove(e); p.append(e[1] if e[0] == x else e[0])
        else: o.append(p.pop())
    return "".join(o[::-1]) if not r else None
TOUR = "RACADCDHECBEBR"
def lg(c, L=LONG): return sum(L.get(a + b) or L[b + a] for a, b in zip(c, c[1:]))
def pos(x, x0=70, y0=44, dx=155, dy=105, P=XY): return x0 + dx * P[x][0], y0 + dy * P[x][1]
def arete(a, b, c="texte2", w=3, dec=0): u = ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** .5; n = (-(b[1] - a[1]) / u * dec, (b[0] - a[0]) / u * dec); return l([(a[0] + n[0], a[1] + n[1]), (b[0] + n[0], b[1] + n[1])], c, w)
def rond(p, s, c="domaine", r=22, k=18): return f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="var(--{c})"/>' + t(p[0], p[1] + k * .35, s, "middle", "fond", 1, k)
def etiq(p, s, k=17, c="texte", larg=26): return f'<rect x="{p[0] - larg / 2:.1f}" y="{p[1] - 13:.1f}" width="{larg}" height="26" fill="var(--fond)"/>' + t(p[0], p[1] + 6, s, "middle", c, 1, k)
mil = lambda a, b, u=.5: (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)
def carte(o=None, c=lambda x: "domaine", txt=lambda x: x, nombres=1, **k):
    P = {x: pos(x, **k) for x in LIEUX}; return [arete(P[e[0]], P[e[1]]) for e in LONG] + (o or []) + ([etiq(mil(P[e[0]], P[e[1]]), str(w)) for e, w in LONG.items()] if nombres else []) + [rond(P[x], txt(x), c(x)) for x in LIEUX]
if __name__ == "__main__":
    assert impairs(LONG) == "ABDE" and sum(LONG.values()) == 53 and lg(TOUR) == 62 and Counter("".join(sorted(p)) for p in zip(TOUR, TOUR[1:])) == Counter("".join(sorted(e)) for e in [*LONG, "AC", "CD", "BE"])
    ecrire("carte", 300, "Sept lieux et dix routes, avec leur longueur en kilomètres", *carte())
    # deux dessins du même graphe
    P1 = {x: pos(x, 40, 60, 74, 82) for x in LIEUX}; from math import cos, pi, sin
    P2 = {x: (570 + 118 * sin(2 * pi * k / 7), 144 - 108 * cos(2 * pi * k / 7)) for k, x in enumerate("RCHABDE")}
    ecrire("deux-dessins", 290, "Le même graphe dessiné de deux façons : les sommets ont changé de place, les routes sont les mêmes", *[arete(P[e[0]], P[e[1]]) for P in (P1, P2) for e in LONG], *[rond(P[x], x, r=18, k=16) for P in (P1, P2) for x in LIEUX])
    # degrés impairs
    d = degres(LONG); ecrire("impairs", 300, "Le nombre de routes de chaque lieu : A, B, D et E ont trois routes, un nombre impair", *carte(c=lambda x: "erreur" if d[x] % 2 else "domaine", txt=lambda x: str(d[x]), nombres=0), *[t(pos(x)[0] + (dx := {"R": -34, "H": 34}.get(x, 0)), pos(x)[1] + (6 if dx else (-29 if XY[x][1] < 2 else 42)), x, "middle", b=1, k=18) for x in LIEUX])
    # Königsberg
    Q = dict(N=(330, 40), S=(330, 236), I=(230, 138), T=(520, 138)); courbe = lambda a, b, s: f'<path d="M{a[0]} {a[1]}Q{(a[0] + b[0]) / 2 + s[0]} {(a[1] + b[1]) / 2 + s[1]} {b[0]} {b[1]}" fill="none" stroke="var(--texte2)" stroke-width="3"/>'
    ecrire("ponts", 276, "Les sept ponts de Königsberg : quatre terres, de degrés 5, 3, 3 et 3", courbe(Q["I"], Q["N"], (-34, -18)), courbe(Q["I"], Q["N"], (22, 18)), courbe(Q["I"], Q["S"], (-34, 18)), courbe(Q["I"], Q["S"], (22, -18)), courbe(Q["I"], Q["T"], (0, 0)), courbe(Q["N"], Q["T"], (0, 0)), courbe(Q["S"], Q["T"], (0, 0)), *[rond(Q[x], str(n), "erreur") for x, n in (("I", 5), ("N", 3), ("S", 3), ("T", 3))], t(196, 144, "île", "end"), t(362, 34, "rive nord"), t(362, 254, "rive sud"), t(552, 144, "rive est"))
    # trois façons de relier
    D = distances(); o = []; F = postier(); assert [f[0] for f in F] == [9, 15, 15]
    for u, (n, q) in enumerate(F):
        P = {x: pos(x, 28 + 252 * u, 62, 50, 62) for x in LIEUX}; o += [arete(P[e[0]], P[e[1]], "filet", 2.5) for e in LONG] + [arete(P[a], P[b], "erreur" if u else "domaine", 6) for p in q for a, b in zip(D[p][1], D[p][1][1:])] + [rond(P[x], x, "domaine" if x in "ABDE" else "texte2", 13, 14) for x in LIEUX] + [t(P["C"][0], 30, f"{' et '.join(a + b for a, b in q)} : {n} km", "middle", b=1, k=17)]
    ecrire("trois-facons", 216, "Trois façons de relier A, B, D et E deux par deux : 9, 15 et 15 kilomètres", *o)
    # le tour, numéroté
    P = {x: pos(x) for x in LIEUX}; vu = Counter(); o, z = [], []; nbr = Counter("".join(sorted(p)) for p in zip(TOUR, TOUR[1:]))
    for k, (a, b) in enumerate(zip(TOUR, TOUR[1:]), 1):
        e = "".join(sorted((a, b))); s = (0 if nbr[e] == 1 else (-9 if vu[e] else 9)); vu[e] += 1; a2, b2 = P[e[0]], P[e[1]]; u = ((b2[0] - a2[0]) ** 2 + (b2[1] - a2[1]) ** 2) ** .5; n = (-(b2[1] - a2[1]) / u * s, (b2[0] - a2[0]) / u * s); o.append(arete(a2, b2, "domaine" if nbr[e] == 2 else "texte2", 3.5, s)); m = mil(a2, b2, .5 if nbr[e] == 1 else (.36 if s > 0 else .64)); z.append(etiq((m[0] + n[0], m[1] + n[1]), str(k), 15, larg=22))
    ecrire("tour", 300, "Un tour de 62 kilomètres : les étapes sont numérotées de 1 à 13, et trois routes sont parcourues deux fois", *o, *z, *[rond(P[x], x) for x in LIEUX])
