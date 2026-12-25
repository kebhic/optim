"""Figures du chapitre 7, calculées à partir des données du texte.   python volumes/INT/figures/figures_07.py"""
from traits import *
from figures_02 import JOURS, NOUVEAUX
fromage = lambda x, T=0: max(0., min((40 - x) / 2, (168 - T / 5 - 3 * x) / 14))
def reel(x, y, a, b): """Gain réel : a dinars pour les 20 premières caisses de yaourt, b ensuite."""; return a * min(x, 20) + b * max(x - 20, 0) + 800 * y
def triche(x, y, a, b): """Gain vu par le modèle à deux morceaux de 20 caisses : il prend d'abord le mieux payé."""; return max(a, b) * min(x, 20) + min(a, b) * max(x - 20, 0) + 800 * y
meilleur = lambda f, a, b: max((f(x, fromage(x), a, b), x) for x in (0, 20, 28, 40))
nettoyer = lambda T: max(12000, 13200 - 5 * T) if T else 13200
if __name__ == "__main__":
    # 1. le gain ralentit, le gain accélère
    o = []
    for g, (nom, a, b) in enumerate((("Le gain ralentit", 300, 150), ("Le gain accélère", 150, 450))):
        x0 = 62 + g * 380; yb = 246; X = lambda x: x0 + x * 7; Y = lambda v: yb - v * .0165; f = lambda x: reel(x, 0, a, b)
        o += [t(x0, 22, nom, b=1), l([(x0, 40), (x0, yb), (X(43), yb)]), l([(X(20), Y(f(20))), (X(20), yb)], "texte2", 1.2, "5 5")]
        if g: o += [l([(X(0), Y(0)), (X(20), Y(9000))], "erreur", 3, "8 5"), t(X(14.5), Y(9600), "ce que croit", "end", "erreur", k=13), t(X(14.5), Y(9600) + 17, "le solveur", "end", "erreur", k=13)]
        o += [l([(X(0), Y(0)), (X(20), Y(f(20))), (X(40), Y(f(40)))], "domaine", 4), t(X(10.5) if g else X(11) + 8, Y(3200) if g else Y(f(11)) + 14, f"{a} DA", c="domaine", b=1), t(X(31) + (8 if g else 0), Y(f(31)) + (12 if g else -14), f"{b} DA", "start" if g else "middle", "domaine", 1), *[t(X(k), yb + 19, str(k), "middle", k=13) for k in (0, 20, 40)], *[t(x0 - 7, Y(v) + 5, nb(v) if v else "0", "end", k=13) for v in (0, 6000, 12000)]]
    ecrire("morceaux", 302, "Le gain du yaourt monte de moins en moins vite à gauche, de plus en plus vite à droite", *o, t(442 + 301, 292, "caisses de yaourt", "end"))
    # 2. le nettoyage
    X = lambda T: 96 + T * 2.02; Y = lambda g: 252 - (g - 11500) * .118
    ecrire("nettoyage", 306, "Le gain baisse de 5 dinars par minute de nettoyage, puis reste à 12 000 au-delà de 240 minutes", l([(96, 26), (96, 252), (X(318), 252)]), l([(X(T), Y(nettoyer(T))) for T in (0, 240, 310)], "domaine", 4), l([(X(240), Y(12000)), (X(240), 252)], "texte", 1.2, "5 5"), opt(X(60), Y(12900), "60 min : 12 900 DA", 62, -48), t(X(276), Y(12000) - 14, "yaourt seul", "middle", "domaine", 1), t(X(92), Y(12330), "les deux produits", "middle", "domaine", 1), *[t(X(T), 273, str(T), "middle") for T in (0, 60, 120, 180, 240, 300)], *[t(86, Y(v) + 5, nb(v), "end") for v in (12000, 12500, 13000)], t(X(318), 298, "minutes de nettoyage", "end"), t(106, 30, "meilleur gain, en dinars"))
    # 3. le domaine de validité
    P = lambda x, y: (84 + 14 * x, 262 - 17.5 * y); J = [(x, y) for x, y, _ in JOURS + NOUVEAUX]; xs, ys = [p[0] for p in J], [p[1] for p in J]; assert (min(xs), max(xs), min(ys), max(ys)) == (10, 30, 2, 9)
    a, b = P(10, 9), P(30, 2); o = [poly([P(0, 0), P(40, 0), P(28, 6), P(0, 12)], "domaine", .22), l([P(0, 13.2), P(0, 0), P(46, 0)]), f'<rect x="{a[0]}" y="{a[1]}" width="{b[0] - a[0]}" height="{b[1] - a[1]}" fill="none" stroke="var(--texte)" stroke-width="1.6" stroke-dasharray="6 5"/>']
    o += [f'<circle cx="{P(*p)[0]}" cy="{P(*p)[1]}" r="6" fill="var(--domaine)"/>' for p in J] + [t(a[0] + 8, a[1] - 9, "journées observées"), opt(*P(28, 6), "plan (28, 6)", 84, -36), f'<circle cx="{P(40, 0)[0]}" cy="{P(40, 0)[1]}" r="7" fill="var(--erreur)"/>', t(P(40, 0)[0] + 4, P(40, 0)[1] - 16, "plan (40, 0) : jamais vu", "middle", "erreur", 1)]
    o += [t(P(k, 0)[0], 283, str(k), "middle") for k in (0, 10, 20, 30, 40)] + [t(74, P(0, k)[1] + 5, str(k), "end") for k in (2, 6, 9, 12)] + [t(P(46, 0)[0], 306, "caisses de yaourt", "end"), t(94, 24, "caisses de fromage")]
    ecrire("validite", 314, "Six journées entre 10 et 30 yaourt et entre 2 et 9 fromage ; le plan (28, 6) est dedans, le plan (40, 0) dehors", *o)
    # 4. annoncé, réel, meilleur
    o = []; X0 = 176; f = .034; L = (("Le gain baisse,", "modèle ancien", 13200, 12000, 12171), ("Le gain baisse,", "deux morceaux", 12171, 12171, 12171), ("Le gain monte,", "deux morceaux", 15171, 9171, 12000))
    for k, (n1, n2, a, r, m) in enumerate(L):
        y = 16 + k * 88; o += [t(X0 - 12, y + 26, n1, "end"), t(X0 - 12, y + 45, n2, "end"), f'<rect x="{X0}" y="{y}" width="{a * f:.1f}" height="29" fill="var(--texte2)" fill-opacity=".45"/>', f'<rect x="{X0}" y="{y + 32}" width="{r * f:.1f}" height="29" fill="var(--{"erreur" if k == 2 else "domaine"})" fill-opacity=".62"/>', t(X0 + 10, y + 20, f"annoncé : {nb(a)}"), t(X0 + 10, y + 52, f"réel : {nb(r)}", b=1), l([(X0 + m * f, y + 27), (X0 + m * f, y + 65)], "texte", 3)]
    o += [l([(X0 + 2, 286), (X0 + 2, 304)], "texte", 3), t(X0 + 12, 301, "le meilleur gain réel")]
    ecrire("ecarts", 312, "Avec la prime, le modèle annonce 15 171 et le plan rapporte 9 171 dinars, alors que 12 000 sont possibles", *o)
