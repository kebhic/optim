"""Figures du chapitre 2 : une descente sur la carte, trois pas, un creux allongé, un changement d'unité.   python volumes/NLN/figures/figures_02.py"""
from traits import *
from niveaux import *
from figures_01 import axes, disque, note, rond
def chemin(P, X, Y, c="texte", w=2.5, r=4.5): return [l([(X(a), Y(b)) for a, b in P], c, w)] + [disque(X(a), Y(b), c, r) for a, b in P]
def creux(u, v): return (u * u + 9 * v * v) / 2
if __name__ == "__main__":
    X = lambda x: 70 + 68 * x; Y = lambda y: 350 - 56 * y; x = np.linspace(.6, 9.4, 400); y = np.linspace(.5, 5.6, 400); P = descendre(pentes, (2, 4), .5, 12)
    e = [l([(X(a), Y(b)) for a, b in L], "domaine", 2) for v, L in niveaux(f, x, y, (12.2, 13, 14, 16, 19))]
    ecrire("descente-carte", 410, "Une descente de pas 0,5 sur la carte des coûts, du point 2 et 4 vers le point 4 et 2", *axes(X, Y, range(10), range(6), "chauffage x", "ventilation y", 9.6, 5.9), *e, *chemin(P, X, Y), note(X(2) + 14, Y(4) - 14, "départ, 14", k=17), rond(X(4), Y(2)), note(X(4) + 18, Y(2) + 7, "12", k=19))
    X = lambda k: 90 + 30 * k; Y = lambda v: 250 - 100 * (v - 11.7); e = [l([(90, 250), (700, 250)], "texte", 2), l([(90, 250), (90, 20)], "texte", 2)] + [t(X(k), 272, str(k), "middle", k=16) for k in range(0, 21, 5)] + [z for v in (12, 13, 14) for z in (l([(84, Y(v)), (90, Y(v))], "texte", 1.5), t(78, Y(v) + 6, str(v), "end", k=16))]
    for p, c, d in ((.1, "texte2", "8 5"), (.8, "domaine", ""), (1.2, "erreur", "")): Q = [f(*z) for z in descendre(pentes, (2, 4), p, 20)]; e += [l([(X(k), Y(v)) for k, v in enumerate(Q)], c, 3, d)] + [disque(X(k), Y(v), c, 4) for k, v in enumerate(Q)]
    ecrire("trois-pas", 314, "Le coût selon l'étape pour trois pas : 0,1 descend lentement, 0,8 descend vite, 1,2 rebondit", *e, t(395, 297, "étape", "middle", "texte2", k=17), t(X(5), Y(13.4), "pas 0,1", c="texte2", b=1, k=18), t(X(11), Y(11.79), "pas 0,8", c="domaine", b=1, k=18), t(X(13), Y(13.02), "pas 1,2", "middle", "erreur", 1, 18))
    X = lambda u: 380 + 33 * u; Y = lambda v: 138 - 40 * v; u = np.linspace(-10.5, 10.5, 500); v = np.linspace(-3.25, 3.25, 400); P = descendre(lambda a, b: (a, 9 * b), (9, 1), .2, 14)
    assert all(abs(a - 9 * .8 ** k) + abs(b - (-.8) ** k) < 1e-9 for k, (a, b) in enumerate(P))
    ecrire("zigzag", 278, "Un creux allongé : la descente traverse le creux à chaque étape", *[l([(X(a), Y(b)) for a, b in L], "domaine", 2) for w, L in niveaux(creux, u, v, (3, 10, 20, 32, 45))], *chemin(P, X, Y), note(X(9) + 4, Y(1) - 16, "départ", "middle", 17), rond(X(0), Y(0)))
    e = []
    for g0, k, p, vmax, ti, nm in ((lambda a, b: (a, b), 1, .8, 5.6, "unité : y", "16 étapes"), (lambda a, b: (a, b / 2), 2, 2, 9, "unité : v = 2y", "10 étapes")):
        x0 = 60 if k == 1 else 440; X = lambda x: x0 + 34 * x; Y = lambda z: 330 - 34 * z; F_ = lambda x, z: x + 2 * z / k + 32 * k / (x * z); G = lambda x, z: (1 - 32 * k / (x * x * z), 2 / k - 32 * k / (x * z * z)); x = np.linspace(.6, 8.6, 400); z = np.linspace(.5, 8.6, 400)
        P = [q for q in descendre(G, (2, 4 * k), p, 16) if q[1] < 8.7]; e += axes(X, Y, range(0, 9, 2), range(0, 9, 2), "x", ti, 8.8, 8.9) + [l([(X(a), Y(b)) for a, b in L], "domaine", 2) for w, L in niveaux(F_, x, z, (12.2, 13, 14))] + chemin(P, X, Y, r=4) + [rond(X(4), Y(2 * k)), t(X(8.8), 48, nm, "end", b=1, k=18)]
    ecrire("deux-unites", 390, "Le même problème avec deux unités : le creux devient plus rond et la descente plus courte", *e)
