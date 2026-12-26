"""Figures du chapitre 5 : accélérer la crèche.   python volumes/PRJ/figures/figures_05.py"""
from itertools import product
from figures_03 import *
GAIN = dict(A=1, B=0, C=3, D=1, E=2, F=2, G=1, H=1, I=1, J=0)
PRIX = dict(A=50, B=0, C=30, D=5, E=8, F=20, G=15, H=40, I=10, J=0)  # milliers de dinars par semaine gagnée
def court(d, y): return {x: d[x] - y.get(x, 0) for x in d}
def meilleur(av=AVANT, d=DUREE, gain=GAIN, prix=PRIX):
    """Meilleur prix pour chaque durée possible, en essayant toutes les combinaisons."""
    X = list(av); R = {}
    for y in product(*[range(gain[x] + 1) for x in X]):
        y = dict(zip(X, y)); D = tot(av, court(d, y))[1]; k = sum(prix[x] * y[x] for x in X)
        if D not in R or k < R[D][0]: R[D] = (k, {x: v for x, v in y.items() if v})
    return dict(sorted(R.items(), reverse=True))
def pas(av=AVANT, d=DUREE, gain=GAIN, prix=PRIX):
    """La méthode du chapitre, sans retour en arrière : à chaque étape, l'ensemble de tâches le moins cher."""
    X = [x for x in av if gain[x]]; y = {x: 0 for x in av}; D = tot(av, d)[1]; R = [(D, "", 0, 0)]; T = 0
    while True:
        C = []
        for s in product((0, 1), repeat=len(X)):
            z = {**y, **{x: y[x] + k for x, k in zip(X, s)}}
            if all(z[x] <= gain[x] for x in X) and tot(av, court(d, z))[1] < D: C.append((sum(prix[x] * k for x, k in zip(X, s)), sum(s), "".join(x for x, k in zip(X, s) if k)))
        if not C: return R
        k, _, s = min(C); T += k; y = {x: y[x] + (x in s) for x in y}; D = tot(av, court(d, y))[1]; R.append((D, s, k, T))
