"""Figures du chapitre 9, calculées à partir des données du texte.   python volumes/LIN/figures/figures_09.py"""
from fractions import Fraction as Fr
from traits import *
from figures_03 import fleche
# 1. l'éleveur : prix (DA/kg), protéines (kg par kg), énergie (milliers de kcal par kg)
ALIMENTS = {"orge": (40, Fr(1, 10), 3), "soja": (100, Fr(45, 100), Fr(5, 2)), "son": (20, Fr(15, 100), Fr(3, 2)), "maïs": (43, Fr(9, 100), Fr(33, 10))}
def apports(m): return tuple(sum(Fr(q) * ALIMENTS[n][k] for n, q in m.items()) for k in (0, 1, 2)) + (sum(m.values()),)
PRIX = (200, 20, -40)
def vaut(n): return PRIX[0] * ALIMENTS[n][1] + PRIX[1] * ALIMENTS[n][2] + PRIX[2]
# 2. l'atelier
DEM, NORM, SUP = (80, 90, 130, 140), (100,) * 4, (0, 0, 10, 30)
def stocks(d=DEM, n=NORM, s=SUP):
    S, k = [], 0
    for a, b, c in zip(d, n, s): k += b + c - a; S.append(k)
    return tuple(S)
def cout(d=DEM, n=NORM, s=SUP, h=1): return 10 * sum(n) + 14 * sum(s) + h * sum(stocks(d, n, s))
# 3. le magasin, du lundi au dimanche
JOURS, BESOIN, PLAN = ("lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"), (13, 11, 8, 11, 7, 11, 12), (1, 3, 0, 5, 0, 5, 2)
def presents(x): return tuple(sum(x[(i - k) % 7] for k in range(5)) for i in range(7))
if __name__ == "__main__":
    m = {"orge": 60, "soja": 20, "son": 20}; assert apports(m) == (4800, 18, 260, 100) and [vaut(n) for n in ALIMENTS] == [40, 100, 20, 44] and stocks() == (20, 30, 10, 0) and cout() == 4620 and sum(PLAN) == 16 and all(p >= b for p, b in zip(presents(PLAN), BESOIN))
    # la démarche
    B = [("1. Question", 20, 24), ("2. Données", 210, 24), ("3. Modèle", 400, 24), ("4. Réponse", 590, 24), ("5. Preuve", 590, 124), ("6. Fragilité", 400, 124), ("7. Note", 210, 124)]
    o = [f'<rect x="{x}" y="{y}" width="150" height="52" fill="var(--domaine)" fill-opacity="{.9 if n[0] in "17" else .16}"/>' + t(x + 75, y + 32, n, "middle", "fond" if n[0] in "17" else "texte", 1) for n, x, y in B] + [fleche(p, q, "texte2", 3, 4) for p, q in (((170, 50), (210, 50)), ((360, 50), (400, 50)), ((550, 50), (590, 50)), ((665, 76), (665, 124)), ((590, 150), (550, 150)), ((400, 150), (360, 150)), ((475, 124), (475, 76)))]
    ecrire("demarche", 196, "Sept étapes, de la question à la note ; la fragilité renvoie au modèle", *o)
    # la ration
    X = lambda v: 84 + 7.2 * v; Y = lambda v: 244 - 5.6 * v; T = [(20, 20), (80, 0), (Fr(160, 7), 0)]
    o = [poly([(X(a), Y(b)) for a, b in T], "domaine", .22), l([(84, 20), (84, 244), (X(90), 244)]), l([(X(Fr(120, 7)), Y(40)), (X(Fr(160, 7)), Y(0))], "domaine", 4), l([(X(0), Y(Fr(80, 3))), (X(80), Y(0))], "texte2", 4), t(X(19), Y(35), "à droite : assez de protéines"), t(X(41), Y(16), "en dessous : assez d'énergie"), t(X(38), Y(4), "recettes possibles", "middle", b=1), opt(X(20), Y(20), "20 et 20", -62, -14)]
    o += [t(X(v), 264, str(v), "middle") for v in (20, 40, 60, 80)] + [t(76, Y(v) + 5, str(v), "end") for v in (20, 40)] + [t(X(90), 288, "kilos de soja", "end"), t(94, 26, "kilos de son")]
    ecrire("ration", 298, "Un triangle de recettes possibles ; la moins chère est au coin, avec 20 kilos de soja et 20 de son", *o)
    # l'atelier
    Y = lambda v: 226 - 1.36 * v; o = [l([(60, 226), (740, 226)])]
    for k, (d, n, s, e) in enumerate(zip(DEM, NORM, SUP, stocks())):
        x = 92 + 168 * k; o += [f'<rect x="{x}" y="{Y(n):.1f}" width="86" height="{226 - Y(n):.1f}" fill="var(--domaine)"/>', f'<rect x="{x}" y="{Y(n + s):.1f}" width="86" height="{Y(n) - Y(n + s):.1f}" fill="var(--erreur)"/>' if s else "", l([(x - 16, Y(d)), (x + 102, Y(d))], "texte", 4), t(x + 43, 248, f"mois {k + 1}", "middle", b=1), t(x + 43, 272, f"en stock : {e}", "middle"), t(x + 43, Y(max(d, n + s)) - 9, f"demande {d}", "middle")]
        if s: o.append(t(x + 94, Y(n + s / 2) + 6 if s > 15 else Y(n + s / 2) + 8, f"+{s}", c="erreur", b=1))
    ecrire("atelier", 284, "Cent pièces en heures normales chaque mois ; 10 puis 30 en heures supplémentaires les deux derniers mois", *o)
    # le planning
    P = presents(PLAN); Y = lambda v: 214 - 11.5 * v; o = [l([(40, 214), (740, 214)])]
    for k, (n, b, p) in enumerate(zip(JOURS, BESOIN, P)):
        x = 58 + 98 * k; cle = k in (0, 1, 3, 5); o += [f'<rect x="{x}" y="{Y(p):.1f}" width="62" height="{214 - Y(p):.1f}" fill="var(--domaine)" fill-opacity="{1 if cle else .3}"/>', l([(x - 9, Y(b)), (x + 71, Y(b))], "texte", 4), t(x + 31, Y(p) - 10, str(p), "middle", b=1), t(x + 31, 236, n[:3], "middle", b=cle)]
    ecrire("planning", 250, "Présents chaque jour avec 16 employés ; le trait indique le besoin, couvert tous les jours", *o)
