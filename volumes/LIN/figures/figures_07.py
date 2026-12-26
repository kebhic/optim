"""Figures du chapitre 7, calculées à partir des données du texte.   python volumes/LIN/figures/figures_07.py"""
from fractions import Fraction as Fr
from traits import *
from figures_01 import A, B, G
from figures_05 import revise
def inverse(M):
    n = len(M); T = [[Fr(v) for v in r] + [Fr(int(i == j)) for j in range(n)] for i, r in enumerate(M)]
    for k in range(n):
        p = next((i for i in range(k, n) if T[i][k]), None)
        if p is None: return None
        T[k], T[p] = T[p], T[k]; T[k] = [v / T[k][k] for v in T[k]]
        for i in range(n):
            if i != k: T[i] = [u - T[i][k] * v for u, v in zip(T[i], T[k])]
    return [r[n:] for r in T]
def etat(base, A=A, b=B, c=G):
    """Inverse, plan, prix et gains nets de la base (indices : produits, puis écarts)."""
    m, n = len(A), len(c); K = [list(r) + [int(i == j) for j in range(m)] for i, r in enumerate(A)]; c = list(c) + [0] * m; V = inverse([[K[i][j] for j in base] for i in range(m)]); x = [sum(u * v for u, v in zip(r, b)) for r in V]; y = [sum(c[base[i]] * V[i][j] for i in range(m)) for j in range(m)]
    return V, x, y, [c[j] - sum(y[i] * K[i][j] for i in range(m)) for j in range(n + m)], [[sum(V[i][k] * K[k][j] for k in range(m)) for j in range(n + m)] for i in range(m)]
def tient(base, **k): V, x, y, r, _ = etat(base, **k); return min(x) >= 0 and max(r) <= 0
def marges_gain(base, A=A, b=B, c=G):
    """Pour chaque produit : (baisse, hausse) permises ; None veut dire sans limite."""
    V, x, y, r, T = etat(base, A, b, c); R = []
    for j in range(len(c)):
        if j not in base: R.append((None, -r[j])); continue
        t_ = T[base.index(j)]; H = [k for k in range(len(r)) if k not in base]; bas = [r[k] / t_[k] for k in H if t_[k] > 0]; haut = [r[k] / t_[k] for k in H if t_[k] < 0]; R.append((-max(bas) if bas else None, min(haut) if haut else None))
    return R
def marges_ressource(base, A=A, b=B, c=G):
    V, x, *_ = etat(base, A, b, c); R = []
    for k in range(len(b)): bas = [x[i] / V[i][k] for i in range(len(b)) if V[i][k] > 0]; haut = [-x[i] / V[i][k] for i in range(len(b)) if V[i][k] < 0]; R.append((min(bas) if bas else None, min(haut) if haut else None))
    return R
