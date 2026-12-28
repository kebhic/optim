"""Figures du chapitre 1 : les profils, les dix paires, les trois seuils et les options restantes.   python volumes/MCD/figures/figures_01.py"""
from traits import *
from sites import *
def disque(x, y, c, r=7): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="var(--{c})"/>'
def note(x, y, s, a="start", k=17, c="texte"):
    w = .58 * k * len(s) + 8; return f'<rect x="{x - (4 if a == "start" else w / 2 if a == "middle" else w - 4):.1f}" y="{y - k + 1:.1f}" width="{w:.1f}" height="{k + 5}" fill="var(--fond)"/>' + t(x, y, s, a, c, 1, k)
def case(x, y, w, h, c, o=1, s="none"): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="var(--{c})" fill-opacity="{o}" stroke="{s}"/>'
fr = lambda v: f"{v:g}".replace(".", ",")
if __name__ == "__main__":
    X = lambda k: 110 + 175 * k; Y = lambda v: 300 - 240 * v; N = notes(); e = []
    for k, (n, u) in enumerate(zip(CRITERES, ("millions", "minutes", "", "sur 10"))): j = SITES[:, k]; m, p = (j.min(), j.max())[::SENS[k]]; e += [l([(X(k), Y(0)), (X(k), Y(1))], "texte2", 1.6), t(X(k), 14, n, "middle", b=1, k=18), t(X(k), 45, fr(p), "middle", "texte2", k=16), t(X(k), 324, fr(m), "middle", "texte2", k=16)] + ([t(X(k), 351, u, "middle", "texte2", k=15)] if u else [])
    for i, c, w, d in ((0, "texte2", 2, ""), (1, "texte2", 2, "10 5"), (4, "texte2", 2, "3 4"), (2, "erreur", 4.5, "10 6"), (3, "domaine", 5, "")): e.append(l([(X(k), Y(N[i, k])) for k in range(4)], c, w, d)); e += [disque(X(k), Y(N[i, k]), c, 6 if i in (2, 3) else 4) for k in range(4)]
    F = {0: N[0, 3], 1: N[1, 3], 2: N[2, 3], 3: N[3, 3], 4: N[4, 3]}; e += [t(X(3) + 16, Y(F[3]) + 6, "D", c="domaine", b=1, k=20), t(X(3) + 16, Y(F[2]) + 6, "C", c="erreur", b=1, k=20), t(X(3) + 16, Y(F[1]) + 6, "B", c="texte2", b=1, k=18), t(X(3) + 16, Y(0) + 6, "A, E", c="texte2", b=1, k=18), t(X(0) - 18, Y(1) + 6, "le meilleur", "end", "texte2", k=15), t(X(0) - 18, Y(0) + 6, "le pire", "end", "texte2", k=15)]
    ecrire("profils", 364, "Profils des cinq sites sur quatre critères : la ligne de D reste au-dessus de celle de C, ou la touche", *e)
    X = lambda k: 240 + 82 * k; Y = lambda k: 58 + 52 * k; e = [t(X(k) + 38, 44, NOMS[k], "middle", b=1, k=20) for k in range(1, 5)]
    for i in range(4):
        e.append(t(X(1) - 22, Y(i) + 32, NOMS[i], "end", b=1, k=20))
        for j in range(i + 1, 5): a, b = int((SITES[i] * SENS > SITES[j] * SENS).sum()), int((SITES[i] * SENS < SITES[j] * SENS).sum()); d = domine(SITES[i], SITES[j]) or domine(SITES[j], SITES[i]); e += [case(X(j), Y(i), 76, 46, "domaine" if d else "texte2", 1 if d else .16), t(X(j) + 38, Y(i) + 30, f"{a} – {b}", "middle", "fond" if d else "texte", 1, 19)]
    ecrire("paires", 290, "Tableau des dix paires de sites : seule la paire C contre D, zéro à trois, est réglée", *e, t(X(1) - 22, 282, "Paire réglée :", "end", "texte2", k=16), case(X(1) - 10, 268, 22, 16, "domaine"), t(X(1) + 20, 282, "D domine C", c="texte2", k=16))
    L = [("au départ", [0, 1, 2, 3, 4]), ("coût ≤ 65", [0, 1, 4]), ("étals ≥ 100", [0, 1]), ("calme ≥ 5", [1])]; e = []
    for k, (n, R) in enumerate(L):
        x = 40 + 180 * k; e.append(t(x + 62, 30, n, "middle", b=1, k=18))
        for i in range(5): g = i in R; der = k and i in L[k - 1][1] and not g; e += ([case(x, 46 + 48 * i, 124, 40, "domaine", 1 if k == 3 else .22), t(x + 62, 46 + 48 * i + 27, NOMS[i], "middle", "fond" if k == 3 else "texte", 1, 20)] if g else [case(x + .7, 46.7 + 48 * i, 122.6, 38.6, "fond", 0, "var(--erreur)"), t(x + 62, 46 + 48 * i + 27, NOMS[i], "middle", "erreur", 0, 18), l([(x + 40, 46 + 48 * i + 20), (x + 84, 46 + 48 * i + 20)], "erreur", 2.5)] if der else [])
        if k: e += [l([(x - 48, 162), (x - 14, 162)], "texte2", 2.5), poly([(x - 8, 162), (x - 20, 155), (x - 20, 169)], "texte2")]
    ecrire("seuils", 296, "Trois seuils successifs : le coût élimine C et D, les étals éliminent E, le calme élimine A, il reste B", *e)
    X = lambda k: 100 + 62 * (k - 1); Y = lambda p: 300 - 250 * p; e = [l([(X(1), Y(0)), (X(10) + 20, Y(0))], "texte", 2)] + [z for v, s in ((0, "0"), (.25, "25 %"), (.5, "50 %"), (.75, "75 %"), (1, "100 %")) for z in (l([(X(1), Y(v)), (X(10) + 20, Y(v))], "texte2", .7), t(X(1) - 12, Y(v) + 6, s, "end", k=15))] + [t(X(k), 322, str(k), "middle", k=16) for k in range(1, 11)] + [t(X(5.5), 350, "nombre de critères", "middle", "texte2", k=17)]
    for n, c, d, w in ((5, "texte2", "8 5", 3), (20, "domaine", "", 4.5), (100, "texte", "3 4", 3)): P = [(X(k), Y(moyenne_restantes(n, k) / n)) for k in range(1, 11)]; e += [l(P, c, w, d)] + [disque(a, b, c, 5) for a, b in P]
    ecrire("restantes", 366, "Part des options non dominées : elle monte vers 100 pour cent quand le nombre de critères augmente", *e, *[z for y, n, c, d, w in ((.42, "5 options", "texte2", "8 5", 3), (.29, "20 options", "domaine", "", 4.5), (.16, "100 options", "texte", "3 4", 3)) for z in (l([(X(7), Y(y)), (X(7) + 44, Y(y))], c, w, d), note(X(7) + 56, Y(y) + 6, n, c=c))])
