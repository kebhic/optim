"""L'ordre des ventes et le stock de départ (chapitre 1).   manim -qh --fps 30 STK_01_ANI.py Depart
Données fictives du chapitre : production de 200 palettes par mois, 1 200 palettes vendues en six mois."""
from manim import *
from itertools import accumulate
FOND, TEXTE, GRIS, DOM, OPT, ROUGE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2D21B", "#F2A08F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE); MathTex.set_default(color=TEXTE)
A, B, P = [100, 150, 200, 300, 250, 200], [300, 250, 200, 200, 150, 100], 200
cum = lambda v: list(accumulate(v, initial=0))
nb = lambda v: f"{v:,.0f}".replace(",", "\u00a0")
class Depart(Scene):
    def dire(self, s, t=2.4):
        """Une phrase en bas de l'écran, remplacée par la suivante."""
        n = Text(s, font_size=32).to_edge(DOWN, buff=.4)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def ligne(self, V, c, y0=0): return VMobject(stroke_color=c, stroke_width=6).set_points_as_corners([self.ax.c2p(m, y0 + q) for m, q in enumerate(cum(V))])
    def entre(self, V, c, y0=0):
        p = [self.ax.c2p(m, y0 + P * m) for m in range(7)] + [self.ax.c2p(m, q) for m, q in reversed(list(enumerate(cum(V))))]
        return Polygon(*p, stroke_width=0, fill_color=c, fill_opacity=.28)
    def tableau(self, V, titre):
        g = VGroup(Text(titre, font_size=30, weight=SEMIBOLD), *[VGroup(Text(f"mois {m}", font_size=24, color=GRIS), Text(str(v), font_size=26)).arrange(RIGHT, buff=.5) for m, v in enumerate(V, 1)], Text("total : 1 200", font_size=26, weight=SEMIBOLD))
        return g.arrange(DOWN, buff=.24).to_edge(RIGHT, buff=.8).shift(UP * .45)
    def construct(self):
        # 1. la question
        a = Text("Faut-il un stock au départ ?", font_size=56, weight=SEMIBOLD).shift(UP * 1.2); self.play(Write(a), run_time=1.4); self.wait(.6)
        d = VGroup(*[Text(s, font_size=34) for s in ("Une usine produit 200 palettes par mois.", "Elle en vend 1 200 en six mois.", "Production et ventes sont égales.")]).arrange(DOWN, aligned_edge=LEFT, buff=.38).next_to(a, DOWN, buff=.8)
        for x in d: self.play(FadeIn(x, run_time=.5)); self.wait(1)
        self.wait(1); self.play(FadeOut(a, d))
        # 2. les cumuls, année A
        self.ax = ax = Axes(x_range=[0, 6, 1], y_range=[0, 1400, 400], x_length=7.6, y_length=5.0, axis_config=dict(color=TEXTE, include_tip=False, stroke_width=2)).to_edge(LEFT, buff=1.3).shift(UP * .5)
        gx = VGroup(*[Text(str(m), font_size=22, color=GRIS).next_to(ax.c2p(m, 0), DOWN, buff=.15) for m in range(1, 7)]); gy = VGroup(*[Text(nb(v), font_size=22, color=GRIS).next_to(ax.c2p(0, v), LEFT, buff=.15) for v in (400, 800, 1200)])
        ly = Text("palettes, depuis le début", font_size=24, color=GRIS).next_to(ax.c2p(0, 1400), RIGHT, buff=.2)
        self.play(Create(ax), FadeIn(gx, gy, ly), run_time=1)
        ent = self.ligne([P] * 6, GRIS); eE = Text("entrées", font_size=26, color=GRIS).next_to(ax.c2p(3, 600), UL, buff=.12)
        self.play(Create(ent), FadeIn(eE), run_time=1.8); self.dire("On additionne tout ce qui est produit : 200, 400, 600…", 2)
        ta = self.tableau(A, "Année A"); self.play(FadeIn(ta))
        vA = self.ligne(A, DOM); eA = Text("ventes", font_size=26, color=DOM).next_to(ax.c2p(3, 450), DR, buff=.18)
        self.play(Create(vA), FadeIn(eA), run_time=2.4); self.dire("On additionne aussi les ventes. Ici, elles sont fortes à la fin.", 2.2)
        zA = self.entre(A, DOM); fl = DoubleArrow(ax.c2p(2, 250), ax.c2p(2, 400), buff=0, color=TEXTE, stroke_width=4, tip_length=.14); self.add(zA, vA, ent); self.play(FadeIn(zA), GrowFromCenter(fl), run_time=.8)
        self.dire("L'écart entre les deux lignes, c'est le stock.", 2.4)
        self.dire("Les entrées sont toujours en avance : aucun stock de départ.", 2.8)
        # 3. année B
        tb = self.tableau(B, "Année B"); vB = self.ligne(B, ROUGE); zB = self.entre(B, ROUGE); eB = Text("ventes", font_size=26, color=ROUGE).next_to(ax.c2p(4, 950), UL, buff=.15)
        self.play(FadeOut(zA, fl), FadeOut(self.ph), run_time=.5); self.ph = None
        self.play(ReplacementTransform(ta, tb), ReplacementTransform(vA, vB), ReplacementTransform(eA, eB), eE.animate.next_to(ax.c2p(3, 600), DR, buff=.18), run_time=2)
        self.dire("Le même total, mais les ventes sont fortes au début.", 2.2)
        self.play(FadeIn(zB)); self.dire("Les ventes passent devant : il manque des palettes.", 2.2)
        re = DoubleArrow(ax.c2p(2, 400), ax.c2p(2, 550), buff=0, color=TEXTE, stroke_width=4, tip_length=.14); er = Text("150", font_size=30, weight=SEMIBOLD).next_to(ax.c2p(2, 550), UL, buff=.12)
        self.play(GrowFromCenter(re), FadeIn(er)); self.dire("Le plus grand retard est de 150 palettes.", 2.4)
        # 4. on relève la ligne des entrées
        self.dire("Ajoutons un stock de départ.", .6); s = ValueTracker(0); self.remove(ent)
        haut = always_redraw(lambda: self.ligne([P] * 6, OPT if s.get_value() > 149.9 else GRIS, s.get_value()))
        val = always_redraw(lambda: Text(f"départ : {s.get_value():.0f}", font_size=30, color=OPT, weight=SEMIBOLD).next_to(ax.c2p(4.35, 330), RIGHT, buff=0))
        self.play(FadeOut(re, er, zB, eE), run_time=.5); self.add(haut, val, vB); self.play(s.animate.set_value(150), run_time=4, rate_func=linear); self.wait(.4)
        zC = self.entre(B, DOM, 150); self.add(zC, haut, vB); self.play(FadeIn(zC)); self.dire("Avec 150 palettes au départ, la rupture disparaît.", 2.6)
        # 5. la formule
        [m.clear_updaters() for m in self.mobjects]; self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None
        f1 = MathTex(r"S_t=S_0+A_t-B_t", font_size=62).shift(UP * 2.3); f2 = MathTex(r"S_t\ge0\quad\iff\quad S_0\ge B_t-A_t", font_size=58).shift(UP * .7); f3 = MathTex(r"S_0^{*}=\max_{t}\,(B_t-A_t)", font_size=66, color=OPT).shift(DOWN * 1.1)
        self.play(Write(f1), run_time=1.3); self.dire("Le stock : le départ, plus les entrées, moins les ventes.", 2.2)
        self.play(Write(f2), run_time=1.3); self.dire("Il ne doit jamais devenir négatif.", 1.8)
        self.play(Write(f3), run_time=1.5); self.dire("Le stock de départ couvre le plus grand retard.", 3)
        # 6. synthèse
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(x, font_size=40) for x in ("Le total des ventes ne suffit pas.", "Leur ordre compte.", "Le stock de départ couvre le plus grand retard.")]).arrange(DOWN, buff=.65, aligned_edge=LEFT)
        for x in z: self.play(FadeIn(x, run_time=.6)); self.wait(1.2)
        self.play(FadeIn(Text("OPTIM. Gestion des stocks, chapitre 1. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.5))); self.wait(2.4)