P5 = dict(P="", Q="", M="P", R="P", S="QM"); D5 = dict(P=3, Q=6, M=4, R=6, S=3); G5 = dict(P=1, Q=0, M=3, R=0, S=1); C5 = dict(P=20, Q=0, M=10, R=0, S=20)
TROIS_CH = (("ABCHJ", "travaux"), ("ABFGJ", "équipe"), ("ADEHJ", "livraison"))
if __name__ == "__main__":
    E = pas(); assert [e[:2] for e in E] == [(18, ""), (17, "C"), (16, "C"), (15, "CG"), (14, "A"), (13, "FH")] and {e[0]: e[3] for e in E} == {k: v[0] for k, v in meilleur().items()}
    M = marges()[0]
    # le prix d'une semaine
    crit = {("A", "B"), ("B", "C"), ("C", "H"), ("H", "J")}
    ecrire("prix", 262, "Le réseau de la crèche avec le prix d’une semaine gagnée sur chaque tâche ; B et J ne peuvent pas être accélérées", *[arc((P[p][0] + 45, P[p][1]), (P[x][0] - 45, P[x][1]), "domaine" if (p, x) in crit else "texte2", 5 if (p, x) in crit else 2, 1) for x in AVANT for p in AVANT[x]], *[f'<rect x="{P[x][0] - 45:.1f}" y="{P[x][1] - 19:.1f}" width="90" height="38" fill="var(--{"domaine" if not M[x] else "fond"})" stroke="var(--domaine)" stroke-width="2.5"/>' + t(P[x][0], P[x][1] + 6, f"{x} : {PRIX[x]}" if GAIN[x] else f"{x} : non", "middle", "fond" if not M[x] else "texte", 1, 17) for x in AVANT])
    # les trois chemins, étape par étape
    y = {x: 0 for x in AVANT}; o = [t(20, 26, "longueur de chaque chemin, en semaines", c="texte2")]
    for i, (D, s, k, T) in enumerate(E):
        for x in s: y[x] += 1
        d = court(DUREE, y); x0 = 36 + 120 * i
        for j, (c, nom) in enumerate(TROIS_CH):
            v = sum(d[q] for q in c); h = 26 * (v - 9); o += [f'<rect x="{x0 + 32 * j}" y="{290 - h}" width="29" height="{h}" fill="var(--domaine)" fill-opacity="{1 if v == D else .3}"/>', t(x0 + 32 * j + 14.5, 284 - h, str(v), "middle", b=v == D), t(x0 + 32 * j + 14.5, 312, nom[0].upper(), "middle", "texte2")]
        o.append(t(x0 + 46, 338, "départ" if not s else " et ".join(s) + " − 1", "middle", b=1))
    ecrire("etapes", 376, "Longueur des chemins des travaux, de l’équipe et de la livraison à chaque étape, de 18 à 13 semaines ; en foncé, les chemins critiques", *o, t(380, 366, "T : travaux    E : équipe    L : livraison", "middle", "texte2"))
    # le prix de chaque semaine gagnée
    o = [l([(70, 250), (720, 250)], "texte2", 1.5)]
    for i, (D, s, k, T) in enumerate(E[1:]): x0 = 90 + 128 * i; h = 3.1 * k; o += [f'<rect x="{x0}" y="{250 - h:.1f}" width="92" height="{h:.1f}" fill="var(--domaine)"/>', t(x0 + 46, 242 - h, str(k), "middle", b=1, k=17), t(x0 + 46, 274, f"{D + 1} → {D}", "middle", b=1), t(x0 + 46, 296, " et ".join(s), "middle", "texte2"), t(x0 + 46, 322, f"total {T}", "middle", "erreur", 1)]
    ecrire("facture", 336, "Prix de chaque semaine gagnée : 30, 30, 45, 50 puis 60 ; total 215", *o)
    # quinze semaines
    d = court(DUREE, {"C": 3, "G": 1}); s0, s1 = tot()[0], tot(d=d)[0]; X = lambda v: 60 + 36 * v; o = [l([(X(v), 14), (X(v), 384)], "filet", 1.2) for v in range(0, 19, 2)] + [t(X(v), 404, str(v), "middle") for v in range(0, 19, 2)]
    for i, x in enumerate(AVANT): q = 18 + 37 * i; o += [t(44, q + 19, x, "end", b=1), f'<rect x="{X(s0[x]):.1f}" y="{q}" width="{36 * DUREE[x]}" height="9" fill="var(--texte2)" fill-opacity=".45"/>', f'<rect x="{X(s1[x]):.1f}" y="{q + 11}" width="{36 * d[x]}" height="16" fill="var(--{"erreur" if d[x] < DUREE[x] else "domaine"})"/>']
    ecrire("quinze", 416, "Le projet normal en barres fines, et le projet accéléré en barres épaisses, qui finit à la semaine 15 ; C et G sont raccourcies", *o, l([(X(15), 8), (X(15), 384)], "texte", 3))
    # le piège
    Q = dict(P=(60, 62), Q=(60, 168), M=(190, 115), R=(190, 34), S=(310, 168)); o = []
    for u, (nom, y5, k) in enumerate((("méthode simple : 50", dict(P=1, M=1, S=1), 50), ("meilleur choix : 40", dict(P=1, S=1), 40))):
        q = {x: (a + 380 * u, b) for x, (a, b) in Q.items()}; o += [arc((q[p][0] + 30, q[p][1]), (q[x][0] - 30, q[x][1]), "texte2", 2.2, 1) for x in P5 for p in P5[x]]
        for x, (a, b) in q.items(): z = y5.get(x, 0); o += [f'<rect x="{a - 30}" y="{b - 18}" width="60" height="36" fill="var(--{"erreur" if z else "fond"})" stroke="var(--{"erreur" if z else "domaine"})" stroke-width="2.5"/>', t(a, b + 6, f"{x} {D5[x] - z}", "middle", "fond" if z else "texte", 1, 17)]
        o.append(t(190 + 380 * u, 226, nom, "middle", b=1, k=17))
    ecrire("piege", 240, "Deux façons de finir en 8 jours : la méthode simple raccourcit P, M et S pour 50 ; il suffit de raccourcir P et S pour 40", *o)
