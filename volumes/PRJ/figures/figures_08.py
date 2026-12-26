"""Figures du chapitre 8 : trois projets et une seule équipe.   python volumes/PRJ/figures/figures_08.py"""
from itertools import permutations
from figures_07 import *
# E : école (tâches U à X), S : salle de sport (tâches P à R), C : crèche (tâches A à J)
AV8 = {**AVANT, **dict(U="", V="U", W="U", X="VW", P="", Q="P", R="Q")}
DU8 = {**DUREE, **dict(U=2, V=3, W=2, X=1, P=3, Q=5, R=2)}
BE8 = {**BESOIN, **dict(U=2, V=3, W=2, X=1, P=3, Q=4, R=2)}
TACHES = dict(C=URGENTE, E="UVWX", S="PQR"); NOM = dict(C="Crèche", E="École", S="Salle")
SEUL, ATTENTE, PROMIS = dict(C=20, E=6, S=10), dict(C=48, E=20, S=20), dict(C=22, E=8, S=30)
MIEUX = dict(cout="AUVWBPXDQEFRCGIHJ", dates="AUWVBDEXPICFGHJQR", fin="AUPBDQEIVCWFGHRJX")
def suite(o, D=SEUL):
    """Fins des projets faits l'un après l'autre."""
    f, k = {}, 0
    for p in o: k += D[p]; f[p] = k
    return f
def fins(s): return {p: max(s[x] + DU8[x] for x in v) for p, v in TACHES.items()}
def melange(L): s, D = liste(L, 5, BE8, AV8, DU8); return s, fins(s)
def priorite(o): return melange("".join(TACHES[p] for p in o))
def prix(f, h=ATTENTE): return sum(h[p] * f[p] for p in f)
def pire(f, b=PROMIS): return max(f[p] - b[p] for p in f)
FILL = dict(E=("domaine", 1, "fond"), C=("domaine", .38, "texte"), S=("texte2", .38, "texte"))
def qui(x): return next(p for p, v in TACHES.items() if x in v)
def barre(x, y, w, h, p): c, a, _ = FILL[p]; return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="var(--{c})" fill-opacity="{a}"/>'
if __name__ == "__main__":
    # l'un après l'autre
    X = lambda v: 40 + 19 * v; o = [t(X(v), 230, str(v), "middle") for v in range(0, 37, 6)]
    for i, q in enumerate(("ECS", "SCE")):
        k, y = 0, 58 + 92 * i; assert prix(suite(q)) == (2088, 2360)[i]; o.append(t(40, y - 8, f"coût {nb(prix(suite(q)))}", b=1))
        for p in q: o += [barre(X(k) + 1, y, 19 * SEUL[p] - 2, 44, p), t(X(k + SEUL[p] / 2), y + 28, NOM[p], "middle", FILL[p][2], 1, 17)]; k += SEUL[p]
    ecrire("suite", 264, "Deux ordres : école, crèche, salle coûte 2 088 ; salle, crèche, école coûte 2 360", *o, t(382, 256, "semaines", "middle", "texte2"))
    # le coût est une surface
    Y = lambda v: 286 - 2.75 * v; o = [t(X(v), 308, str(v), "middle") for v in range(0, 37, 6)] + [t(30, Y(v) + 5, str(v), "end") for v in (0, 20, 68, 88)]; b = 0
    for p in "SCE": f = suite("ECS")[p]; h = ATTENTE[p]; o += [barre(X(0), Y(b + h) + 1, 19 * f, 2.75 * h - 2, p), t(X(f / 2), Y(b + h / 2) + 6, f"{NOM[p]} : {f} × {h} = {nb(f * h)}" if p != "E" else nb(f * h), "middle", FILL[p][2], 1, 17)]; b += h
    ecrire("aire", 338, "Une bande par projet, longue comme son attente et haute comme son coût par semaine ; la surface totale vaut 2 088", *o, t(X(6) + 10, Y(78) + 6, "École : 6 × 20", c="texte"), t(X(0), 26, "milliers de dinars par semaine", c="texte2"), t(382, 332, "semaines", "middle", "texte2"))
    # partager
    X = lambda v: 40 + 42 * v; o = [t(X(v), 226, str(v), "middle") for v in range(0, 17, 2)]
    for i, (n, q) in enumerate((("Une semaine sur deux", ["E", "S"] * 5 + ["E"] + ["S"] * 5), ("L'un après l'autre", ["E"] * 6 + ["S"] * 10))):
        assert [k + 1 for k in range(16) if q[k] == "E"][-1] == (11, 6)[i] and q.count("S") == 10; y = 40 + 90 * i; o.append(t(40, y - 10, n, b=1))
        for k, p in enumerate(q): o += [barre(X(k) + 1.5, y, 39, 42, p), t(X(k + .5), y + 27, "É" if p == "E" else "S", "middle", FILL[p][2], 1, 16)]
        k = (11, 6)[i]; o.append(l([(X(k), y - 6), (X(k), y + 50)], "erreur" if i == 0 else "texte", 3.5))
    ecrire("alternance", 262, "En partageant, l'école finit à 11 ; l'un après l'autre, elle finit à 6 ; la salle finit à 16 dans les deux cas", *o, t(376, 254, "semaines", "middle", "texte2"))
    # la charge, projet par projet
    def dessin(nom, s, f, alt):
        F = max(f.values()); X = lambda v: 44 + 22.6 * v; e = 30; bas = 206; o = [l([(X(0), bas), (X(30), bas)], "texte2", 1.5), l([(X(0), bas - 5 * e), (X(30), bas - 5 * e)], "texte2", 2, "7 5")] + [t(X(v), bas + 22, str(v), "middle") for v in range(0, 31, 5)] + [t(34, bas - e * v + 5, str(v), "end") for v in (0, 5)]
        for k in range(F):
            n = 0
            for x in sorted((x for x in s if s[x] <= k < s[x] + DU8[x]), key=lambda x: ("ECS".index(qui(x)), s[x], x)):
                for _ in range(BE8[x]): p = qui(x); o += [barre(X(k) + .8, bas - e * (n + 1) + .8, 21, e - 1.6, p), t(X(k + .5), bas - e * n - 10, x, "middle", FILL[p][2], 0, 13)]; n += 1
        for p, d in f.items(): o += [l([(X(d), 40), (X(d), bas)], "texte", 3), t(X(d) + (d == 24) * 14, 28, f"{NOM[p]} : {d}", "end" if d in (24, 30) else "middle", b=1)]
        ecrire(nom, 262, alt, *o, t(X(15), 254, "semaines", "middle", "texte2"))
    s, f = priorite("ECS"); assert (f, prix(f)) == (dict(C=24, E=6, S=30), 1872); dessin("melange", s, f, "Charge des trois projets dans l'ordre école, crèche, salle : fins à 6, 24 et 30")
    s, f = melange(MIEUX["cout"]); assert (f, prix(f)) == (dict(C=26, E=6, S=15), 1668); dessin("meilleur", s, f, "Charge du calendrier le moins cher : l'école finit à 6, la salle à 15 et la crèche à 26")
