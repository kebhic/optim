"""Figures du chapitre 8, calculées à partir des données du texte.   python volumes/INT/figures/figures_08.py"""
from traits import *
COUT = {"A": (1, 6, 5, 9), "B": (5, 2, 3, 2), "C": (7, 2, 2, 4)}; PLACE = {"A": 100, "B": 100, "C": 120}; OUVRIR = {"A": 200, "B": 400, "C": 250}; NORMALE = (30, 20, 30, 40); PERTE = 15; RECOLTES = {"faible": .8, "normale": 1, "forte": 1.2}
fixe = lambda o: sum(OUVRIR[m] for m in o)
def seul(m, s=1, perte=PERTE):
    """Transport et pertes pour un seul moulin : on refuse d'abord les tonnes les plus chères."""
    q = [v * s for v in NORMALE]; c = COUT[m]; r = max(0, sum(q) - PLACE[m]); t0 = sum(a * b for a, b in zip(q, c))
    for a, b in sorted(zip(c, q), reverse=True): k = min(r, b); t0 += k * (perte - a); r -= k
    return t0
libre = lambda o, s=1: sum(min(COUT[m][j] for m in o) * q * s for j, q in enumerate(NORMALE))
total = lambda o, s=1: PERTE * 120 * s if not o else fixe(o) + (seul(o, s) if len(o) == 1 else libre(o, s))  # A et C : la capacité ne gêne pas
if __name__ == "__main__":
    # 1. les cinq choix
    o = []; X0 = 116; f = .3; L = (("aucun", ""), ("A", "A"), ("B", "B"), ("C", "C"), ("A et C", "AC"))
    for k, (n, c) in enumerate(L):
        y = 14 + k * 44; a, b = fixe(c), total(c) - fixe(c); o += [t(X0 - 12, y + 21, n, "end", b=1), f'<rect x="{X0}" y="{y}" width="{a * f:.1f}" height="32" fill="var(--texte2)" fill-opacity=".5"/>', f'<rect x="{X0 + a * f:.1f}" y="{y}" width="{b * f:.1f}" height="32" fill="var(--domaine)" fill-opacity=".62"/>', f'<rect x="{X0 + (a + b) * f + 10:.1f}" y="{y + 2}" width="54" height="28" fill="var(--optimum)"/>' + t(X0 + (a + b) * f + 37, y + 21, nb(a + b), "middle", "suropt", 1) if c == "C" else t(X0 + (a + b) * f + 10, y + 21, nb(a + b), b=1)]
    o += [f'<rect x="{X0}" y="246" width="18" height="16" fill="var(--texte2)" fill-opacity=".5"/>', t(X0 + 26, 259, "ouverture"), f'<rect x="{X0 + 150}" y="246" width="18" height="16" fill="var(--domaine)" fill-opacity=".62"/>', t(X0 + 176, 259, "transport et pertes")]
    ecrire("ouvertures", 272, "Récolte normale : aucun 1 800, A 980, B 960, C 720, A et C 740 milliers de dinars", *o)
    # 2. trois récoltes, deux choix
    o = []; yb = 238; u = .19
    for k, (n, s) in enumerate(RECOLTES.items()):
        X = 60 + k * 172
        for j, c in enumerate(("C", "AC")): v = total(c, s); o += [f'<rect x="{X + j * 68}" y="{yb - v * u:.1f}" width="60" height="{v * u:.1f}" fill="var(--{"domaine" if j else "texte2"})" fill-opacity="{".62" if j else ".5"}"/>', t(X + j * 68 + 30, yb - v * u - 8, nb(v), "middle", b=1)]
        o.append(t(X + 64, yb + 22, n, "middle"))
    X = 592; m = [sum(total(c, s) for s in RECOLTES.values()) / 3 for c in ("C", "AC")]; o += [l([(570, 30), (570, yb + 6)], "texte2", 1.2, "5 5"), f'<rect x="{X}" y="{yb - m[0] * u:.1f}" width="60" height="{m[0] * u:.1f}" fill="var(--texte2)" fill-opacity=".5"/>', t(X + 30, yb - m[0] * u - 8, nb(m[0]), "middle", b=1), f'<rect x="{X + 68}" y="{yb - m[1] * u:.1f}" width="60" height="{m[1] * u:.1f}" fill="var(--optimum)"/>', t(X + 98, yb - m[1] * u - 8, nb(m[1]), "middle", b=1), t(X + 64, yb + 22, "moyenne", "middle", b=1), l([(48, yb), (736, yb)])]
    o += [f'<rect x="60" y="280" width="18" height="16" fill="var(--texte2)" fill-opacity=".5"/>', t(86, 293, "C seul"), f'<rect x="190" y="280" width="18" height="16" fill="var(--domaine)" fill-opacity=".62"/>', t(216, 293, "A et C")]
    ecrire("recoltes", 304, "C seul : 626, 720, 1 006, moyenne 784 ; A et C : 682, 740, 798, moyenne 740", *o)
    # 3. la décision
    o = []; V = [(110, 40 + 66 * k) for k in range(4)]; M = {"A": (610, 56), "B": (610, 139), "C": (610, 222)}
    for j, q in enumerate(NORMALE): m = "A" if j == 0 else "C"; o.append(l([(V[j][0] + 62, V[j][1]), (M[m][0] - 82, M[m][1])], "domaine", 2 + q * .13))
    for j, q in enumerate(NORMALE): x, y = V[j]; o += [f'<circle cx="{x + 40}" cy="{y}" r="23" fill="var(--fond)" stroke="var(--texte)" stroke-width="2"/>', t(x + 40, y + 5, f"{q} t", "middle", b=1, k=14), t(x + 8, y + 5, f"village {j + 1}", "end")]
    for m, (x, y) in M.items(): F = m == "B"; o += [f'<rect x="{x - 82}" y="{y - 30}" width="164" height="60" fill="var(--fond)" stroke="var(--{"texte2" if F else "domaine"})" stroke-width="{1.5 if F else 3}"' + (' stroke-dasharray="6 5"' if F else "") + "/>", t(x, y - 3, f"moulin {m}", "middle", "texte2" if F else "texte", 1), t(x, y + 18, "fermé" if F else f"{30 if m == 'A' else 90} t sur {PLACE[m]}", "middle", "texte2" if F else "texte", k=14)]
    ecrire("plan", 280, "Le village 1 livre au moulin A, les villages 2, 3 et 4 au moulin C ; le moulin B est fermé", *o)
    # 4. le seuil
    P = lambda p, c: (1 - p) * (total(c, .8) + total(c, 1)) / 2 + p * total(c, 1.2); s = 38 / 246; X = lambda p: 90 + p * 1230; Y = lambda g: 250 - (g - 650) * 1.02
    ecrire("seuil", 304, "Les coûts moyens se croisent pour une probabilité de 15 % ; à une chance sur trois, A et C coûtent 740 contre 784", l([(90, 26), (90, 250), (X(.52), 250)]), l([(X(0), Y(P(0, "C"))), (X(.5), Y(P(.5, "C")))], "texte2", 3.5), l([(X(0), Y(P(0, "AC"))), (X(.5), Y(P(.5, "AC")))], "domaine", 4), l([(X(s), Y(P(s, "C"))), (X(s), 250)], "texte", 1.3, "5 5"), l([(X(1 / 3), Y(784)), (X(1 / 3), 250)], "texte", 1.3, "5 5"), opt(X(1 / 3), Y(740), "740", 0, 14), t(X(1 / 3) - 8, Y(784) - 10, "784", "end", b=1), t(X(.45), Y(P(.45, "C")) - 14, "C seul", "end", "texte2", 1), t(X(.5), Y(P(.5, "AC")) + 26, "A et C", "end", "domaine", 1), *[t(X(p), 272, n, "middle") for p, n in ((0, "0"), (s, "15 %"), (1 / 3, "1/3"), (.5, "50 %"))], *[t(80, Y(v) + 5, nb(v), "end") for v in (650, 700, 750, 800, 850)], t(X(.52), 297, "probabilité d'une récolte forte", "end"), t(100, 30, "coût moyen"))
