"""Figures du chapitre 2, calculées à partir des données du texte. Écrit les SVG du site et les PDF (clair, sombre)."""
import re, shutil, subprocess, sys
from pathlib import Path
from math import sqrt
ICI = Path(__file__).resolve().parent; sys.path.insert(0, str(ICI.parents[2] / "outils"))
from design import K as COUL
D, K, H = 1200, 5000, 300; Q0 = sqrt(2 * K * D / H); C = lambda q: D * K / q + H * q / 2
def t(x, y, s, a="start", c="texte", b=0, k=15): return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{a}" style="font:{600 if b else 400} {k}px &quot;IBM Plex Sans&quot;,Arial,sans-serif;fill:var(--{c})">{s}</text>'
def l(p, c="texte", w=1.5, d="", f="none"): return f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{f}" stroke="var(--{c})" stroke-width="{w}"' + (f' stroke-dasharray="{d}"' if d else "") + ' stroke-linejoin="round"/>'
def poly(p, c, o=1): return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="var(--{c})" fill-opacity="{o}"/>'
def opt(x, y, s, dx=0, dy=-44):
    w = 8.3 * len(s) + 20
    return f'<rect x="{x + dx - w / 2:.1f}" y="{y + dy:.1f}" width="{w:.1f}" height="28" fill="var(--optimum)"/>' + t(x + dx, y + dy + 19, s, "middle", "suropt", 1) + f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7.5" fill="var(--optimum)" stroke="var(--suropt)" stroke-width="2"/>'
def ecrire(nom, h, alt, *e):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" class="fig" viewBox="0 0 760 {h}" role="img" aria-label="{alt}">' + "".join(e) + "</svg>"
    (ICI / f"{nom}.svg").write_text(s, encoding="utf8"); (ICI / "pdf").mkdir(exist_ok=True)
    if not shutil.which("rsvg-convert"): return print(nom, ": SVG seul, rsvg-convert absent ; les PDF fournis restent valables")
    for m in ("clair", "sombre"):
        u = re.sub(r"var\(--(\w+)\)", lambda x: COUL[x[1]][m], s)
        subprocess.run(["rsvg-convert", "-f", "pdf", "-o", str(ICI / "pdf" / f"{nom}-{m}.pdf")], input=u.encode(), check=True)
        g = re.sub(r"(\d+)px &quot;", lambda x: f"{round(int(x[1]) * 1.3)}px &quot;", u).replace('viewBox="0 0 760', 'viewBox="-24 -6 812')  # lettres plus grandes pour la projection
        g = re.sub(r'<rect x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="28"', lambda x: f'<rect x="{float(x[1]) - float(x[3]) * .15:.1f}" y="{float(x[2]) - 4}" width="{float(x[3]) * 1.3:.1f}" height="34"', g)
        subprocess.run(["rsvg-convert", "-f", "pdf", "-o", str(ICI / "pdf" / f"{nom}-{m}-expose.pdf")], input=g.encode(), check=True)
nb = lambda v: f"{v:,.0f}".replace(",", "\u00a0")
# 1. dents de scie
x0, x1, yb, yh = 70, 610, 250, 60; T = (x1 - x0) / 3
p = [(x0, yh)]
for i in range(3): p += [(x0 + T * (i + 1), yb)] + ([(x0 + T * (i + 1), yh)] if i < 2 else [])
ecrire("dents", 300, "Le stock descend de Q à zéro, puis remonte à Q à chaque livraison", poly([(x0, yb)] + p, "domaine", .16), l([(x0, 25), (x0, yb), (720, yb)]), l(p, "domaine", 3),
  l([(x0, (yb + yh) / 2), (x1, (yb + yh) / 2)], "texte", 1.5, "6 5"), t(x0 - 10, yh + 5, "Q", "end"), t(x0 - 10, (yb + yh) / 2 + 5, "Q/2", "end"), t(x0 - 10, yb + 5, "0", "end"), t(x1 + 12, (yb + yh) / 2 + 5, "stock moyen"), t(x0 + 6, 32, "stock"), t(720, yb + 24, "temps", "end"),
  l([(x0 + 2, yb + 16), (x0 + T - 2, yb + 16)]), t(x0 + T / 2, yb + 37, "T = Q/D", "middle"), t(x0 + T + 10, yh + 5, "livraison"))
# 2. lots inégaux ou égaux
def dents(x, lots, w, ech, c):
    q, o = x, []
    for a in lots: o += [(q, yb), (q, yb - a * ech), (q + w * a / sum(lots), yb)]; q += w * a / sum(lots)
    return poly(o, c, .2) + l(o, c, 3)
