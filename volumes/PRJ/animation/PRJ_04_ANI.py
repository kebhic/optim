"""Jouer un projet au hasard, un grand nombre de fois (chapitre 4).   manim -qh --fps 30 PRJ_04_ANI.py Hasard
Données fictives du chapitre."""
import sys
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_04 import *
FOND, TEXTE, GRIS, DOM, ROUGE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2A08F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
LET = list(AVANT); Lg = tirer(1_000_000); DD = np.max(list(Lg.values()), 0); CH = {k: round(100 * (DD <= k).mean()) for k in (18, 20, 21)}; assert CH == {18: 21, 20: 76, 21: 92}
NOM = dict(A="plans", B="autorisation", C="travaux", D="commande", E="livraison", F="recrutement", G="formation", H="meubles", I="inscriptions", J="visite")
X = lambda v: -3.6 + .39 * v
Y = lambda i: 3.45 - .37 * i
def barre(a, b, i, o=.45): return Rectangle(width=X(b) - X(a), height=.26, stroke_width=0, fill_color=DOM, fill_opacity=o).move_to([(X(a) + X(b)) / 2, Y(i), 0])
def essai(g):
    r = np.random.default_rng(g); d = {x: float(a) if a == b else a + (b - a) * r.beta(*formes(a, m, b)) for x, (a, m, b) in TROIS.items()}; s, D = tot(d=d); return d, s, D, max(chemins(), key=lambda c: sum(d[x] for x in c))
