"""Figures du chapitre 3 : les marges de la crèche.   python volumes/PRJ/figures/figures_03.py"""
from figures_02 import *
def marges(av=AVANT, d=DUREE, F=None):
    """Marge totale et marge libre de chaque tâche."""
    s, D = tot(av, d); T = tard(F or D, av, d); L = {x: min([s[y] for y in av if x in av[y]], default=F or D) - s[x] - d[x] for x in av}
    return {x: T[x] - s[x] for x in av}, L
def retard(r, d=DUREE, av=AVANT): return tot(av, {x: d[x] + r.get(x, 0) for x in d})[1]
SUIVI = {**DUREE, "B": 5, "E": 8}
if __name__ == "__main__":
    s, D = tot(); M, L = marges(); T = tard(D); assert [x for x in M if M[x] == 0] == list("ABCHJ")
    crit = {("A", "B"), ("B", "C"), ("C", "H"), ("H", "J")}
    ecrire("critique", 262, "Le réseau de la crèche ; les tâches A, B, C, H et J forment le chemin critique", *[arc((P[p][0] + 37, P[p][1]), (P[x][0] - 37, P[x][1]), "domaine" if (p, x) in crit else "texte2", 5 if (p, x) in crit else 2, 1) for x in AVANT for p in AVANT[x]], *[f'<rect x="{P[x][0] - 37:.1f}" y="{P[x][1] - 19:.1f}" width="74" height="38" fill="var(--{"domaine" if not M[x] else "fond"})" stroke="var(--domaine)" stroke-width="2.5"/>' + t(P[x][0], P[x][1] + 6, x if not M[x] else f"{x} : {M[x]}", "middle", "fond" if not M[x] else "texte", 1, 17) for x in AVANT])
    X = lambda v: 60 + 36 * v
    def grille(h, F=18): return [l([(X(v), 14), (X(v), h)], "filet", 1.2) for v in range(0, F + 1, 2)] + [t(X(v), h + 20, str(v), "middle") for v in range(0, F + 1, 2)]
    o = grille(304)
    for i, x in enumerate(AVANT):
        y = 18 + 29 * i; a = X(s[x] + DUREE[x]); o += [t(44, y + 16, x, "end", b=1), f'<rect x="{X(s[x]):.1f}" y="{y}" width="{36 * DUREE[x]:.1f}" height="22" fill="var(--domaine)" fill-opacity="{1 if not M[x] else .55}"/>']
        if M[x]: o += [f'<rect x="{a:.1f}" y="{y + 1}" width="{36 * M[x]:.1f}" height="20" fill="none" stroke="var(--erreur)" stroke-width="2" stroke-dasharray="5 4"/>', t(a + 18 * M[x], y + 17, str(M[x]), "middle", "erreur", 1)]
    ecrire("marges", 334, "Une barre par tâche, suivie de sa marge totale en pointillé : 4 pour D et E, 2 pour F et G, 7 pour I", *o)
    # D et E se partagent quatre semaines
    Y = lambda v: 170 + 28 * v; o = [t(Y(15), 20, "fin des travaux : 15", "middle", "texte2"), l([(Y(15), 30), (Y(15), 200)], "texte2", 2, "5 5")]
    for i, (nom, a, b) in enumerate((("prévu", 3, 5), ("retard de D : 4", 7, 9), ("retards : 4 et 4", 7, 13))):
        y = 40 + 54 * i; o += [t(158, y + 23, nom, "end")]
        for q, u, w in (("D", a, 2), ("E", b, 6)): o += [f'<rect x="{Y(u):.1f}" y="{y}" width="{28 * w - 3}" height="34" fill="var(--{"erreur" if u + w > 15 else "domaine"})"/>', t(Y(u) + 14 * w - 1.5, y + 23, q, "middle", "fond", 1)]
    ecrire("partage", 212, "D et E prévues, puis D en retard de quatre semaines, puis D et E en retard de quatre semaines chacune : E dépasse alors la fin des travaux", *o)
    # la durée selon le retard
    X = lambda r: 90 + 62 * r; Y = lambda D: 290 - 26 * (D - 17); o = [l([(X(0), Y(v)), (X(8), Y(v))], "filet", 1.2) for v in range(18, 27, 2)] + [t(78, Y(v) + 5, str(v), "end") for v in range(18, 27, 2)] + [t(X(r), 312, str(r), "middle") for r in range(9)] + [t(X(4), 338, "retard de la tâche, en semaines", "middle", "texte2"), t(20, 26, "durée du projet", c="texte2")]
    for x, w in (("C", 4), ("F", 3), ("E", 3), ("I", 3)): o += [l([(X(r / 2), Y(max(18, 18 - M[x] + r / 2))) for r in range(17)], "domaine", w), t(X(8) + 10, Y(max(18, 26 - M[x])) + 5, f"{x}, marge {M[x]}", b=1)]
    ecrire("retards", 350, "Durée du projet selon le retard de C, F, E ou I : elle reste à 18 jusqu’à la marge, puis augmente d’une semaine par semaine", *o)
    # le suivi à la semaine 8
    a, F = tot(d=SUIVI); assert F == 19; X = lambda v: 60 + 34 * v; o = [l([(X(v), 14), (X(v), 384)], "filet", 1.2) for v in range(0, 20, 2)] + [t(X(v), 404, str(v), "middle") for v in range(0, 20, 2)]
    for i, x in enumerate(AVANT):
        y = 18 + 37 * i; o += [t(44, y + 19, x, "end", b=1), f'<rect x="{X(s[x]):.1f}" y="{y}" width="{34 * DUREE[x]}" height="9" fill="var(--texte2)" fill-opacity=".45"/>', f'<rect x="{X(a[x]):.1f}" y="{y + 11}" width="{34 * SUIVI[x]}" height="16" fill="var(--domaine)"/>']
    ecrire("suivi", 416, "Pour chaque tâche, une barre fine pour le plan et une barre épaisse pour le calendrier recalculé, qui finit à la semaine 19", *o, l([(X(8), 8), (X(8), 384)], "erreur", 3), t(X(8) + 8, 24, "aujourd’hui : 8", c="erreur", b=1))