ecrire("lots", 300, "À nombre de commandes égal, deux lots égaux gardent moins de stock que deux lots inégaux", dents(50, [900, 300], 300, .19, "erreur"), l([(50, 40), (50, yb), (365, yb)]), t(200, 26, "Lots de 900 et 300", "middle", b=1), t(200, 285, "stock moyen : 375", "middle"),
  dents(430, [600, 600], 300, .19, "domaine"), l([(430, 40), (430, yb), (745, yb)]), t(580, 26, "Deux lots de 600", "middle", b=1), t(580, 285, "stock moyen : 300", "middle"))
# 3. coûts
X = lambda q: 80 + q * 1.22; Y = lambda c: 330 - c * .00245
qs = [55 + 2.5 * i for i in range(171)]; qs = [q for q in qs if q <= 460]
ecrire("couts", 375, "Le coût total est minimal pour des commandes de 200 sacs", l([(80, 25), (80, 330), (690, 330)]), *[t(X(q), 352, q, "middle") for q in (100, 200, 300, 400)], *[t(70, Y(c) + 5, nb(c), "end") for c in (30000, 60000, 90000, 120000)],
  l([(X(q), Y(D * K / q)) for q in qs], "texte2", 2, "7 5"), l([(X(q), Y(H * q / 2)) for q in qs], "texte2", 2), l([(X(q), Y(C(q))) for q in qs], "domaine", 4), l([(X(Q0), Y(C(Q0))), (X(Q0), 330)], "texte", 1.5, "4 4"), l([(80, Y(30000)), (X(Q0), Y(30000))], "texte", 1, "4 4"),
  t(X(460) + 8, Y(C(460)) + 5, "coût total", b=1), t(X(460) + 8, Y(H * 230) + 16, "garde"), t(X(460) + 8, Y(D * K / 460) + 5, "commandes"), opt(X(Q0), Y(C(Q0)), "200 sacs, 60\u00a0000 DA"), t(690, 370, "Q, sacs par commande", "end"), t(88, 32, "dinars par an"))
# 4. sensibilité
X = lambda r: 80 + (r - .3) * 270; Y = lambda f: 300 - (f - 1) * 260; g = lambda r: (r + 1 / r) / 2
rs = [.36 + .01 * i for i in range(215)]
ecrire("sensibilite", 345, "Près de l'optimum, le surcoût reste faible", f'<rect x="{X(.8):.1f}" y="40" width="{X(1.25) - X(.8):.1f}" height="260" fill="var(--domaine)" fill-opacity=".16"/>', l([(80, 25), (80, 300), (710, 300)]), *[t(X(r), 322, s, "middle") for r, s in ((.5, "0,5"), (.8, "0,8"), (1.25, "1,25"), (1.5, "1,5"), (2, "2"))], *[t(70, Y(1 + p / 100) + 5, f"+{p} %" if p else "0", "end") for p in (0, 25, 50, 75, 100)],
  l([(X(r), Y(g(r))) for r in rs], "domaine", 4), *[f'<circle cx="{X(r):.1f}" cy="{Y(g(r)):.1f}" r="5" fill="var(--texte)"/>' for r in (.5, 2)], t(X(.5) + 13, Y(1.25) - 5, "+25 %"), t(X(2) + 10, Y(1.25) + 22, "+25 %"), t((X(.8) + X(1.25)) / 2, 60, "au plus", "middle", k=14), t((X(.8) + X(1.25)) / 2, 78, "2,5 % de surcoût", "middle", k=14), opt(X(1), Y(1), "Q*", 0, -46), t(710, 342, "Q / Q*", "end"))
# 5. délai
x0, x1, yb, yh = 80, 600, 250, 60; T = (x1 - x0) / 2; r = .3; yr = yb - (yb - yh) * r
ecrire("delai", 305, "On commande quand le stock atteint le point r, un délai L avant la rupture", l([(x0, 25), (x0, yb), (720, yb)]), l([(x0, yh), (x0 + T, yb), (x0 + T, yh), (x1, yb), (x1, yh)], "domaine", 3), l([(x0, yr), (x1, yr)], "texte", 1.5, "6 5"), t(x0 - 10, yr + 5, "r", "end"), t(x0 - 10, yh + 5, "Q", "end"), t(x1 + 12, yr + 5, "point de commande"),
  *[f'<circle cx="{x0 + T * (i + 1 - r):.1f}" cy="{yr:.1f}" r="6" fill="var(--texte)"/>' + l([(x0 + T * (i + 1 - r), yr), (x0 + T * (i + 1 - r), yb + 14)], "texte", 1.2, "3 4") + l([(x0 + T * (i + 1 - r), yb + 14), (x0 + T * (i + 1), yb + 14)]) + t(x0 + T * (i + 1 - r / 2), yb + 35, "délai L", "middle") for i in (0, 1)], t(x0 + T * (1 - r) + 10, yr - 12, "commande"), t(x0 + T + 10, yh + 5, "livraison"), t(720, yb + 24, "temps", "end"), t(x0 + 6, 32, "stock"))
