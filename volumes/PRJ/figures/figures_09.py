"""Figures du chapitre 9 : six projets et un budget.   python volumes/PRJ/figures/figures_09.py"""
from itertools import combinations
from figures_08 import *
def dec(v, n=1): return f"{v:.{n}f}".replace(".", ",")
NOMS9 = dict(S="Santé", P="Piscine", T="Théâtre", B="Bibliothèque", M="Marché", R="Route")
COUT = dict(zip("SPTBMR", (40, 50, 40, 20, 20, 10))); VALEUR = dict(zip("SPTBMR", (58, 69, 59, 25, 32, 17))); PERS = dict(zip("SPTBMR", (2, 5, 4, 2, 4, 2)))
def somme(s, d): return sum(d[i] for i in s)
def choix(c=COUT): return ["".join(s) for n in range(len(c) + 1) for s in combinations(c, n)]
def meilleurs(B=100, ok=lambda s: True, c=COUT, v=VALEUR):
    """La meilleure valeur, et tous les choix qui la donnent."""
    L = [s for s in choix(c) if somme(s, c) <= B and ok(s)]; m = max(somme(s, v) for s in L); return m, [s for s in L if somme(s, v) == m]
def remplir(B, cle, c=COUT, v=VALEUR, saute=True):
    """Prend les projets dans l'ordre de cle ; saute ceux qui ne tiennent pas, ou s'arrête au premier."""
    s = ""
    for i in sorted(c, key=cle, reverse=True):
        if somme(s, c) + c[i] <= B: s += i
        elif not saute: return s, i
    return s, ""
def rapport(i): return VALEUR[i] / COUT[i]
def limite(B, c=COUT, v=VALEUR):
    s, q = remplir(B, lambda i: v[i] / c[i], c, v, False); return somme(s, v) + (v[q] * (B - somme(s, c)) / c[q] if q else 0)
