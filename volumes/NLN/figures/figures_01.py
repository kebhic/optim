"""Figures du chapitre 1 : la carte du séchoir, les trois parts, les deux coupes et la carte des machines.   python volumes/NLN/figures/figures_01.py"""
from traits import *
from niveaux import *
fr = lambda v: f"{v:g}".replace(".", ",")
def fleche(x0, y0, x1, y1, c, w=4):
    from math import atan2, cos, sin
    a = atan2(y1 - y0, x1 - x0); return l([(x0, y0), (x1 - 9 * cos(a), y1 - 9 * sin(a))], c, w) + poly([(x1, y1)] + [(x1 - 17 * cos(a + s), y1 - 17 * sin(a + s)) for s in (.42, -.42)], c)
def axes(X, Y, xs, ys, nx, ny, x1, y1): return [l([(X(0), Y(0)), (X(x1), Y(0))], "texte", 2), l([(X(0), Y(0)), (X(0), Y(y1))], "texte", 2)] + [t(X(v), Y(0) + 22, str(v), "middle", k=16) for v in xs] + [t(X(0) - 12, Y(v) + 6, str(v), "end", k=16) for v in ys] + [t((X(0) + X(x1)) / 2, Y(0) + 45, nx, "middle", "texte2", k=17), t(X(0) + 12, Y(y1) + 12, ny, "start", "texte2", k=17)]
def note(x, y, s, a="start", k=18):
    """Texte gras sur un fond, pour rester lisible au-dessus d'une courbe."""
    w = .58 * k * len(s) + 8; return f'<rect x="{x - (4 if a == "start" else w / 2):.1f}" y="{y - k + 1:.1f}" width="{w:.1f}" height="{k + 5}" fill="var(--fond)"/>' + t(x, y, s, a, b=1, k=k)