FINALE = [0, 2, 5]
if __name__ == "__main__":
    MG, MR = marges_gain(FINALE), marges_ressource(FINALE); assert MG == [(1, 2), (None, 1), (1, 2)] and MR == [(5, 30), (30, 10), (40, None)]
    # 1. les marges en pour cent
    o = []; X = lambda p: 420 + 2.8 * p; N = [("gain du jus", 4, MG[0]), ("gain du concentré", 9, MG[1]), ("gain de la sauce", 6, MG[2]), ("tomates", 40, MR[0]), ("cuisson", 70, MR[1]), ("mise en boîte", 80, MR[2])]; pc = lambda p: (f"{float(p):.1f}".replace(".", ",") if float(p) == 12.5 else f"{float(p):.0f}") + " %"
    for k, (n, v, (a, h)) in enumerate(N):
        y = 16 + 38 * k + (14 if k > 2 else 0); a_, h_ = (None if q is None else 100 * Fr(q) / v for q in (a, h)); o += [t(158, y + 19, n, "end")]
        for q, s in ((a_, -1), (h_, 1)):
            w = 62 if q is None else float(q); x0 = X(-w) if s < 0 else X(0); f = q is not None and q < 15; o += [f'<rect x="{x0:.1f}" y="{y}" width="{2.8 * w:.1f}" height="27" fill="var(--{"erreur" if f else "domaine"})" fill-opacity=".55"/>', t(X(s * w) + s * 8, y + 19, "sans limite" if q is None else ("−" if s < 0 else "+") + pc(q), "end" if s < 0 and q is not None else "start", b=1) if q is not None else t(X(s * 31), y + 19, "sans limite", "middle", b=1)]
    o += [l([(420, 8), (420, 262)], w=2.5), t(420, 284, "aujourd'hui", "middle")]
    ecrire("marges", 294, "Marges de chaque nombre, en pour cent ; les plus petites sont le gain du concentré, les tomates en baisse et la cuisson en hausse", *o)
    # 2. le gain du jus
    from figures_06 import cout
    V = lambda g: max(sum(p * q for p, q in zip((g, 9, 6), x)) for x in ((0, 0, 0), (40, 0, 0), (0, 20, 0), (0, 0, 35), (10, 0, 30), (0, 10, 20))); assert [V(g) for g in (0, 3, 4, 6, 8)] == [210, 210, 220, 240, 320]; X = lambda g: 74 + 82 * g; Y = lambda v: 236 - (v - 200) * 1.72
    o = [l([(74, 18), (74, 246), (X(8.1), 246)]), l([(X(3), Y(210)), (X(3), 246)], "texte2", 1.4, "5 5"), l([(X(6), Y(240)), (X(6), 246)], "texte2", 1.4, "5 5"), l([(X(0), Y(210)), (X(3), Y(210)), (X(6), Y(240)), (X(7.9), Y(316))], "domaine", 5), t(X(1.5), Y(210) - 14, "35 de sauce", "middle", b=1), t(X(4.4), Y(224) - 34, "10 de jus et 30 de sauce", "middle", b=1), t(X(6.75), Y(272), "40 de jus", "end", b=1), opt(X(4), Y(220), "220", 0, 18)] + [t(X(k), 266, str(k), "middle") for k in (0, 3, 4, 6, 8)] + [t(X(8.1), 290, "gain d'un lot de jus", "end"), t(66, Y(210) + 5, "210", "end"), t(66, Y(300) + 5, "300", "end"), t(84, 24, "meilleur gain total")]
    ecrire("jus", 300, "Le plan ne change qu'à 3 et à 6 : sauce seule, puis jus et sauce, puis jus seul", *o)
    # 3. la règle des 100 %
    X = lambda a: 236 + 8.8 * a; Y = lambda h: 196 - 4.3 * h; E = [(-15, -20), (-35, -65)]; dom = lambda a, h: 10 + 2 * a - h >= 0 and 30 - a + h >= 0 and 40 - a >= 0
    vrai = [(-15.0, -45.0 + 0)]; pts = [(-10, -10), (12.5, 35), (40, 35), (40, 10), (0, -30), (-6, -36)]; pts = [(-20, -30), (12.5, 35), (40, 35), (40, 10), (0, -30)]; assert all(dom(*p) for p in pts) and dom(30, 30) and dom(15, 5); L = [(-5, 0), (0, 10), (30, 0), (0, -30)]; assert all(tient(FINALE, b=(40 + a, 70 + h, 80)) for a, h in L + [(15, 5), (30, 30)]) and not tient(FINALE, b=(37, 76, 80))
    o = [poly([(X(a), Y(h)) for a, h in pts], "domaine", .22), poly([(X(a), Y(h)) for a, h in L], "domaine", .5), l([(X(a), Y(h)) for a, h in L + L[:1]], "domaine", 2.5), l([(X(-24), Y(0)), (X(52), Y(0))]), l([(X(0), Y(-32)), (X(0), Y(42))])]
    o += [t(X(52), Y(0) + 24, "tomates en plus", "end"), t(X(0) - 8, Y(40), "cuisson en plus", "end"), f'<circle cx="{X(15)}" cy="{Y(5)}" r="7" fill="var(--texte)"/>', t(X(15) + 14, Y(5) - 6, "15 tonnes, 5 heures", b=1), f'<circle cx="{X(30)}" cy="{Y(30)}" r="7" fill="var(--texte)"/>', t(X(30) + 0, Y(30) - 14, "30 et 30 : possible", "middle", b=1), t(X(-5) - 6, Y(0) - 8, "−5", "end"), t(X(30) + 4, Y(0) - 8, "30"), t(X(0) + 8, Y(10) - 6, "10"), t(X(0) - 8, Y(-30) + 4, "−30", "end"), t(X(8), Y(-7), "la règle", "middle", b=1), t(X(8), Y(-12), "des 100 %", "middle", b=1)]
    ecrire("cent", 336, "La zone où les prix tiennent, plus grande que le losange de la règle des 100 %", *o)
    # 4. ce qui tient
    b_ = lambda x, y, w, a, q, c="domaine", op=.3: f'<rect x="{x}" y="{y}" width="{w}" height="58" fill="var(--{c})" fill-opacity="{op}"/>' + t(x + w / 2, y + 25, a, "middle", b=1) + t(x + w / 2, y + 46, q, "middle")
    from figures_03 import fleche
    o = [b_(4, 14, 196, "un gain change", "4, 9 ou 6"), b_(4, 104, 196, "un stock change", "40, 70 ou 80"), fleche((200, 43), (270, 43), court=6), fleche((200, 133), (270, 133), court=6), b_(270, 14, 212, "le plan tient", "jus 10, sauce 30", op=.6), b_(270, 104, 212, "les prix tiennent", "2, 2 et 0", op=.6), fleche((482, 43), (552, 43), court=6), fleche((482, 133), (552, 133), court=6), b_(552, 14, 204, "le total bouge", "de 10 ou de 30", "texte2", .2), b_(552, 104, 204, "le plan bouge", "et le total aussi", "texte2", .2)]
    ecrire("deux-cas", 176, "Si un gain change, le plan tient et le total bouge ; si une ressource change, les prix tiennent et le plan bouge", *o)
