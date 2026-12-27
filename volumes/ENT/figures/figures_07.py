"""Figures du chapitre 7 : les six sites, la règle gloutonne, les prix, le budget.   python volumes/ENT/figures/figures_07.py"""
from fractions import Fraction as F
from itertools import combinations
from traits import *
from figures_03 import fr
COUT, SERT = [2, 7, 3, 4, 3, 2], [(2, 3, 4), (3, 4, 6), (1, 2, 5), (4, 5, 6), (1, 3), (1, 2)]
PRIX = [F(3, 2), F(1, 2), F(3, 2), F(0), F(1), F(3)]
def groupes(n): return (S for k in range(n + 1) for S in combinations(range(n), k))
def cout(S, c=COUT): return sum(c[j] for j in S)
def servis(S, a=SERT): return {q for j in S for q in a[j]}
def couvrir(a=SERT, c=COUT, n=6): return min((cout(S, c), S) for S in groupes(len(a)) if len(servis(S, a)) == n)
def partitionner(a=SERT, c=COUT, n=6):
    """Toutes les partitions, de la moins chère à la plus chère."""
    return sorted((cout(S, c), S) for S in groupes(len(a)) if sum(len(a[j]) for j in S) == n == len(servis(S, a)))
def glouton(a=SERT, c=COUT, n=6):
    """Étapes (site, quartiers nouveaux, coût de chacun)."""
    reste, E = set(range(1, n + 1)), []
    while reste:
        p, j = min((F(c[j], len(reste & set(q))), j) for j, q in enumerate(a) if reste & set(q)); E.append((j, sorted(reste & set(a[j])), p)); reste -= set(a[j])
    return E
def budget(B, a=SERT, c=COUT, w=None):
    """Plus grand poids servi avec le budget B."""
    return max((sum(w[q - 1] if w else 1 for q in servis(S, a)), -cout(S, c), S) for S in groupes(len(a)) if cout(S, c) <= B)
def grille(x0, y0, dx, dy, ouverts, c="domaine", couts=1, k=18, seuls=False):
    n = {q: sum(q in SERT[j] for j in ouverts) for q in range(1, 7)}; e = [t(x0 + dx * (q - .5), y0 - 12, f"Q{q}", "middle", b=1, k=k) for q in range(1, 7)]
    for i, j in enumerate(ouverts if seuls else range(6)):
        y = y0 + dy * i; e.append(t(x0 - 14, y + dy / 2 + 6, f"S{j + 1}", "end", b=1, k=k))
        for q in range(1, 7):
            o = q in SERT[j]; e.append(f'<rect x="{x0 + dx * (q - 1) + 3}" y="{y + 3}" width="{dx - 6}" height="{dy - 6}" fill="var(--{c if o else "fond"})" stroke="var(--{c if o else "texte2"})" stroke-width="{2 if o else 1}"/>')
            if o and ouverts and n[q] > 1 and seuls: e.append(f'<circle cx="{x0 + dx * (q - .5)}" cy="{y + dy / 2}" r="6" fill="var(--fond)"/>')
        if couts: e.append(t(x0 + 6 * dx + 40, y + dy / 2 + 6, str(COUT[j]), "middle", k=k))
    return e
if __name__ == "__main__":
    assert couvrir() == (8, (0, 3, 5)) and partitionner() == [(10, (1, 2))] and [j for j, _, _ in glouton()] == [0, 2, 3] and sum(PRIX) == F(15, 2)
    ecrire("tableau-sites", 272, "Six sites et six quartiers ; chaque case pleine est un service, avec le coût du site à droite", *grille(130, 38, 80, 38, range(6)), t(650, 26, "coût", "middle", "texte2", k=18))
    G, M = [j for j, _, _ in glouton()], list(couvrir()[1])
    ecrire("regle-et-meilleur", 226, "La règle ouvre S1, S3 et S4 pour 9 ; le meilleur choix est S1, S4 et S6 pour 8", t(200, 22, "La règle : 9", "middle", b=1, k=20), *grille(50, 62, 48, 42, G, "texte2", 0, seuls=True), t(200, 214, "2 + 3 + 4", "middle", "texte2", k=18), '<rect x="483" y="1" width="220" height="28" fill="var(--optimum)"/>', t(593, 22, "Le meilleur choix : 8", "middle", "suropt", 1, 20), *grille(448, 62, 48, 42, M, "domaine", 0, seuls=True), t(593, 214, "2 + 4 + 2", "middle", "texte2", k=18))
    X = lambda v: 70 + 90 * float(v); e = []
    for j in range(6):
        y, s = 14 + 42 * j, F(0); e.append(t(54, y + 21, f"S{j + 1}", "end", b=1, k=18))
        for q in SERT[j]:
            p = PRIX[q - 1]
            if p: e += [f'<rect x="{X(s)}" y="{y}" width="{90 * float(p) - 2}" height="30" fill="var(--{"domaine" if p > 1 else "texte2"})"/>', t(X(s + p / 2), y + 21, f"Q{q}" , "middle", "fond", 1, 16)]
            s += p
        assert s <= COUT[j]; e.append(l([(X(COUT[j]), y - 6), (X(COUT[j]), y + 36)], "texte", 4))
    ecrire("prix-quartiers", 296, "Pour chaque site, la somme des prix de ses quartiers reste sous son coût", *e, l([(70, 266), (740, 266)], "texte", 2), *[t(X(v), 288, str(v), "middle", k=16) for v in range(8)])
    N = [budget(b)[0] for b in range(11)]; assert N == [0, 0, 3, 3, 4, 5, 5, 5, 6, 6, 6]; X = lambda b: 80 + 60 * b; Y = lambda v: 230 - 34 * v
    ecrire("budget-quartiers", 292, "Le nombre de quartiers servis monte par marches : 3, 4, 5 puis 6 pour un budget de 8", l([(80, 230), (745, 230)], "texte", 2), l([(80, 230), (80, 12)], "texte", 2), *[t(X(b), 253, str(b), "middle", k=16) for b in range(11)], *[z for v in range(1, 7) for z in (l([(74, Y(v)), (80, Y(v))], "texte", 1.5), t(66, Y(v) + 6, str(v), "end", k=16))], l([p for b in range(11) for p in ((X(b), Y(N[b])), (X(b + 1), Y(N[b])))], "domaine", 3.5), t(410, 282, "budget", "middle", "texte2", k=17), t(95, 24, "quartiers servis", c="domaine", b=1, k=18), f'<circle cx="{X(8)}" cy="{Y(6)}" r="8" fill="var(--optimum)" stroke="var(--suropt)" stroke-width="2"/>', t(X(8) + 14, Y(6) + 32, "tout est servi", "start", "texte2", k=17))
