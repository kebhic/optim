"""Figures du chapitre 3, calculées à partir des données du texte.   python volumes/INT/figures/figures_03.py"""
from math import hypot
from traits import *
COUT = ((4, 6, 9), (5, 3, 4)); PROD = (30, 20); DEM = (15, 20, 15); PLAN = ((15, 15, 0), (0, 5, 15)); CHAUFFEUR = ((15, 0, 15), (0, 20, 0))
GAIN = ((6, 4, 1), (5, 7, 6)); PLUS = ((15, 5, 0), (0, 15, 5)); PARTAGE = ((12, 8, 0), (0, 8, 12))
BESOIN = (3, 2, 6, 9, 7, 4); FIXES = (3, 0, 9, 0, 7, 0); SEIZE = (0, 2, 4, 5, 2, 3)
total = lambda c, x: sum(c[i][j] * x[i][j] for i in range(2) for j in range(3)); presents = lambda x: [x[k - 1] + x[k] for k in range(6)]
if __name__ == "__main__":
    # 1. le transport
    o = []; A = ((120, 90), (120, 250)); M = ((600, 50), (600, 170), (600, 290)); H = 33
    for i in range(2):
        for j in range(3):
            (x0, y0), (x1, y1) = (A[i][0] + 72, A[i][1]), (M[j][0] - 78, M[j][1]); q = PLAN[i][j]; o.append(l([(x0, y0), (x1, y1)], "domaine" if q else "texte2", 1.4 + q * .32 if q else 1.3, "" if q else "5 6"))
    for i, j, f in ((0, 0, .5), (0, 1, .62), (1, 1, .55), (1, 2, .5)):
        (x0, y0), (x1, y1) = (A[i][0] + 72, A[i][1]), (M[j][0] - 78, M[j][1]); x, y = x0 + f * (x1 - x0), y0 + f * (y1 - y0); s = f"{PLAN[i][j]} × {COUT[i][j]}"; o += [f'<rect x="{x - 34}" y="{y - 14}" width="68" height="27" fill="var(--fond)"/>', t(x, y + 6, s, "middle", "domaine", 1)]
    for (x, y), n, v in zip(A, ("nord", "sud"), PROD): o += [f'<rect x="{x - 72}" y="{y - H}" width="144" height="{2 * H}" fill="var(--fond)" stroke="var(--texte)" stroke-width="2"/>', t(x, y - 4, f"atelier {n}", "middle", b=1), t(x, y + 18, f"{v} caisses", "middle", k=14)]
    for k, ((x, y), v) in enumerate(zip(M, DEM), 1): o += [f'<rect x="{x - 78}" y="{y - H}" width="156" height="{2 * H}" fill="var(--fond)" stroke="var(--texte)" stroke-width="2"/>', t(x, y - 4, f"magasin {k}", "middle", b=1), t(x, y + 18, f"veut {v} caisses", "middle", k=14)]
    ecrire("transport", 336, "Le nord envoie 15 caisses au magasin 1 et 15 au magasin 2 ; le sud 5 au magasin 2 et 15 au magasin 3", *o)
    # 2. les équipes
    o = []; yb = 262; u = 20
    for g, (x, nom) in enumerate(((FIXES, "Trois équipes fixes : 19 personnes"), (SEIZE, "Cinq heures d'arrivée : 16 personnes"))):
        x0 = 44 + g * 372; w = 53; o += [t(x0, 30, nom, b=1), l([(x0, 50), (x0, yb), (x0 + 6 * w + 6, yb)])]
        for k, (p, n) in enumerate(zip(presents(x), BESOIN)):
            X = x0 + k * w; o += [f'<rect x="{X + 3:.1f}" y="{yb - n * u}" width="{w - 6}" height="{n * u}" fill="var(--domaine)" fill-opacity=".62"/>', *([f'<rect x="{X + 3:.1f}" y="{yb - p * u}" width="{w - 6}" height="{(p - n) * u}" fill="var(--erreur)" fill-opacity=".45"/>'] if p > n else []), t(X + w / 2, yb + 20, f"{4 * k} h", "middle", k=13)]
        o += [t(x0 - 8, yb - v * u + 5, str(v), "end", k=13) for v in (0, 3, 6, 9)]
    o += [f'<rect x="44" y="306" width="18" height="16" fill="var(--domaine)" fill-opacity=".62"/>', t(70, 319, "besoin"), f'<rect x="190" y="306" width="18" height="16" fill="var(--erreur)" fill-opacity=".45"/>', t(216, 319, "présents en trop")]
    ecrire("equipes", 336, "Avec trois équipes fixes, sept présences en trop ; avec cinq heures d'arrivée, une seule", *o)
    # 3. deux objectifs
    o = []; yb = 236; u = 9.2
    for g, (x, nom) in enumerate(((PLUS, "Gagner plus : 245 DA"), (PARTAGE, "Partager mieux : 232 DA"))):
        x0 = 44 + g * 372; w = 100; o += [t(x0, 26, nom, b=1), l([(x0, 42), (x0, yb), (x0 + 3 * w + 8, yb)])]
        for j, d in enumerate(DEM):
            r = x[0][j] + x[1][j]; X = x0 + 14 + j * w; o += [f'<rect x="{X}" y="{yb - r * u:.1f}" width="72" height="{r * u:.1f}" fill="var(--domaine)" fill-opacity=".62"/>', f'<rect x="{X}" y="{yb - d * u:.1f}" width="72" height="{d * u:.1f}" fill="none" stroke="var(--texte)" stroke-width="1.6" stroke-dasharray="5 4"/>', t(X + 36, yb - r * u + 24, f"{round(100 * r / d)} %", "middle", b=1), t(X + 36, yb + 21, f"magasin {j + 1}", "middle", k=13)]
    ecrire("objectifs", 304, "En gagnant plus, le magasin 3 reçoit 33 % de sa demande ; en partageant mieux, chacun reçoit 80 %", *o, t(44, 294, "en pointillé : la demande", c="texte2"))
