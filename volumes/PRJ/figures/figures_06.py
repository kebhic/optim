"""Figures du chapitre 6 : la durée la moins chère.   python volumes/PRJ/figures/figures_06.py"""
from figures_05 import *
H = 48  # milliers de dinars par semaine : local et chef de projet
G6 = {D: k for D, (k, _) in meilleur().items()}
def total(h=H, g=G6): return {D: h * D + k for D, k in g.items()}
def prix_moindre(D):
    """Moindre prix pour une durée D, entière ou non : droites entre les durées entières."""
    a = min(int(D), 17); return G6[a + 1] + (a + 1 - D) * (G6[a] - G6[a + 1])
if __name__ == "__main__":
    C = total(); assert min(C, key=C.get) == 15 and C == {18: 864, 17: 846, 16: 828, 15: 825, 14: 827, 13: 839}
    # deux coûts empilés
    o = [l([(60, 280), (730, 280)], "texte2", 1.5)]; e = .26
    for i, D in enumerate(sorted(C)):
        x = 80 + 108 * i; a, b = e * H * D, e * G6[D]; o += [f'<rect x="{x}" y="{280 - a:.1f}" width="76" height="{a:.1f}" fill="var(--domaine)" fill-opacity=".45"/>', f'<rect x="{x}" y="{280 - a - b:.1f}" width="76" height="{b:.1f}" fill="var(--erreur)"/>', t(x + 38, 272 - a - b, str(C[D]), "middle", b=1, k=17), t(x + 38, 304, str(D), "middle", b=1), t(x + 38, 220, str(H * D), "middle", "texte")]
        if G6[D] >= 100: o.append(t(x + 38, 286 - a - b / 2, str(G6[D]), "middle", "fond", 1))
    ecrire("deux-couts", 344, "Coût total pour chaque durée de 13 à 18 semaines : le coût par semaine monte avec la durée, l’accélération descend", *o, t(395, 330, "durée du projet, en semaines", "middle", "texte2"))
    # le creux
    X = lambda D: 90 + 116 * (D - 13); Y = lambda c: 270 - 5 * (c - 820); z = [13 + i / 20 for i in range(101)]
    o = [l([(X(13), Y(v)), (X(18), Y(v))], "filet", 1.2) for v in range(820, 861, 10)] + [t(80, Y(v) + 5, str(v), "end") for v in range(820, 861, 10)] + [t(X(D), 296, str(D), "middle") for D in C] + [l([(X(v), Y(H * v + prix_moindre(v))) for v in z], "domaine", 3.5)] + [f'<circle cx="{X(D):.1f}" cy="{Y(k):.1f}" r="5" fill="var(--domaine)"/>' for D, k in C.items()] + [opt(X(15), Y(825), "825", 0, -52), t(380, 322, "durée du projet, en semaines", "middle", "texte2"), t(20, 16, "coût total", c="texte2")]
    ecrire("creux", 332, "Courbe du coût total en forme de creux, avec le point le plus bas à 15 semaines, pour 825", *o)
    # la courbe du moindre prix et ses pentes
    X = lambda D: 90 + 116 * (D - 13); Y = lambda c: 280 - 1.12 * c; o = [l([(X(13), Y(v)), (X(18), Y(v))], "filet", 1.2) for v in range(0, 226, 50)] + [t(80, Y(v) + 5, str(v), "end") for v in range(0, 226, 50)] + [t(X(D), 304, str(D), "middle") for D in C] + [l([(X(D), Y(G6[D])) for D in sorted(G6)], "erreur", 3.5)] + [f'<circle cx="{X(D):.1f}" cy="{Y(k):.1f}" r="5" fill="var(--erreur)"/>' for D, k in G6.items()] + [t(X(D + .5) + 12, Y((G6[D] + G6[D + 1]) / 2) - 8, f"{G6[D] - G6[D + 1]} par semaine", b=1) for D in range(13, 18)] + [t(380, 330, "durée voulue, en semaines", "middle", "texte2"), t(20, 16, "moindre prix", c="texte2")]
    ecrire("pentes", 340, "Moindre prix d’accélération selon la durée voulue ; les pentes sont 60, 50, 45, 30 et 30", *o)
    # la meilleure durée selon le coût d'une semaine
    X = lambda h: 80 + 8 * h; Y = lambda D: 250 - 36 * (D - 13); S = [(0, 30, 18), (30, 45, 16), (45, 50, 15), (50, 60, 14), (60, 80, 13)]; o = [l([(X(0), Y(D)), (X(80), Y(D))], "filet", 1.2) for D in C] + [t(70, Y(D) + 5, str(D), "end") for D in C] + [t(X(h), 282, str(h), "middle") for h in (0, 30, 45, 60, 80)]
    for i, (a, b, D) in enumerate(S): o.append(l([(X(a), Y(D)), (X(b), Y(D))], "domaine", 5)); o += [l([(X(b), Y(D)), (X(b), Y(S[i + 1][2]))], "domaine", 1.5, "5 4")] if i < 4 else []
    ecrire("loyer", 318, "Meilleure durée selon le coût d’une semaine : 18, puis 16, 15, 14 et 13 semaines", *o, l([(X(48), 40), (X(48), 262)], "erreur", 2.5), t(X(48) + 10, 50, "la crèche : 48", c="erreur", b=1), t(400, 308, "coût d’une semaine, en milliers de dinars", "middle", "texte2"), t(20, 34, "meilleure durée", c="texte2"))
    # pénalité et prime
    A = {D: k + 40 * max(0, D - 14) for D, k in C.items()}; B = {D: k - 20 * max(0, 15 - D) for D, k in C.items()}; assert min(A, key=A.get) == 14 and min(B, key=B.get) == 13
    X = lambda D: 90 + 100 * (D - 13); Y = lambda c: 280 - 1.05 * (c - 790); o = [l([(X(13), Y(v)), (X(18), Y(v))], "filet", 1.2) for v in range(800, 1041, 40)] + [t(80, Y(v) + 5, nb(v), "end") for v in range(800, 1041, 40)] + [t(X(D), 316, str(D), "middle") for D in C]
    for q, c, w, nom, dy in ((A, "erreur", 3, "pénalité", 5), (C, "domaine", 3, "sans contrat", 5), (B, "texte2", 3, "prime", 16)): b = min(q, key=q.get); o += [l([(X(D), Y(q[D])) for D in sorted(q)], c, w, "" if q is not B else "8 5"), f'<circle cx="{X(b):.1f}" cy="{Y(q[b]):.1f}" r="7" fill="var(--{c})"/>', t(X(18) + 10, Y(q[18]) + dy, nom, c=c, b=1) if q is not B else t(X(13.5), Y(803) + 26, nom, c=c, b=1)]
    ecrire("contrat", 350, "Coût total sans contrat, avec pénalité de retard après 14 semaines et avec prime avant 15 semaines ; les meilleures durées sont 15, 14 et 13", *o, t(340, 342, "durée du projet, en semaines", "middle", "texte2"))
