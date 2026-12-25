"""Figures du chapitre 5, calculées à partir des données du texte.   python volumes/INT/figures/figures_05.py"""
import random
from traits import *
DEM = (2, 6, 10); TIERS = (1 / 3,) * 3
gain = lambda x, y, d: 300 * x + 800 * min(y, d)
yaourt = lambda y: min(40 - 2 * y, (168 - 14 * y) / 3)
moyen = lambda y, D=DEM, P=TIERS: sum(p * gain(yaourt(y), y, d) for d, p in zip(D, P))
if __name__ == "__main__":
    # 1. ce que l'on vend, jette et refuse
    o = []; yb = 236; u = 17
    for g, (x, y) in enumerate(((28, 6), (36, 2))):
        x0 = 40 + g * 376; o += [t(x0, 22, f"Plan ({x}, {y})", b=1), l([(x0, 44), (x0, yb), (x0 + 330, yb)])]
        for k, d in enumerate(DEM):
            X = x0 + 18 + k * 106; v = min(y, d); o += [f'<rect x="{X}" y="{yb - v * u}" width="78" height="{v * u}" fill="var(--domaine)" fill-opacity=".62"/>', t(X + 39, yb + 20, f"demande {d}", "middle", k=13)]
            if y > d: o.append(f'<rect x="{X}" y="{yb - y * u}" width="78" height="{(y - d) * u}" fill="var(--erreur)" fill-opacity=".5"/>')
            if d > y: o.append(f'<rect x="{X}" y="{yb - d * u}" width="78" height="{(d - y) * u}" fill="none" stroke="var(--texte)" stroke-width="1.5" stroke-dasharray="5 4"/>')
            o.append(t(X + 39, yb - max(y, d) * u - 7, nb(gain(x, y, d)), "middle", b=1, k=14))
    for X, s, r in ((40, "vendu", 'fill="var(--domaine)" fill-opacity=".62"'), (190, "jeté", 'fill="var(--erreur)" fill-opacity=".5"'), (330, "client refusé", 'fill="none" stroke="var(--texte)" stroke-width="1.5" stroke-dasharray="4 3"')): o += [f'<rect x="{X}" y="276" width="18" height="16" {r}/>', t(X + 26, 289, s)]
    ecrire("demande", 302, "Le plan de 6 caisses en jette 4 quand la demande est de 2 ; le plan de 2 caisses vend toujours tout", *o)
    # 2. gain annoncé et gain moyen
    X = lambda y: 96 + y * 72; Y = lambda g: 268 - (g - 10000) * .068; Q = [k / 20 for k in range(0, 161)]
    ecrire("moyenne", 322, "Le gain annoncé culmine à 13 200 pour 6 caisses ; le gain moyen culmine à 12 400 pour 2 caisses", l([(96, 26), (96, 268), (X(8.6), 268)]), l([(X(y), Y(300 * yaourt(y) + 800 * min(y, 6))) for y in Q], "texte2", 2.5, "7 5"), l([(X(y), Y(moyen(y))) for y in Q], "domaine", 4), f'<circle cx="{X(6)}" cy="{Y(13200):.1f}" r="5" fill="var(--texte2)"/>', t(X(6), Y(13200) - 12, "annoncé : 13 200", "middle"), f'<circle cx="{X(6)}" cy="{Y(moyen(6)):.1f}" r="5" fill="var(--erreur)"/>', t(X(5.75), Y(moyen(6)) + 32, "en réalité : 12 133", "end", "erreur"), opt(X(2), Y(12400), "12 400 DA", 0, 22), *[t(X(k), 290, str(k), "middle") for k in range(9)], *[t(86, Y(v) + 5, nb(v), "end") for v in (10000, 11000, 12000, 13000)], t(X(8.6), 314, "caisses de fromage fabriquées", "end"), t(106, 30, "gain, en dinars"))
    # 3. les quatre gains
    X = lambda g: 70 + (g - 12000) * .5; y = 130; V = (12133.33, 12400, 12933.33, 13200); o = [l([(X(12000), y), (X(13300), y)], "texte", 2)]
    for g, a, b, h in zip(V, ("plan du", "meilleur", "information", "gain"), ("comptable", "en moyenne", "parfaite", "annoncé"), (0, 1, 0, 0)): o += [opt(X(g), y, nb(g), 0, -44) if h else f'<circle cx="{X(g):.1f}" cy="{y}" r="6" fill="var(--texte)"/>' + t(X(g), y - 24, nb(g), "middle", b=1), t(X(g), y + 32, a, "middle"), t(X(g), y + 51, b, "middle")]
    for a, b, s in ((V[0], V[1], "267"), (V[1], V[2], "533")): o += [l([(X(a), 72), (X(a), 62), (X(b), 62), (X(b), 72)], "domaine", 2), t((X(a) + X(b)) / 2, 52, s, "middle", "domaine", 1)]
    o += [t((X(V[0]) + X(V[1])) / 2, 26, "bon modèle", "middle", "domaine"), t((X(V[1]) + X(V[2])) / 2, 26, "prévision parfaite", "middle", "domaine")]
    ecrire("ordre", 200, "Quatre gains dans l'ordre : 12 133, 12 400, 12 933 et 13 200", *o)
    # 4. journées tirées au hasard
    r = random.Random(5); s = 0; C = []
    for n in range(1, 1001): s += gain(28, 6, r.choice(DEM)); C.append((n, s / n))
    X = lambda n: 96 + n * .615; Y = lambda g: 262 - (g - 10000) * .066
    ecrire("simulation", 314, "Le gain moyen du plan (28, 6) s'approche de 12 133 et reste sous 12 400", l([(96, 26), (96, 262), (X(1035), 262)]), l([(X(0), Y(12400)), (X(1000), Y(12400))], "domaine", 3.5), l([(X(n), Y(g)) for n, g in C], "erreur", 2.5), t(X(1000), Y(12400) - 12, "plan (36, 2) : 12 400", "end", "domaine", 1), l([(X(0), Y(36400 / 3)), (X(1000), Y(36400 / 3))], "texte", 1.3, "6 5"), t(X(1000), Y(12133) + 36, "plan (28, 6) : vers 12 133", "end", "erreur", 1), *[t(X(k), 283, str(k), "middle") for k in (0, 250, 500, 750, 1000)], *[t(86, Y(v) + 5, nb(v), "end") for v in (10000, 11000, 12000, 13000)], t(X(1035), 307, "nombre de journées", "end"), t(106, 30, "gain moyen depuis le début"))
    print("fin de la courbe", C[-1], "au-dessus de 12 400 en dernier au jour", max([n for n, g in C if g > 12400], default=0))