def fr(v): return f"{v:.1f}".replace(".", ",")
G = [g for g in range(400) if essai(g)[3] == "ABCHJ"][:3]; G += [next(g for g in range(400) if essai(g)[3] == "ABFGJ" and 19 < essai(g)[2] < 21)] + [g for g in range(20, 400) if g not in G][:10]
class Hasard(Scene):
    def dire(self, s, t=2.2):
        n = Text(s, font_size=32).to_edge(DOWN, buff=.3)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def construct(self):
        a = Text("Peut-on promettre 18 semaines ?", font_size=46, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.3); self.dire("Les durées sont des prévisions. Elles peuvent changer.", 1.7); self.play(FadeOut(a, self.ph)); self.ph = None
        # l'autorisation
        p, q = formes(*TROIS["B"]); ax = NumberLine([2, 9, 1], length=10, include_numbers=False, color=GRIS).shift(DOWN * 1.2); f = lambda x: 7.2 * gamma(p + q) / gamma(p) / gamma(q) * max(0, (x - 3) / 5) ** (p - 1) * max(0, (8 - x) / 5) ** (q - 1) / 5
        nb = VGroup(*[Text(str(k), font_size=28).next_to(ax.n2p(k), DOWN, buff=.22) for k in range(3, 9)]); c = ParametricFunction(lambda x: ax.n2p(x) + UP * f(x), t_range=[3.0001, 7.9999, .01], color=DOM, stroke_width=5); ti = Text("Durée de l'autorisation, en semaines", font_size=30, weight=SEMIBOLD).to_edge(UP, buff=.5)
        self.play(FadeIn(ti), Create(ax), FadeIn(nb)); pts = [(3, "optimiste"), (4, "la plus probable"), (8, "pessimiste")]
        for k, s in pts: self.play(FadeIn(Dot(ax.n2p(k), radius=.12, color=ROUGE), scale=2), FadeIn(Text(s, font_size=26, color=ROUGE).next_to(ax.n2p(k), DOWN, buff=.75 if k != 4 else 1.2)), run_time=.6); self.wait(.4)
        self.dire("On demande trois durées au lieu d'une.", 1.4); self.play(Create(c), run_time=1.4); self.dire("Certaines durées sont plus probables que d'autres.", 2.2); self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.6); self.ph = None
        # les tirages
        N = {x: Text(f"{x}  {NOM[x]}", font_size=20).move_to([0, Y(i), 0]).align_to([-6.6, 0, 0], LEFT) for i, x in enumerate(LET)}; s, D = tot(); Ba = {x: barre(s[x], s[x] + DUREE[x], i) for i, x in enumerate(LET)}
        bas = -2.55; axe = Line([X(14), bas, 0], [X(24.6), bas, 0], color=GRIS); gr = VGroup(*[Text(str(k), font_size=22, color=GRIS).move_to([X(k), bas - .22, 0]) for k in range(16, 25, 2)]); fin = Line([X(18), Y(0) + .2, 0], [X(18), bas, 0], color=TEXTE, stroke_width=3); nf = Text("18", font_size=30, weight=SEMIBOLD).move_to([X(18) + .5, Y(0), 0])
        self.play(*[FadeIn(n) for n in N.values()], *[GrowFromEdge(b, LEFT) for b in Ba.values()], FadeIn(axe, gr), run_time=1); self.play(FadeIn(fin, nf)); self.dire("Jouons le projet. Chaque durée est tirée au hasard.", .6); pile = {}; pts = VGroup()
        def jouer(g, t):
            d, s, D, c = essai(g); n = Text(fr(D), font_size=30, weight=SEMIBOLD).move_to([X(D) + .55, Y(0), 0])
            self.play(*[Transform(Ba[x], barre(s[x], s[x] + d[x], i, 1 if x in c else .35)) for i, x in enumerate(LET)], Transform(fin, Line([X(D), Y(0) + .2, 0], [X(D), bas, 0], color=TEXTE, stroke_width=3)), Transform(nf, n), run_time=t)
            k = int(2 * D); pile[k] = pile.get(k, 0) + 1; o = Dot([X((k + .5) / 2), bas + .12 + .18 * (pile[k] - 1), 0], radius=.08, color=ROUGE); pts.add(o); self.play(FadeIn(o, scale=2.5), run_time=.25 if t < .5 else .4)
        for g in G[:3]: jouer(g, 1); self.wait(.7)
        self.dire("Cette fois, le recrutement est long.", .2); jouer(G[3], 1); self.dire("Le chemin de l'équipe décide de la fin.", 1.9); self.dire("On recommence, encore et encore.", .1)
        for g in G[4:]: jouer(g, .3)
        self.play(*[FadeOut(m) for m in (*N.values(), *Ba.values(), fin, nf, pts, axe, gr, self.ph)], run_time=.6); self.ph = None
        # la montagne
        U = lambda v: -5.6 + 1.15 * (v - 14.5); h, e = np.histogram(DD, np.arange(14.5, 24.01, .25), density=True); base = -1.9; H = VGroup(*[Rectangle(width=.255, height=max(.004, 13.5 * k), stroke_width=0, fill_color=DOM, fill_opacity=.9).move_to([U(v + .125), base + 6.75 * k, 0]) for v, k in zip(e, h)]); ga = VGroup(Line([U(14.5), base, 0], [U(24.2), base, 0], color=GRIS), *[Text(str(k), font_size=26, color=GRIS).move_to([U(k), base - .3, 0]) for k in range(15, 25)]); ti = Text("Un million de projets", font_size=32, weight=SEMIBOLD).move_to([4.1, 3.3, 0])
        self.play(FadeIn(ga, ti)); self.play(LaggedStart(*[GrowFromEdge(r, DOWN) for r in H], lag_ratio=.02), run_time=1.6); self.dire("Voici la durée d'un million de projets.", 1.5); lig = None
        for k, s in ((18, "18 semaines : 21 % de chances. La promesse est risquée."), (20, "20 semaines : 76 % de chances."), (21, "21 semaines : 92 % de chances. La date est prudente.")):
            z = VGroup(Line([U(k), base, 0], [U(k), 3, 0], color=TEXTE, stroke_width=5), Text(f"{CH[k]} %", font_size=36, weight=SEMIBOLD).move_to([U(k), 3.35, 0])); an = [r.animate.set_fill(DOM if v < k - .01 else ROUGE, .9 if v < k - .01 else .45) for r, v in zip(H, e)]
            if lig is None: lig = z; self.play(FadeOut(ti), FadeIn(lig), *an, run_time=.9)
            else: self.play(Transform(lig, z), *an, run_time=.9)
            self.dire(s, 2.2)
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(q, font_size=34) for q in ("Une durée prévue n'est pas une durée sûre.", "Le chemin critique peut changer.", "On annonce une date, et la chance de la tenir.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for q in z: self.play(FadeIn(q, run_time=.6)); self.wait(1.3)
        self.play(FadeIn(Text("OPTIM. Gestion de projet, chapitre 4. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
