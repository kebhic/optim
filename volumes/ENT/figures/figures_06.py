"""Figures du chapitre 6 : le tableau du sac à dos, l'arbre, la valeur du budget.   python volumes/ENT/figures/figures_06.py"""
from fractions import Fraction as F
from math import floor
from traits import *
from figures_03 import fr
COUT, GAINS, BUDGET = [2, 2, 4, 6, 3], [14, 12, 17, 21, 8], 10
def tableau(g=GAINS, p=COUT, B=BUDGET):
    """Lignes 0 à n : meilleur gain avec les k premiers projets, pour les budgets 0 à B."""
    T = [[0] * (B + 1)]
    for a, w in zip(g, p): T.append([max(T[-1][b], T[-1][b - w] + a if b >= w else 0) for b in range(B + 1)])
    return T
def relire(T, p=COUT, b=None):
    """Projets choisis et cases visitées (k, b)."""
    b = len(T[0]) - 1 if b is None else b; S, C = [], []
    for k in range(len(T) - 1, 0, -1):
        C.append((k, b))
        if T[k][b] != T[k - 1][b]: S.insert(0, k - 1); b -= p[k - 1]
    return S, C + [(0, b)]
def relaxation(fixe=None, g=GAINS, p=COUT, B=BUDGET):
    """Limite et solution, projets rangés par gain / coût ; fixe = {i: 0 ou 1}. None si trop cher."""
    fixe = fixe or {}; r = B - sum(p[i] for i in fixe if fixe[i]); z = F(sum(g[i] for i in fixe if fixe[i])); x = [F(fixe.get(i, 0)) for i in range(len(g))]
    if r < 0: return None
    for i in sorted((i for i in range(len(g)) if i not in fixe), key=lambda i: -F(g[i], p[i])): x[i] = min(F(1), F(r, p[i])); z += x[i] * g[i]; r -= x[i] * p[i]
    return z, x
def recherche(dabord=1, g=GAINS, p=COUT, B=BUDGET):
    P, U, J = [{}], 0, []
    while P:
        f = P.pop(); w = relaxation(f, g, p, B)
        if w is None: J.append((f, None, "impossible")); continue
        z, x = w; q = [i for i, v in enumerate(x) if 0 < v < 1]
        if floor(z) <= U: J.append((f, z, "arrêt")); continue
        if not q: U = int(z); J.append((f, z, "plan")); continue
        J.append((f, z, q[0])); P += [{**f, q[0]: 1 - dabord}, {**f, q[0]: dabord}]
    return J, U
def regle(cle, g=GAINS, p=COUT, B=BUDGET):
    S = []
    for i in sorted(range(len(g)), key=cle):
        if p[i] <= B: S.append(i); B -= p[i]
    return S
if __name__ == "__main__":
    T = tableau(); S, C = relire(T); assert T[-1][-1] == 47 and S == [0, 1, 3]; X = lambda b: 150 + 56 * b; Y = lambda k: 74 + 46 * k; H = {(k, b) for k, b in C}
    e = [t(X(5), 22, "budget", "middle", "texte2", k=18)] + [t(X(b), 50, str(b), "middle", b=1, k=19) for b in range(11)] + [l([(20, 58), (745, 58)], "texte", 2)]
    for k in range(6):
        e.append(t(20, Y(k) + 13, "aucun" if k == 0 else f"P1 à P{k}" if k > 1 else "P1", b=1, k=18))
        for b in range(11): h = (k, b) in H; e += ([f'<rect x="{X(b) - 25}" y="{Y(k) - 11}" width="50" height="36" fill="var(--{"optimum" if (k, b) == (5, 10) else "fond"})" stroke="var(--{"suropt" if (k, b) == (5, 10) else "domaine"})" stroke-width="3"/>'] if h else []) + [t(X(b), Y(k) + 14, str(T[k][b]), "middle", "suropt" if (k, b) == (5, 10) else "texte" if h else "texte2", h, 18)]
    ecrire("tableau-sac", 338, "Le tableau des meilleurs gains ; le chemin entouré part de 47, garde P4, puis P2 et P1", *e)
    J, U = recherche(); assert U == 47 and [(fr(z), d) for _, z, d in J] == [("50", 3), ("47", "plan"), ("48,33", 4), ("46,75", "arrêt"), ("43", "arrêt")]
    P = [(330, 34), (170, 134), (490, 134), (370, 234), (610, 234)]
    def boite(x, y, s, n, c, sous=""): o = c == "optimum"; return [f'<rect x="{x - 40}" y="{y - 21}" width="80" height="42" fill="var(--{"optimum" if o else "fond"})" stroke="var(--{"suropt" if o else c})" stroke-width="{2 if c == "texte2" else 3}"' + (' stroke-dasharray="6 4"' if c == "texte2" else "") + "/>", t(x, y + 7, s, "middle", "suropt" if o else "texte", 1, 20), t(x - 47, y - 9, str(n), "end", "texte2", k=16)] + ([t(x, y + 40, sous, "middle", "texte2", k=16)] if sous else [])
    def arc(a, b, s): g = b[0] < a[0]; return [l([(a[0], a[1] + 21), (b[0], b[1] - 21)], "texte2", 2), t((a[0] + b[0]) / 2 + (-20 if g else 20), (a[1] + b[1]) / 2 + 1, s, "end" if g else "start", k=16)]
    ecrire("arbre-sac", 284, "Cinq cas : 50 au départ, 47 avec P4, 48,33 sans P4, puis 46,75 et 43", *arc(P[0], P[1], "P4 pris"), *arc(P[0], P[2], "P4 refusé"), *arc(P[2], P[3], "P5 pris"), *arc(P[2], P[4], "P5 refusé"), *[z for k, (_, v, d) in enumerate(J) for z in boite(*P[k], fr(v), k + 1, "optimum" if d == "plan" else "texte2" if d == "arrêt" else "domaine", d if isinstance(d, str) else "")])
    V = tableau(B=17)[-1]; X = lambda b: 80 + 38 * b; Y = lambda v: 292 - 3.6 * v; R = [(b, relaxation(B=b)[0]) for b in (0, 2, 4, 8, 14, 17)]
    e = [l([(80, 292), (745, 292)], "texte", 2), l([(80, 292), (80, 20)], "texte", 2)] + [t(X(b), 314, str(b), "middle", k=16) for b in range(0, 18, 2)] + [z for v in (20, 40, 60) for z in (l([(74, Y(v)), (80, Y(v))], "texte", 1.5), t(66, Y(v) + 6, str(v), "end", k=16))]
    e += [l([(X(b), Y(float(v))) for b, v in R], "texte2", 2.5, "7 5"), l([p for b in range(18) for p in ((X(b), Y(V[b])), (X(b + 1) if b < 17 else X(17) + 14, Y(V[b])))], "domaine", 3.5)]
    ecrire("valeur-budget", 352, "Le meilleur gain selon le budget monte par marches irrégulières ; la relaxation est une ligne brisée au-dessus", *e, t(X(8), 338, "budget (millions)", "middle", "texte2", k=16), t(X(12), Y(37), "meilleur gain", c="domaine", b=1, k=18), t(X(6), Y(53), "relaxation", "end", "texte2", b=1, k=18), f'<circle cx="{X(10)}" cy="{Y(47)}" r="8" fill="var(--optimum)" stroke="var(--suropt)" stroke-width="2"/>')
