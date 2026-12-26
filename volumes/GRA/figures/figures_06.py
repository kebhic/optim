"""Figures du chapitre 6 : trois usines et quatre villes.   python volumes/GRA/figures/figures_06.py"""
from traits import *
from figures_01 import arete, etiq, mil, rond
OFFRE, DEMANDE, COUT = [60, 30, 30], [30, 10, 40, 40], [[2, 8, 8, 4], [6, 5, 1, 9], [9, 4, 8, 1]]
def cout(x, c=COUT): return sum(q * c[i][j] for (i, j), q in x.items())
def coin(a=OFFRE, b=DEMANDE):
    """Coin nord-ouest : toujours m + n - 1 cases, avec un 0 si le plan est dégénéré."""
    o, d, x, i, j = [*a], [*b], {}, 0, 0
    while j < len(d):
        q = min(o[i], d[j]); x[i, j] = q; o[i] -= q; d[j] -= q
        if o[i] == 0 and i < len(o) - 1: i += 1
        else: j += 1
    return x
def moindre(a=OFFRE, b=DEMANDE, c=COUT):
    """Moindre coût ; à égalité, la plus grande quantité."""
    o, d, x, L, K = [*a], [*b], {}, set(range(len(a))), set(range(len(b)))
    while L and K:
        i, j = min(((i, j) for i in L for j in K), key=lambda s: (c[s[0]][s[1]], -min(o[s[0]], d[s[1]]), s)); q = min(o[i], d[j]); x[i, j] = q; o[i] -= q; d[j] -= q
        if o[i] == 0 and (len(L) > 1 or d[j] > 0): L.remove(i)
        else: K.remove(j)
    return x
def prix(x, c=COUT):
    p, q = {0: 0}, {}
    while len(p) + len(q) < len(x) + 1:
        for i, j in x:
            if i in p: q[j] = p[i] + c[i][j]
            elif j in q: p[i] = q[j] - c[i][j]
    return p, q
def ecarts(x, c=COUT): p, q = prix(x, c); return {(i, j): c[i][j] - q[j] + p[i] for i in range(len(c)) for j in range(len(c[0])) if (i, j) not in x}
def cycle(x, s):
    C = set(x) | {s}
    while 1:
        b = {a for a in C if sum(z[0] == a[0] for z in C) == 1 or sum(z[1] == a[1] for z in C) == 1}
        if not b: break
        C -= b
    T, k = [s], 0
    while len(T) < len(C): T.append(next(z for z in C if z != T[-1] and z[k] == T[-1][k])); k = 1 - k
    return T
def transport(a=OFFRE, b=DEMANDE, c=COUT, x=None):
    """Méthode des cycles : (meilleur plan, tours) ; tour = (plan avant, case, écart, cycle, quantité)."""
    x = dict(x or coin(a, b)); o = []
    while 1:
        e = ecarts(x, c); s = min(e, key=e.get)
        if e[s] >= 0: return x, o
        T = cycle(x, s); q = min(x[z] for z in T[1::2]); o.append((dict(x), s, e[s], T, q)); y = next(z for z in T[1::2] if x[z] == q); x[s] = 0
        for k, z in enumerate(T): x[z] += -q if k % 2 else q
        del x[y]
MEILLEUR, TOURS = transport()
def biparti(x, x0, y0, larg, haut, o=OFFRE, d=DEMANDE, r=17, k=15, vide="filet", gras=(), val=1):
    """Usines à gauche, villes à droite ; les routes utilisées portent leur quantité."""
    U = [(x0, y0 + haut * (i + .5) / 3) for i in range(3)]; W = [(x0 + larg, y0 + haut * (j + .5) / 4) for j in range(4)]; e = [arete(U[i], W[j], vide, 1.5) for i in range(3) for j in range(4) if (i, j) not in x]
    e += [arete(U[i], W[j], "erreur" if (i, j) in gras else "domaine", 5) for i, j in x]
    if val: e += [etiq(mil(U[i], W[j], u), str(q), 15, "erreur" if (i, j) in gras else "texte", 28) for (i, j), q in x.items() for u in [{(0, 2): .38, (0, 3): .2, (2, 1): .3, (1, 2): .35, (2, 3): .5, (0, 0): .5}.get((i, j), .4)]]
    return e + [rond(p, s, "texte", r, k) for p, s in zip(U, "ABC")] + [rond(p, str(j + 1), "domaine", r, k) for j, p in enumerate(W)] + [t(p[0] - r - 8, p[1] + 5, str(v), "end", k=15) for p, v in zip(U, o)] + [t(p[0] + r + 8, p[1] + 5, str(v), k=15) for p, v in zip(W, d)]