def rond(x, y): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="var(--optimum)" stroke="var(--suropt)" stroke-width="2"/>'
def disque(x, y, c, r=7): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="var(--{c})"/>'
if __name__ == "__main__":
    X = lambda x: 70 + 68 * x; Y = lambda y: 350 - 56 * y; x = np.linspace(.6, 9.4, 400); y = np.linspace(.5, 5.6, 400)
    e = [l([(X(a), Y(b)) for a, b in P], "domaine", 2.2) for v, P in niveaux(f, x, y, (12.2, 13, 14, 16, 19))]
    for v, a, d in ((13, 1, .7), (14, 1, .9), (16, 1, 1.0), (19, 1, 1.05)):
        s = 4 + d * (np.sqrt(v - 12) * 1.35); r = [b for b in np.linspace(2, 5.5, 700)]; k = min(r, key=lambda b: abs(f(s, b) - v)); e += [f'<rect x="{X(s) - 15:.1f}" y="{Y(k) - 11:.1f}" width="30" height="21" fill="var(--fond)"/>', t(X(s), Y(k) + 6, str(v), "middle", "domaine", 1, 16)]
    ecrire("carte-sechoir", 410, "Carte des coûts du séchoir : des courbes fermées autour du point 4 et 2, où le coût est 12", *axes(X, Y, range(0, 10), range(0, 6), "chauffage x", "ventilation y", 9.6, 5.9), *e, fleche(X(2), Y(4), X(2) - 48, Y(4) - 40, "erreur"), fleche(X(2), Y(4), X(2) + 48, Y(4) + 40, "texte"), disque(X(2), Y(4), "texte"), note(X(2) + 14, Y(4) - 14, "départ, 14", k=17), rond(X(4), Y(2)), t(X(4) + 16, Y(2) + 6, "12", "start", b=1, k=19))
    X = lambda v: 150 + 34 * v; e = []
    for i, (a, b) in enumerate(((2, 4), (4, 2), (8, 1))):
        P = (a, 2 * b, 32 / a / b); u = 0; h = 22 + 62 * i; e.append(t(138, h + 27, f"({a} ; {b})", "end", b=1, k=18))
        for v, c_, w in zip(P, ("domaine", "texte2", "erreur"), ("chauffer", "ventiler", "pertes")): e += [f'<rect x="{X(u):.1f}" y="{h}" width="{34 * v - 3:.1f}" height="40" fill="var(--{c_})"/>', t(X(u + v / 2) - 1, h + 27, fr(v), "middle", "fond", 1, 18)]; u += v
        e += [f'<rect x="{X(u) + 10:.1f}" y="{h + 4}" width="44" height="32" fill="var(--optimum)"/>' if i == 1 else "", t(X(u) + 32, h + 27, fr(u), "middle", "suropt" if i == 1 else "texte", 1, 20)]
    ecrire("trois-parts", 250, "Les trois parts du coût pour trois réglages ; elles sont égales au meilleur réglage", *e, *[z for k, (c_, w) in enumerate((("domaine", "chauffer"), ("texte2", "ventiler"), ("erreur", "pertes"))) for z in (f'<rect x="{150 + 170 * k}" y="212" width="18" height="18" fill="var(--{c_})"/>', t(176 + 170 * k, 227, w, k=17))])
    X = lambda s: 380 + 250 * s; Y = lambda v: 252 - 100 * (v - 3.8); T = np.linspace(-1, 1, 61)
    assert all(abs(c(1 + s, 1) - 5 - s * s) + abs(c(1 + s, 1 - s) - 5 + s * s) < 1e-12 for s in T)
    ecrire("selle-coupes", 322, "Une machine change seule : le coût monte. Les deux changent en sens contraire : il descend", l([(110, 262), (650, 262)], "texte", 2), *[t(X(s), 284, n, "middle", k=16) for s, n in ((-1, "−1"), (-.5, "−0,5"), (0, "0"), (.5, "0,5"), (1, "1"))], t(380, 306, "changement s", "middle", "texte2", k=17), l([(X(s), Y(c(1 + s, 1))) for s in T], "texte2", 3.5, "8 5"), l([(X(s), Y(c(1 + s, 1 - s))) for s in T], "domaine", 4), disque(380, Y(5), "texte"), t(380, Y(5) - 16, "5", "middle", b=1, k=19), t(X(.62), Y(5.9), "une seule machine", "end", "texte2", 1, 18), t(X(.42), Y(4.3), "les deux", "end", "domaine", 1, 18), t(X(1) + 10, Y(6) + 6, "6", b=1, c="texte2", k=18), t(X(1) + 10, Y(4) + 6, "4", b=1, c="domaine", k=18))
    X = lambda x: 190 + 128 * x; Y = lambda y: 380 - 118 * y; x = np.linspace(0, 3.05, 400); e = []
    for v, P in niveaux(c, x, x, (4.3, 5, 6, 7.5, 9)): e.append(l([(X(a), Y(b)) for a, b in P], "domaine", 3 if v == 5 else 2, "" if v != 5 else "9 5"))
    e += [z for v, s in ((9, .1056), (7.5, .2929), (6, .5528), (6, 1.4472), (7.5, 1.7071), (9, 1.8944)) for z in (f'<rect x="{X(s) - 15:.1f}" y="{Y(s) - 11:.1f}" width="30" height="21" fill="var(--fond)"/>', t(X(s), Y(s) + 6, fr(v), "middle", "domaine", 1, 16))]; assert all(abs(c(s, s) - v) < 1e-3 for v, s in ((9, .1056), (7.5, .2929), (6, .5528), (6, 1.4472), (7.5, 1.7071), (9, 1.8944)))
    ecrire("carte-selle", 440, "Carte du coût des deux machines : une selle au point 1 et 1, et deux meilleurs choix au bord", *axes(X, Y, range(4), range(4), "heures de la machine 1", "heures de la machine 2", 3.25, 3.2), *e, disque(X(1), Y(1), "texte"), note(X(1) + 26, Y(1) - 16, "selle, 5"), *[z for a, b in ((2.5, 0), (0, 2.5)) for z in (rond(X(a), Y(b)), note(X(a) + (18 if b else 0), Y(b) + (6 if b else -20), "3,75", "start" if b else "middle"))])
