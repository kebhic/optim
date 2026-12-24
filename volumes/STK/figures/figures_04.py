"""Figures du chapitre 4, calculées à partir des données du texte.   python volumes/STK/figures/figures_04.py"""
from traits import *
pt = lambda x, y, c="texte", r=5.5: f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="var(--{c})"/>'
# 1. trop tard, trop tôt (sacs, jours)
yb = 205; Y = lambda q: yb - q * .72
def panneau(x, e, titre, bas):
    X = lambda t: x + t * 2.75; c = "erreur" if e > 0 else "domaine"; f = 50 + e; z = -4 * e
    p = [(X(0), Y(200)), (X(50), Y(0)), (X(55), Y(0)), (X(55), Y(200)), (X(105), Y(0))] if e > 0 else [(X(0), Y(200)), (X(45), Y(20)), (X(45), Y(220)), (X(95), Y(20))]
    o = l([(X(0), 40), (X(0), 262)]) + l([(X(0), yb), (X(108), yb)]) + t(X(52), 24, titre, "middle", b=1) + t(X(52), 290, bas, "middle")
    if e > 0: p1 = l([(X(49), yb + 7), (X(56), yb + 7)], "erreur", 8); o += p1 + t(X(f) + 8, yb + 26, "20 sacs manquent", k=14)
    else: o += poly([(X(0), Y(0)), (X(0), Y(20)), (X(95), Y(20)), (X(95), Y(0))], "erreur", .28) + t(X(f) + 10, yb + 24, "20 sacs de trop", k=14)
    return o + l(p, "domaine", 3.5) + t(X(0) - 8, Y(200) + 5, "200", "end", k=14) + t(X(0) - 8, yb + 5, "0", "end", k=14) + t(X(f), 259, f"jour {f}", "middle", k=14)
ecrire("avance", 305, "Cinq jours de retard font manquer 20 sacs. Cinq jours d'avance laissent 20 sacs inutiles", panneau(62, 5, "Commander trop tard", "des clients repartent"), panneau(442, -5, "Commander trop tôt", "des sacs dorment"))
# 2. position et dépôt, délai de 70 jours
X = lambda t: 80 + t * 2.75; yb = 330; Y = lambda q: yb - q * .6; pos, dep = [], []
for i in range(4): pos += [(X(50 * i), Y(280)), (X(50 * i), Y(480))]
pos.append((X(200), Y(280))); dep = [(X(0), Y(80)), (X(20), Y(0))]
for i in range(4): dep += [(X(20 + 50 * i), Y(200)), (X(min(70 + 50 * i, 200)), Y(0 if i < 3 else 80))]
ya = 372
ecrire("position", 402, "La position descend à 280 sacs et remonte à 480 à chaque commande. Le dépôt varie de 0 à 200 et reçoit chaque commande 70 jours plus tard", poly([(X(0), yb)] + dep + [(X(200), yb)], "domaine", .2), l([(X(0), 25), (X(0), yb), (X(206), yb)]), l([(X(0), Y(280)), (X(200), Y(280))], "texte", 1.4, "6 5"), l(pos, "texte2", 2.5), l(dep, "domaine", 3.5),
  *[t(70, Y(q) + 5, str(q), "end") for q in (0, 200, 280, 480)], *[t(X(m), yb + 20, str(m), "middle", k=14) for m in (50, 100, 150, 200)], pt(X(50), Y(280)), pt(X(120), Y(0), "domaine"), l([(X(50), yb + 28), (X(50), ya), (X(120), ya), (X(120), yb + 6)], "texte", 1.5), t(X(85), ya + 18, "délai : 70 jours", "middle"), t(X(200) + 8, Y(385), "position"), t(X(200) + 8, Y(100), "dépôt"), t(X(200) + 8, Y(280) + 5, "r = 280"), t(X(206), yb + 40, "jours", "end"), t(X(0) + 8, 32, "sacs"))
# 3. saison
v = [20, 24, 30, 36, 30, 24, 20, 20]; j = [q / 5 for q in v for _ in range(5)]; cu = lambda s: sum(j[:int(s)]) + (s - int(s)) * (j[int(s)] if int(s) < 40 else 0)
X = lambda s: 80 + s * 23.5; yb = 285; Y = lambda q: yb - q * 1.55; P = lambda s: 152 - cu(s); r = lambda s: cu(s + 15) - cu(s); S = [k / 2 for k in range(51)]
ecrire("saison", 345, "Le point de commande monte jusqu'à 96 sacs avant le printemps. La position le rencontre au milieu de la semaine 3", l([(80, 25), (80, yb), (X(25) + 20, yb)]), l([(X(0), Y(60)), (X(25), Y(60))], "erreur", 2, "7 5"), l([(X(s), Y(r(s))) for s in S], "domaine", 4), l([(X(s), Y(P(s))) for s in S if P(s) >= 60], "texte", 2.5),
  *[t(70, Y(q) + 5, str(q), "end") for q in (0, 60, 100, 150)], *[t(X(5 * w + 2.5), yb + 21, f"sem. {w + 1}", "middle", k=14) for w in range(5)], *[l([(X(5 * w), yb), (X(5 * w), yb + 7)]) for w in range(1, 6)], t(X(2.2), Y(P(2)) - 8, "position"), t(X(19.2), Y(88), "point de commande r(t)"),
  opt(X(12.5), Y(93), "commander à 93 sacs", 60, -52), pt(X(17.5), Y(60), "erreur"), t(X(17.5) + 4, Y(60) + 24, "trop tard : il manquera 22 sacs", k=14), t(88, 32, "sacs"))
# 4. délai entre 12 et 18 jours, r = 72
X = lambda s: 90 + (s + 6) * 21; yb = 265; Y = lambda q: yb - q * 1.02
ecrire("bornes", 330, "On commande à 72 sacs. Au bout de 12 jours il en reste 24, au bout de 18 jours il n'en reste aucun", f'<rect x="{X(12):.1f}" y="40" width="{X(18) - X(12):.1f}" height="{yb - 40}" fill="var(--domaine)" fill-opacity=".14"/>', l([(X(-6), 25), (X(-6), yb), (X(24), yb)]), l([(X(-6), Y(96)), (X(18), Y(0))], "domaine", 3.5), *[l([(X(s), Y(72 - 4 * s)), (X(s), Y(272 - 4 * s))], "domaine", 2, "5 4") + l([(X(s), Y(272 - 4 * s)), (X(23), Y(180))], "domaine", 2) + pt(X(s), Y(72 - 4 * s), "domaine") for s in (12, 18)],
  pt(X(0), Y(72)), l([(X(-6), Y(72)), (X(0), Y(72))], "texte", 1.3, "3 4"), l([(X(0), Y(72)), (X(0), yb)], "texte", 1.3, "3 4"), t(X(-6) - 10, Y(72) + 5, "r = 72", "end"), t(X(0) + 8, Y(72) - 10, "commande"), t(X(12) - 8, Y(24) + 18, "24", "end"), t(X(18) + 8, Y(0) - 8, "0"), *[t(X(s), yb + 21, a, "middle") for s, a in ((0, "0"), (12, "12"), (18, "18"))], t(X(15), Y(120), "arrivée possible", "middle", k=14), t(X(24), yb + 46, "jours après la commande", "end"), t(X(-6) + 8, 32, "sacs au dépôt"))
