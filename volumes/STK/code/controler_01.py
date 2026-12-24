"""Rejoue les codes du chapitre 1 et recalcule ses nombres.   python volumes/STK/code/controler_01.py"""
from itertools import accumulate, permutations
from math import pi, sin, cos
from rejeu import *
rejouer("01-pourquoi-un-stock.qmd")
A, B = [100, 150, 200, 300, 250, 200], [300, 250, 200, 200, 150, 100]
cum = lambda v: list(accumulate(v, initial=0))
retard = lambda V, E: [b - a for a, b in zip(cum(E), cum(V))]
depart = lambda V, E: max(retard(V, E))
def bref(V, E, S0):  # contrôle direct, sans la formule
    s = S0
    for e, v in zip(E, V):
        s += e - v
        if s < 0: return True
    return False
cherche = lambda V, E: next(s for s in range(5000) if not bref(V, E, s))
def cadence(V, S0=0): return next(p for p in range(5000) if not bref(V, [p] * len(V), S0))
def aire(V, E, S0=0):
    s = [S0 + a - b for a, b in zip(cum(E), cum(V))]; return sum((x + y) / 2 for x, y in zip(s, s[1:]))
ecarts = lambda E: sum(abs(y - x) for x, y in zip([200] + E, E))
R = [200] * 6
eg(300 * 5000 / 1200, 1250, "transport par sac")
dit(retard(A, R) == [0, -100, -150, -150, -50, 0, 0], "retards A"); dit(retard(B, R) == [0, 100, 150, 150, 150, 100, 0], "retards B")
dit(cherche(A, R) == depart(A, R) == 0, "départ A"); dit(cherche(B, R) == depart(B, R) == 150, "départ B"); dit(bref(B, R, 149), "149 ne suffit pas")
dit([b / t for t, b in enumerate(cum(B)) if t] == [300, 275, 250, 237.5, 220, 200], "rapports B"); dit(cadence(B) == 300 and cadence(B, 150) == 200, "cadences B")
D, h = 1200, 300; gain = lambda tau, d: D * (d * tau - h * tau**2 / 2)
eg(60 / h * D, 240, "hausse, sacs"); eg(gain(.2, 60), 7200, "hausse, gain"); dit(max(range(1201), key=lambda q: gain(q / D, 60)) == 240, "hausse, recherche")
eg(.12 * 1500 + 75 + .01 * 1500 + .02 * 1500, 300, "coût de garde")
a, b = [0, 0, 3, 4], [2, 5, 6, 10]; eg(sum(sum(x <= t < y for x, y in zip(a, b)) for t in range(10)), 16, "cartons"); eg(4 * 15, 60, "sur la route")
eg(aire(A, R), 450, "aire du plan régulier"); eg(aire(A, R) * 25, 11250, "garde"); dit(ecarts(A) == 400, "écarts du plan suiveur"); eg(11250 / 400, 28.125, "seuil")
# exercices
E, V = [50, 0, 100, 0], [40, 60, 45, 50]; dit([80 - r for r in retard(V, E)][1:] == [90, 30, 85, 35] and cherche(V, E) == 50, "ex 1")
eg(80 + 25 + 8 + 24, 137, "ex 2"); eg(150 * 137, 20550, "ex 2 coût"); eg(2.4e6 / 3e5, 8, "ex 3"); eg(3e6 / 3e5, 10, "ex 3 voisin")
eg(6000 / 360 * 45, 750, "ex 4 bateau"); eg(6000 / 360 * 6, 100, "ex 4 avion"); eg(650 * 500 / 6000, 54, "ex 4", .01)
V = [80, 120, 100, 60, 90, 150]; dit(cherche(V, [100] * 6) == 0, "ex 5"); W = [150, 120, 100, 90, 80, 60]; dit(cherche(W, [100] * 6) == 70 and sorted(V, reverse=True) == W, "ex 5 décroissant")
dit(retard(W, [100] * 6)[1:] == [50, 70, 70, 60, 40, 0], "ex 5 retards"); dit(cadence(W) == 150 and cadence(W, 40) == 115, "ex 6")
dit([round((b - 40) / t, 1) for t, b in enumerate(cum(W)) if t] == [110, 115, 110, 105, 100, 93.3], "ex 6 rapports")
eg(gain(.5, 150), 45000, "ex 7"); eg(gain(.25, 150), 33750, "ex 7 limité"); eg(120 / 40, 3, "ex 8"); eg((900 + 1000) / 1000, 1.9, "ex 9"); eg(1000 / 1900, .526, "ex 9 part", 1e-3)
eg(50 + depart(B, R), 200, "ex 10"); M = [150, 150, 200, 250, 250, 200]; dit(not bref(A, M, 0), "ex 11"); eg(aire(A, M), 150, "ex 11 aire"); dit(ecarts(M) == 200, "ex 11 écarts")
cout = lambda P, x: 25 * aire(A, P) + x * ecarts(P)
dit(all((cout(M, x) < min(cout(R, x), cout(A, x))) == (18.75 < x < 37.5) for x in [k / 8 for k in range(400)]), "ex 11 intervalle"); eg(cout(M, 28.125), 9375, "ex 11 au seuil")
n = 200000; al = .5; s = m = 0
for k in range(n): s += D * al * sin(2 * pi * (k + .5) / n) / n; m = max(m, s)
eg(m, al * D / pi, "ex 12 départ", 1e-6); eg(m, 191, "ex 12", 1e-3); eg(sum(al * D / 2 / pi * (1 + cos(2 * pi * k / n)) for k in range(n)) / n, 95.5, "ex 12 moyen", 1e-3)
bilan()