def tableau(B=100, pas=10, c=COUT, v=VALEUR):
    """Une colonne par projet ajouté, une ligne par budget."""
    T = [[0] * (B // pas + 1)]
    for i in c: k = c[i] // pas; T.append([max(T[-1][b], v[i] + T[-1][b - k] if b >= k else 0) for b in range(B // pas + 1)])
    return T
def remonter(T, B=100, pas=10, c=COUT):
    """Relit le tableau depuis la fin : les projets pris, et les cases visitées."""
    b, s, vis = B // pas, "", [(len(c), B // pas)]
    for k in range(len(c), 0, -1):
        i = list(c)[k - 1]
        if T[k][b] != T[k - 1][b]: s = i + s; b -= c[i] // pas
        vis.append((k - 1, b))
    return s, vis
if __name__ == "__main__":
    # valeur = surface, projets rangés par rapport
    X = lambda v: 50 + 3.75 * v; Y = lambda r: 262 - 130 * r; o = [t(X(v), 284, str(v), "middle") for v in range(0, 181, 20)] + [t(40, Y(r) + 5, dec(r, 1) if r else "0", "end") for r in (0, .5, 1, 1.5)]; k = 0
    for i in sorted(COUT, key=rapport, reverse=True):
        a, b = k, k + COUT[i]; m = min(b, 100)
        if a < 100: o.append(f'<rect x="{X(a) + 1:.1f}" y="{Y(rapport(i)):.1f}" width="{3.75 * (m - a) - 2:.1f}" height="{130 * rapport(i):.1f}" fill="var(--domaine)" fill-opacity="{1 if b <= 100 else .5}"/>')
        if b > 100: o.append(f'<rect x="{X(max(a, 100)) + 1:.1f}" y="{Y(rapport(i)):.1f}" width="{3.75 * (b - max(a, 100)) - 2:.1f}" height="{130 * rapport(i):.1f}" fill="var(--texte2)" fill-opacity=".22"/>')
        n = b <= 100; o += [t(X((a + b) / 2), Y(.62), i if COUT[i] < 40 else NOMS9[i], "middle", "fond" if n else "texte", 1, 17), t(X((a + b) / 2), Y(.38), str(VALEUR[i]), "middle", "fond" if n else "texte", 0, 16)]; k = b
    ecrire("coupe", 326, "Les projets rangés par rapport valeur sur coût ; le budget de 100 coupe la santé aux trois quarts", *o, l([(X(100), 18), (X(100), 262)], "erreur", 3.5), t(X(100) + 8, 26, "budget : 100", "start", "erreur", 1), t(X(90), 318, "coût total, en millions de dinars", "middle", "texte2"))
    # trois façons de choisir
    X = lambda v: 60 + 5.4 * v; o = []
    for u, (n, s) in enumerate((("Meilleurs rapports d'abord", "RMTB"), ("Plus grandes valeurs d'abord", "PTR"), ("Meilleur choix", "STM"))):
        y = 44 + 92 * u; k = 0; o.append(t(60, y - 10, f"{n} : {somme(s, VALEUR)}", b=1, k=17))
        for i in s: o += [f'<rect x="{X(k) + 1:.1f}" y="{y}" width="{5.4 * COUT[i] - 2:.1f}" height="42" fill="var(--domaine)" fill-opacity="{1 if u == 2 else .38}"/>', t(X(k + COUT[i] / 2), y + 27, i if COUT[i] < 40 else NOMS9[i], "middle", "fond" if u == 2 else "texte", 1, 16)]; k += COUT[i]
        if k < 100: o += [f'<rect x="{X(k) + 1:.1f}" y="{y + 1}" width="{5.4 * (100 - k) - 2:.1f}" height="40" fill="none" stroke="var(--erreur)" stroke-width="2" stroke-dasharray="6 5"/>', t(X((k + 100) / 2), y + 27, "10", "middle", "erreur", 1, 16)]
    ecrire("trois-choix", 312, "Trois choix pour un budget de 100 : 133 par les rapports, 145 par les valeurs, 149 pour le meilleur", *o, *[t(X(v), 294, str(v), "middle") for v in range(0, 101, 20)])
    # relire le tableau
    T = tableau(); s, vis = remonter(T); assert s == "STM"; X = lambda k: 150 + 92 * k; Y = lambda b: 62 + 27 * (10 - b); o = [t(X(k), 28, "rien" if not k else "+ " + "SPTBMR"[k - 1], "middle", b=1, k=17) for k in range(7)] + [t(70, Y(b) + 6, str(10 * b), "end") for b in range(11)] + [t(28, 28, "Budget", c="texte2")]
    for (k, b), (k2, b2) in zip(vis, vis[1:]): o.append(l([(X(k), Y(b)), (X(k2), Y(b2))], "domaine", 5 if b != b2 else 2.5))
    for k in range(7):
        for b in range(11): v = (k, b) in vis; o += ([f'<rect x="{X(k) - 24}" y="{Y(b) - 13}" width="48" height="26" fill="var(--domaine)"/>'] if v else []) + [t(X(k), Y(b) + 6, str(T[k][b]), "middle", "fond" if v else "texte2", v, 16)]
    ecrire("relire", 354, "Le tableau relu depuis la fin : on garde le marché, le théâtre et la santé", *o)
    # la valeur selon le budget
    X = lambda v: 60 + 3.7 * v; Y = lambda v: 300 - 1.02 * v; M = [meilleurs(b)[0] for b in range(0, 181, 10)]; o = [l([(X(0), Y(v)), (X(180), Y(v))], "filet", 1.2) for v in range(0, 251, 50)] + [t(50, Y(v) + 5, str(v), "end") for v in range(0, 251, 50)] + [t(X(v), 324, str(v), "middle") for v in range(0, 181, 20)]
    o += [l([(X(b), Y(limite(b))) for b in range(0, 181, 10)], "texte2", 2, "7 5"), l([p for k, m in enumerate(M[:-1]) for p in ((X(10 * k), Y(m)), (X(10 * k + 10), Y(m)))] + [(X(180), Y(M[-1]))], "domaine", 3), *[f'<circle cx="{X(10 * k):.1f}" cy="{Y(m):.1f}" r="5" fill="var(--domaine)"/>' for k, m in enumerate(M)], t(X(100) + 12, Y(149) + 22, "149", b=1, k=17), t(X(110) - 10, Y(166) - 14, "166", "end", b=1, k=17)]
    ecrire("budgets", 362, "La meilleure valeur selon le budget monte par marches irrégulières, sous la limite en pointillé", *o, t(X(90), 354, "budget, en millions de dinars", "middle", "texte2"), t(X(0), 24, "meilleure valeur", c="texte2"))
