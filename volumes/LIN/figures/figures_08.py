"""Figures du chapitre 8, calculées à partir des données du texte.   python volumes/LIN/figures/figures_08.py"""
from fractions import Fraction as Fr
from traits import *
from figures_01 import A, B, G
from figures_03 import fleche
from figures_05 import revise
from figures_07 import etat, tient
EAU = (1, 2, 2)
def resoudre(b=B, c=G, A=A):
    e = revise(A, b, c)[-1]; x = [Fr(0)] * (len(A) + len(c))
    for j, v in zip(e[0], e[2]): x[j] = v
    return tuple(x[:len(c)]), sum(Fr(u) * v for u, v in zip(c, x)), tuple(e[3])
def balayer(base, b0, d, t, fin, c=G, A=A, sens=1):
    """Fait varier b = b0 + t d. Chaque ligne : début, fin, base, plan (constante, pente), gain (constante, pente). fin=None : sans limite."""
    L = []; base = base[:]
    for _ in range(50):
        V, p, y, r, T = etat(base, A, b0, c); q = [sum(u * v for u, v in zip(k, d)) for k in V]; N = [(-p[i] / q[i], i) for i in range(len(p)) if q[i] * sens < 0]; N = [(u, i) for u, i in N if (u - t) * sens >= 0]; u, s = min(N, key=lambda z: (z[0] * sens, z[1])) if N else (None, None); g = (sum(k * v for k, v in zip(y, b0)), sum(k * v for k, v in zip(y, d)))
        L.append((t, u, base[:], list(zip(p, q)), g))
        if u is None or (fin is not None and (u - fin) * sens >= 0): return L
        H = [j for j in range(len(r)) if j not in base and T[s][j] < 0]
        if not H: L.append((u, None, None, None, None)); return L
        k = min(H, key=lambda j: (r[j] / T[s][j], j)); base[s] = k; t = u
