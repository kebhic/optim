"""Figures du chapitre 1, calculées à partir des données du texte.   python volumes/LIN/figures/figures_01.py"""
from traits import *
A = ((1, 2, 1), (1, 3, 2), (1, 3, 1)); B = (40, 70, 80); G = (4, 9, 6); NOMS = ("jus", "concentré", "sauce"); RES = ("Tomates", "Cuisson", "Mise en boîte")
usage = lambda x: tuple(sum(a * v for a, v in zip(r, x)) for r in A)
gain = lambda x: sum(g * v for g, v in zip(G, x))
def cuve(b, sauce=6, a=30): """Gain d'une seule cuve, avec a tonnes de A et b tonnes de B."""; return (sauce if a >= 3 * b else 4) * (a + b)
if __name__ == "__main__":
    # 1. quatre plans, quatre gains
    P = (("40 lots de jus", (40, 0, 0)), ("20 lots de concentré", (0, 20, 0)), ("35 lots de sauce", (0, 0, 35)), ("10 de jus, 30 de sauce", (10, 0, 30))); o = []; X0 = 224; f = 2.1
    for k, (n, x) in enumerate(P):
        y = 14 + 50 * k; g = gain(x); c = ("optimum", 1, "suropt") if g == 220 else ("domaine", .62, "texte"); assert all(u <= b for u, b in zip(usage(x), B))
        o += [t(X0 - 12, y + 23, n, "end", b=int(g == 220)), f'<rect x="{X0}" y="{y}" width="{g * f:.1f}" height="36" fill="var(--{c[0]})" fill-opacity="{c[1]}"/>', t(X0 + g * f - 12, y + 24, str(g), "end", c[2], 1)]
    ecrire("avis", 226, "Gains : jus seul 160, concentré seul 180, sauce seule 210, mélange de jus et de sauce 220", *o)
    # 2. ce que le meilleur plan utilise
    x = (10, 0, 30); o = []; X0 = 140; f = 7.0
    for k, (r, b, u) in enumerate(zip(A, B, usage(x))):
        y = 14 + 62 * k; j, s = r[0] * x[0], r[2] * x[2]
        o += [t(X0 - 12, y + 27, RES[k], "end"), f'<rect x="{X0}" y="{y}" width="{j * f}" height="42" fill="var(--texte2)" fill-opacity=".45"/>', f'<rect x="{X0 + j * f}" y="{y}" width="{s * f}" height="42" fill="var(--domaine)" fill-opacity=".62"/>', f'<rect x="{X0}" y="{y}" width="{b * f}" height="42" fill="none" stroke="var(--texte)" stroke-width="1.8"/>', t(X0 + j * f / 2, y + 27, str(j), "middle", b=1), t(X0 + (j + s / 2) * f, y + 27, str(s), "middle", b=1)]
        if b - u: o += [t(X0 + (u + b) / 2 * f, y + 27, f"reste {b - u} h", "middle", b=1)]
        else: o += [t(X0 + b * f + 12, y + 27, f"tout ({b} {'t' if k == 0 else 'h'})")]
    o += [f'<rect x="{X0}" y="206" width="20" height="16" fill="var(--texte2)" fill-opacity=".45"/>', t(X0 + 28, 219, "jus"), f'<rect x="{X0 + 120}" y="206" width="20" height="16" fill="var(--domaine)" fill-opacity=".62"/>', t(X0 + 148, 219, "sauce")]
    ecrire("restes", 232, "Le meilleur plan utilise toutes les tomates et toute la cuisson ; il reste 40 heures de mise en boîte", *o)
    # 3. le mélange
    boite = lambda x, y, w, a, b_, c="filet": f'<rect x="{x}" y="{y}" width="{w}" height="66" fill="var(--fond)" stroke="var(--{c})" stroke-width="2"/>' + t(x + w / 2, y + 28, a, "middle", b=1) + t(x + w / 2, y + 50, b_, "middle", "texte2")
    F = ((22.5, 47, 47), (7.5, 57, 187), (7.5, 177, 57), (22.5, 192, 192)); o = [l([(180, a), (580, b)], "domaine", 1.5 + q * .5) for q, a, b in F]
    fond = lambda x, y, s: f'<rect x="{x - 27}" y="{y - 17}" width="54" height="25" fill="var(--fond)"/>' + t(x, y + 2, s, "middle", "domaine", 1)
    o += [fond(380, 48, "22,5"), fond(270, 90, "7,5"), fond(270, 153, "7,5"), fond(380, 197, "22,5"), boite(8, 14, 172, "tomates A", "30 t, note 9", "texte2"), boite(8, 154, 172, "tomates B", "30 t, note 5", "texte2"), boite(580, 14, 172, "sauce, 30 t", "note 8", "domaine"), boite(580, 154, 172, "jus, 30 t", "note 6", "domaine")]
    ecrire("melange", 236, "22,5 tonnes de A et 7,5 de B vont dans la sauce ; 7,5 de A et 22,5 de B vont dans le jus", *o)
    # 4. une seule cuve
    X = lambda b: 80 + b * 20.4; Y = lambda g: 250 - (g - 140) * 1.75
    o = [l([(80, 22), (80, 250), (X(31.5), 250)]), l([(X(0), Y(cuve(0))), (X(10), Y(240))], "domaine", 4), l([(X(10), Y(160)), (X(30), Y(cuve(30)))], "domaine", 4), l([(X(10), Y(240)), (X(10), Y(160))], "texte2", 1.4, "5 5"), f'<circle cx="{X(10):.1f}" cy="{Y(160):.1f}" r="6" fill="var(--fond)" stroke="var(--domaine)" stroke-width="2.5"/>']
    o += [opt(X(10), Y(240), "240", 0, -42), opt(X(30), Y(240), "240", 0, -42), t(X(4), Y(222), "sauce", "middle", "domaine", 1), t(X(15), Y(192), "jus", "middle", "domaine", 1), f'<circle cx="{X(20):.1f}" cy="{Y(200):.1f}" r="6" fill="var(--texte)"/>', t(X(20) + 12, Y(200) + 20, "au milieu : 200")]
    o += [t(X(k), 270, str(k), "middle") for k in (0, 10, 20, 30)] + [t(70, Y(v) + 5, str(v), "end") for v in (160, 200, 240)] + [t(X(31.5), 294, "tonnes de B dans la cuve", "end"), t(92, 32, "gain")]
    ecrire("cuve", 302, "Avec une seule cuve, le gain monte à 240, tombe à 160 quand la note passe sous 8, puis remonte à 240", *o)
