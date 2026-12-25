"""Figures du chapitre 2, calculées à partir des données du texte.   python volumes/INT/figures/figures_02.py"""
from math import floor
from traits import *
JOURS = ((10, 9, 782), (30, 4, 731), (20, 6, 716), (30, 2, 591)); NOUVEAUX = ((25, 5, 729), (16, 8, 795))
gain = lambda x, y: 300 * x + 800 * y
def meilleur(b):
    """Meilleur plan entier si une caisse de fromage demande b minutes."""
    return max((gain(x, y), x, y) for x in range(41) for y in range(21) if x + 2 * y <= 40 and 15 * x + b * y <= 840)
G = lambda b: 12000 + 48000 / (b - 30) if b >= 42 else 16000
if __name__ == "__main__":
    # 1. les six étapes
    o = []; E = (("1", "Comprendre", "la question"), ("2", "Réunir", "les données"), ("3", "Écrire", "le modèle"), ("4", "Calculer", "un plan"), ("5", "Vérifier", "le modèle"), ("6", "Décider", "et suivre")); L = 111; pas = 124
    for k, (n, a, b) in enumerate(E):
        x = 14 + k * pas; o += [f'<rect x="{x}" y="112" width="{L}" height="76" fill="none" stroke="var(--{"domaine" if k != 4 else "erreur"})" stroke-width="2.4"/>', t(x + L / 2, 145, a, "middle", b=1, k=14), t(x + L / 2, 168, b, "middle", k=13), t(x + L / 2, 100, n, "middle", "texte2", 1)]
        if k < 5: o += [l([(x + L + 1, 150), (x + pas - 8, 150)], "texte", 2.2), poly([(x + pas - 1, 150), (x + pas - 9, 144), (x + pas - 9, 156)], "texte")]
    xv = 14 + 4 * pas + L / 2
    for k, h in ((0, 262), (1, 238), (2, 214)): x = 14 + k * pas + L / 2; o += [l([(xv, 190), (xv, h), (x, h), (x, 201)], "erreur", 2, "7 5"), poly([(x, 191), (x - 6, 203), (x + 6, 203)], "erreur")]
    o += [t(xv + 12, 232, "si le modèle échoue", c="erreur"), l([(14 + 5 * pas + L / 2, 86), (14 + 5 * pas + L / 2, 44), (14 + pas + L / 2, 44), (14 + pas + L / 2, 74)], "texte2", 2, "3 4"), poly([(14 + pas + L / 2, 84), (14 + pas + L / 2 - 6, 72), (14 + pas + L / 2 + 6, 72)], "texte2"), t(14 + 3 * pas + L / 2, 34, "quand la situation change", "middle", "texte2")]
    ecrire("etapes", 282, "Six étapes, de la question à la décision ; la vérification peut renvoyer aux trois premières", *o)
    # 2. annoncé et observé
    X = lambda m: 96 + (m - 550) * 2.2; Y = lambda m: 336 - (m - 550) * 1.12; o = [l([(96, 24), (96, 336), (X(840), 336)]), l([(X(560), Y(560)), (X(825), Y(825))], "texte2", 1.8, "7 5")]
    for J, neuf in ((JOURS, 0), (NOUVEAUX, 1)):
        for x, y, m in J:
            for b, c in ((60, "erreur"), (70, "domaine")):
                p = X(15 * x + b * y); q = Y(m); o.append(f'<circle cx="{p:.1f}" cy="{q:.1f}" r="7" fill="var(--{c})"/>' if not neuf else f'<rect x="{p - 6.5:.1f}" y="{q - 6.5:.1f}" width="13" height="13" fill="var(--fond)" stroke="var(--{c})" stroke-width="3"/>')
    o += [t(X(600), Y(745), "ancien modèle", "middle", "erreur", 1), t(X(752), Y(700), "nouveau modèle", "start", "domaine", 1), f'<circle cx="{X(700)}" cy="{Y(600)}" r="6" fill="var(--texte2)"/>', t(X(700) + 14, Y(600) + 5, "journées utilisées"), f'<rect x="{X(700) - 6}" y="{Y(577) - 6}" width="12" height="12" fill="var(--fond)" stroke="var(--texte2)" stroke-width="3"/>', t(X(700) + 14, Y(577) + 5, "journées nouvelles")]
    ecrire("verifier", 390, "Le nouveau modèle met les six journées sur la droite ; l'ancien annonce des durées trop courtes", *o, *[t(X(v), 359, str(v), "middle") for v in (600, 700, 800)], *[t(86, Y(v) + 5, str(v), "end") for v in (600, 700, 800)], t(X(840), 382, "durée annoncée, en minutes", "end"), t(106, 30, "durée observée, en minutes"))
    # 3. le gain selon le temps du fromage
    X = lambda b: 96 + (b - 35) * 11.2; Y = lambda g: 296 - (g - 12000) * .058; P = [35, 42] + [42 + k / 2 for k in range(1, 97)]
    pt = lambda b: f'<circle cx="{X(b):.1f}" cy="{Y(G(b)):.1f}" r="6" fill="var(--domaine)"/>'
    ecrire("temps", 354, "Le gain baisse de 16 000 dinars pour 42 minutes à 13 200 pour 70 minutes, de plus en plus lentement", l([(96, 24), (96, 296), (X(92), 296)]), l([(X(b), Y(G(b))) for b in P], "domaine", 4), pt(50), pt(60), t(X(50) + 12, Y(14400) - 6, "avec la machine : 14 400 DA"), t(X(60) + 10, Y(13600) - 10, "on le croyait : 13 600 DA"), opt(X(70), Y(13200), "13 200 DA", 24, 34), *[t(X(v), 318, str(v), "middle") for v in (40, 50, 60, 70, 80, 90)], *[t(86, Y(v) + 5, nb(v), "end") for v in (12000, 13000, 14000, 15000, 16000)], t(X(92), 344, "minutes pour une caisse de fromage", "end"), t(106, 30, "meilleur gain, en dinars"))