def grille(x, T, x0, y0, titre, cw=66, ch=46):
    e = [t(x0 + 2 * cw, y0 - 32, titre, "middle", b=1, k=17)] + [t(x0 + cw * (j + .5), y0 - 9, f"V{j + 1}", "middle", b=1) for j in range(4)] + [t(x0 - 12, y0 + ch * (i + .5) + 5, "ABC"[i], "end", b=1, k=17) for i in range(3)]
    for i in range(3):
        for j in range(4):
            k = T.index((i, j)) if (i, j) in T else None; X, Y = x0 + cw * j, y0 + ch * i; c = None if k is None else "erreur" if k % 2 else "domaine"
            if c: e.append(poly([(X, Y), (X + cw, Y), (X + cw, Y + ch), (X, Y + ch)], c, .16))
            e += [l([(X, Y), (X + cw, Y), (X + cw, Y + ch), (X, Y + ch), (X, Y)], "filet", 1.2), t(X + cw - 6, Y + 15, str(COUT[i][j]), "end", "texte2", k=14)]
            if (i, j) in x: e.append(t(X + 26, Y + 32, str(x[i, j]), "middle", b=1, k=19))
            if c: e.append(t(X + cw - 8, Y + ch - 7, "−" if k % 2 else "+", "end", c, 1, 20))
    return e
if __name__ == "__main__":
    assert [cout(p[0]) for p in TOURS] == [440, 320] and cout(MEILLEUR) == 310 and TOURS[1][0] == moindre()
    ecrire("usines", 300, "Trois usines A 60, B 30, C 30 et quatre villes 30, 10, 40, 40 ; douze routes", *biparti({}, 210, 24, 340, 268, r=22, k=18, vide="texte2"), t(210, 20, "Usines", "middle", b=1), t(550, 20, "Villes", "middle", b=1))
    ecrire("tours", 210, "Deux tours : à gauche on déplace 10 de B4 et A3 vers A4 et B3 ; à droite on déplace 10 de A2 et C4 vers C2 et A4", *grille(TOURS[0][0], TOURS[0][3], 60, 56, "Coût 440, on gagne 120"), *grille(TOURS[1][0], TOURS[1][3], 450, 56, "Coût 320, on gagne 10"))
    ecrire("meilleur", 300, "Le meilleur plan : A1 30, A3 10, A4 20, B3 30, C2 10, C4 20", *biparti(MEILLEUR, 210, 24, 340, 268, r=22, k=18), t(210, 20, "Usines", "middle", b=1), t(550, 20, "Villes", "middle", b=1))
    P2 = transport([60, 40, 30], [40, 10, 40, 40])[0]; P2 = {k: v for k, v in P2.items() if v}; assert cout(P2) == 260 and P2 == {(0, 0): 40, (0, 3): 20, (1, 2): 40, (2, 1): 10, (2, 3): 20}
    ecrire("paradoxe", 270, "À gauche, 120 tonnes pour 310 ; à droite, 130 tonnes pour 260 : A ne livre plus la ville 3", *biparti(MEILLEUR, 70, 44, 220, 224), t(180, 28, "120 t : 310", "middle", b=1, k=19), *biparti(P2, 460, 44, 220, 224, [60, 40, 30], [40, 10, 40, 40], gras=[(0, 0), (1, 2)]), t(570, 28, "130 t : 260", "middle", b=1, k=19))