def droites(f, ts): return [resoudre(*f(t)) for t in ts]
if __name__ == "__main__":
    T = balayer([2, 4, 5], (0, 70, 80), (1, 0, 0), Fr(0), None); assert [(e[0], e[1], e[4]) for e in T] == [(0, 35, (0, 6)), (35, 70, (140, 2)), (70, None, (280, 0))]
    # 1. le plan selon les tomates
    X = lambda u: 74 + 6.6 * u; Y = lambda v: 214 - 2.4 * v; J, S = lambda u: float(resoudre((u, 70, 80))[0][0]), lambda u: float(resoudre((u, 70, 80))[0][2]); P = (0, 35, 70, 100); assert [(J(u), S(u)) for u in P] == [(0, 0), (0, 35), (70, 0), (70, 0)]
    o = [l([(X(v), 24), (X(v), 214)], "texte2", 1.4, "5 5") for v in (35, 70)] + [l([(74, 20), (74, 214), (X(98), 214)]), l([(X(u), Y(S(u))) for u in P[:3]] + [(X(97), Y(0))], "texte2", 5), l([(X(u), Y(J(u))) for u in P[:3]] + [(X(97), Y(70))], "domaine", 5)]
    o += [t(X(60), Y(58), "jus", "end", "domaine", 1), t(X(20), Y(32), "sauce", "end", b=1), t(84, 26, "lots")] + [t(X(u), 234, str(u), "middle") for u in (0, 35, 70)] + [t(X(98), 258, "tonnes de tomates", "end")] + [t(66, Y(v) + 5, str(v), "end") for v in (35, 70)]
    ecrire("plan-tomates", 268, "La sauce monte jusqu'à 35 lots puis descend à 0, le jus monte de 0 à 70 lots entre 35 et 70 tonnes", *o)
    # 2. le gain selon le gain de la sauce
    SOM = ((0, 20, 0), (0, 10, 20), (10, 0, 30), (0, 0, 35)); W = lambda s: max(4 * x + 9 * y + s * z for x, y, z in SOM); assert all(W(Fr(k, 4)) == resoudre(c=(4, 9, Fr(k, 4)))[1] for k in range(0, 49)); X = lambda s: 74 + 66 * (s - 1); Y = lambda v: 262 - (v - 160) * 1.15
    o = [l([(74, 18), (74, 262), (X(10.2), 262)])] + [l([(X(v), Y(W(v))), (X(v), 262)], "texte2", 1.4, "5 5") for v in (4.5, 5, 8)] + [l([(X(1), Y(180)), (X(4.5), Y(180)), (X(5), Y(190)), (X(8), Y(280)), (X(9.9), Y(346.5))], "domaine", 5)]
    o += [t(X(2.7), Y(180) - 14, "20 de concentré", "middle", b=1), t(X(6.35), Y(236) - 12, "10 de jus, 30 de sauce", "end", b=1), t(X(8.75), Y(312), "35 de sauce", "end", b=1), opt(X(6), Y(220), "220", 30, 16)] + [t(X(v), 282, n, a) for v, n, a in ((4.5, "4,5", "end"), (5, "5", "start"), (6, "6", "middle"), (8, "8", "middle"))] + [t(X(10.2), 306, "gain d'un lot de sauce", "end"), t(66, Y(180) + 5, "180", "end"), t(66, Y(280) + 5, "280", "end"), t(84, 24, "gain total")]
    ecrire("gain-sauce", 316, "La courbe est plate, puis monte de plus en plus vite ; le plan change à 4,5, à 5 et à 8", *o)
    # 3. eau et gain
    F = [(sum(p * q for p, q in zip(EAU, x)), sum(p * q for p, q in zip(G, x))) for x in ((0, 0, 0), (0, 20, 0), (0, 10, 20), (10, 0, 30))]; assert F == [(0, 0), (40, 180), (60, 210), (70, 220)]; X = lambda e: 84 + 7.6 * e; Y = lambda g: 252 - .95 * g; Z = [(40, 160), (70, 210)]; assert (sum(p * q for p, q in zip(EAU, (40, 0, 0))), 4 * 40) == Z[0] and (sum(p * q for p, q in zip(EAU, (0, 0, 35))), 6 * 35) == Z[1]
    o = [poly([(X(e), Y(g)) for e, g in F] + [(X(70), Y(0))], "domaine", .16), l([(84, 20), (84, 252), (X(82), 252)]), l([(X(e), Y(g)) for e, g in F], "domaine", 5)] + [f'<circle cx="{X(e):.1f}" cy="{Y(g):.1f}" r="8" fill="var(--domaine)"/>' for e, g in F] + [f'<circle cx="{X(e):.1f}" cy="{Y(g):.1f}" r="6.5" fill="var(--texte2)"/>' for e, g in Z]
    o += [t(X(40) - 12, Y(180) - 8, "20 de concentré", "end", b=1), t(X(60) - 6, Y(210) - 14, "mélange", "end", b=1), t(X(70) + 12, Y(220) - 4, "le plus de gain", b=1), t(X(40) + 14, Y(160) + 10, "jus seul"), t(X(70) + 14, Y(210) + 14, "sauce seule")] + [t(X(e), 272, str(e), "middle") for e in (0, 40, 60, 70)] + [t(X(82), 296, "eau utilisée", "end"), t(76, Y(220) + 2, "220", "end"), t(76, Y(180) + 5, "180", "end"), t(94, 26, "gain")]
    ecrire("eau", 306, "Les meilleurs compromis entre l'eau et le gain ; le jus seul et la sauce seule sont en dessous", *o)
    # 4. combien acheter
    X = lambda q: 90 + 6 * q; Y = lambda p: 226 - 26 * p
    o = [l([(90, 20), (90, 226), (X(100), 226)]), l([(X(0), Y(7.4)), (X(0), Y(6)), (X(35), Y(6)), (X(35), Y(2)), (X(70), Y(2)), (X(70), Y(0))], "domaine", 5), l([(X(0), Y(3)), (X(35), Y(3))], "erreur", 2, "6 5"), l([(X(0), Y(1.5)), (X(70), Y(1.5))], "erreur", 2, "6 5"), f'<circle cx="{X(35)}" cy="{Y(3)}" r="8" fill="var(--erreur)"/>', f'<circle cx="{X(70)}" cy="{Y(1.5)}" r="8" fill="var(--erreur)"/>', t(X(35) + 14, Y(3) - 10, "prix 3 : 35 tonnes", c="erreur", b=1), t(X(70) + 14, Y(1.5) + 2, "prix 1,5 : 70 tonnes", c="erreur", b=1), t(X(17), Y(6) - 12, "une tonne vaut 6", "middle"), t(X(60), Y(2) - 9, "elle vaut 2", "middle")]
    o += [t(X(q), 246, str(q), "middle") for q in (0, 35, 70)] + [t(80, Y(p) + 5, str(p), "end") for p in (2, 6)] + [t(X(100), 270, "tonnes achetées", "end"), t(100, 26, "prix d'une tonne")]
    ecrire("demande", 280, "Selon le prix du marché, l'usine achète 0, 35 ou 70 tonnes", *o)
