"""Figures du chapitre 7 : la crèche avec peu de personnes.   python volumes/PRJ/figures/figures_07.py"""
from collections import Counter
from figures_03 import *
BESOIN = dict(A=2, B=1, C=3, D=1, E=1, F=2, G=2, H=3, I=1, J=1)
def ordres(av=AVANT):
    X = list(av)
    def f(l):
        if len(l) == len(X): yield l; return
        for x in X:
            if x not in l and all(p in l for p in av[x]): yield from f(l + x)
    return list(f(""))
def liste(L, K, r=BESOIN, av=AVANT, d=DUREE, extra=None):
    """Place les tâches de la liste, chacune dès que possible, avec K personnes. extra : (besoins, capacité) d'une seconde ressource."""
    R = [(r, K)] + ([extra] if extra else []); U = [Counter() for _ in R]; s = {}; reste = list(L)
    while reste:
        x = next(y for y in reste if all(p in s for p in av[y])); reste.remove(x); t = max([s[p] + d[p] for p in av[x]], default=0)
        while any(u[k] + q.get(x, 0) > c for (q, c), u in zip(R, U) for k in range(t, t + d[x])): t += 1
        s[x] = t
        for (q, c), u in zip(R, U):
            for k in range(t, t + d[x]): u[k] += q.get(x, 0)
    return s, max(s[x] + d[x] for x in s)
def charge(s, r=BESOIN, d=DUREE): return [sum(r[x] for x in s if s[x] <= t < s[x] + d[x]) for t in range(max(s[x] + d[x] for x in s))]
URGENTE = "".join(sorted(AVANT, key=lambda x: (tard(18)[x], x))); COURTE = "".join(sorted(AVANT, key=lambda x: (DUREE[x], x)))
def piles(s, K, X, bas, e=22, r=BESOIN, d=DUREE):
    """Diagramme de charge : une case par personne et par semaine, avec la lettre de la tâche au début."""
    o = []; w = X(1) - X(0)
    for k in range(max(s[x] + d[x] for x in s)):
        n = 0
        for x in sorted((x for x in s if s[x] <= k < s[x] + d[x]), key=lambda x: (s[x], x)):
            for _ in range(r[x]): o.append(f'<rect x="{X(k) + .8:.1f}" y="{bas - e * (n + 1) + .8:.1f}" width="{w - 1.6:.1f}" height="{e - 1.6:.1f}" fill="var(--{"erreur" if n >= K else "domaine"})" fill-opacity="{1 if n >= K else .5}"/>' + t(X(k) + w / 2, bas - e * n - e / 2 + 5, x, "middle", "fond" if n >= K else "texte", 0, 13)); n += 1
    return o
if __name__ == "__main__":
    s0, D = tot(); assert charge(s0) == [2] * 7 + [7] * 4 + [5] * 4 + [3, 3, 1] and max(charge({**s0, "I": 11})) == 6
    def dessin(nom, s, K, F, alt, h=250, ligne="", col="erreur"):
        X = lambda v: 60 + 660 * v / F; bas = h - 58; ecrire(nom, h, alt, *piles(s, K, X, bas), l([(X(0), bas), (X(F), bas)], "texte2", 1.5), *[t(X(v), bas + 22, str(v), "middle") for v in range(0, F + 1, 2)], *[t(50, bas - 22 * v + 5, str(v), "end") for v in range(0, 8 if h > 230 else 6, 1)], l([(X(0), bas - 22 * K), (X(F), bas - 22 * K)], col, 2.5, "7 5"), t(X(0) + 6, bas - 22 * K - 8, ligne, c=col, b=1), t(390, h - 12, "semaines", "middle", "texte2"))
    dessin("charge", s0, 5, 18, "Nombre de personnes occupées chaque semaine dans le calendrier au plus tôt : 7 personnes de la semaine 7 à la semaine 11", ligne="5 personnes")
    dessin("lissage", {**s0, "I": 11}, 6, 18, "La même charge après le report des inscriptions à la semaine 11 : jamais plus de 6 personnes", ligne="6 personnes", col="texte2")
    s5, D5 = liste(URGENTE, 5); assert D5 == 20 and s5["F"] == 11 and s5["I"] == 7
    X = lambda v: 60 + 33 * v; o = [l([(X(v), 14), (X(v), 384)], "filet", 1.2) for v in range(0, 21, 2)] + [t(X(v), 404, str(v), "middle") for v in range(0, 21, 2)]
    for i, x in enumerate(AVANT): q = 18 + 37 * i; o += [t(44, q + 19, x, "end", b=1), f'<rect x="{X(s0[x]):.1f}" y="{q}" width="{33 * DUREE[x]}" height="9" fill="var(--texte2)" fill-opacity=".45"/>', f'<rect x="{X(s5[x]):.1f}" y="{q + 11}" width="{33 * DUREE[x]}" height="16" fill="var(--{"erreur" if s5[x] > s0[x] else "domaine"})"/>']
    ecrire("cinq", 416, "Le calendrier au plus tôt en barres fines, et le calendrier avec 5 personnes en barres épaisses, qui finit à la semaine 20 ; F, G et J sont retardées", *o, l([(X(20), 8), (X(20), 384)], "texte", 3))
    dessin("charge-cinq", s5, 5, 20, "Charge du calendrier de 20 semaines : jamais plus de 5 personnes", h=210, ligne="", col="texte2")
    # toutes les listes
    O = ordres(); C = {K: Counter(liste(q, K)[1] for q in O) for K in (5, 3)}; assert C[5] == {20: 164, 21: 96, 22: 213, 24: 63} and C[3] == {26: 103, 27: 79, 28: 89, 29: 108, 30: 123, 32: 34}; o = []
    for u, K in enumerate((5, 3)):
        x0 = 40 + 370 * u; F = range(20, 25) if K == 5 else range(26, 33); w = 320 / len(F); o += [t(x0 + 160, 26, f"{K} personnes", "middle", b=1, k=17), l([(x0, 250), (x0 + 320, 250)], "texte2", 1.5)]
        for i, v in enumerate(F): n = C[K][v]; o += [t(x0 + w * (i + .5), 272, str(v), "middle", b=v == min(F))] + ([f'<rect x="{x0 + w * i + 5:.1f}" y="{250 - .85 * n:.1f}" width="{w - 10:.1f}" height="{.85 * n:.1f}" fill="var(--domaine)" fill-opacity="{1 if v == min(F) else .45}"/>', t(x0 + w * (i + .5), 242 - .85 * n, str(n), "middle", b=v == min(F))] if n else [])
    ecrire("listes", 304, "Durées obtenues avec les 536 listes : de 20 à 24 semaines avec 5 personnes, de 26 à 32 avec 3 personnes", *o, t(380, 296, "durée obtenue, en semaines", "middle", "texte2"))
