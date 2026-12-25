"""La limite des 13 600 dinars (chapitre 1).   manim -qh --fps 30 INT_01_ANI.py Laiterie
Données fictives du chapitre : 240 litres de lait, 14 heures de travail."""
import sys
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_01 import LAIT, PLANS, TEMPS, gain
FOND, TEXTE, GRIS, DOM, OPT, ROUGE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2D21B", "#F2A08F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE); MathTex.set_default(color=TEXTE)
nb = lambda v: f"{v:,.0f}".replace(",", "\u00a0")
class Laiterie(Scene):
    def dire(self, s, t=2.4):
        """Une phrase en bas de l'écran, remplacée par la suivante."""
        n = Text(s, font_size=32).to_edge(DOWN, buff=.4)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def vider(self):
        for m in self.mobjects: m.clear_updaters()
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None
    def construct(self):
        # 1. la question
        a = Text("Que fabriquer aujourd'hui ?", font_size=54, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.4); self.dire("Une laiterie a 240 litres de lait et 14 heures de travail.", 2.4); self.play(FadeOut(a, self.ph)); self.ph = None
        # 2. deux réservoirs que le plan remplit
        L = 9; x0 = -4.3; X, Y = ValueTracker(0), ValueTracker(0); H = .85
        fixe = VGroup(*[VGroup(Text(n, font_size=30).move_to([x0 - .3, y, 0], aligned_edge=RIGHT), Text(u, font_size=24, color=GRIS).move_to([x0 + L, y + .72, 0], aligned_edge=RIGHT)) for n, u, y in (("lait", "240 litres", 1.1), ("travail", "14 heures", -.7))])
        cadres = VGroup(*[Rectangle(width=L, height=H, color=TEXTE, stroke_width=3).move_to([x0 + L / 2, y, 0]) for y in (1.1, -.7)])
        def barres():
            g = VGroup(); x, y = X.get_value(), Y.get_value()
            for p, q, m, z in ((x, 2 * y, LAIT, 1.1), (x, 4 * y, TEMPS, -.7)):
                u, v = p / m * L, q / m * L
                if u > .02: g.add(Rectangle(width=u, height=H - .06, stroke_width=0, fill_color=DOM, fill_opacity=.9).move_to([x0 + u / 2, z, 0]))
                if v > .02: g.add(Rectangle(width=v, height=H - .06, stroke_width=0, fill_color=GRIS, fill_opacity=.9).move_to([x0 + u + v / 2, z, 0]))
            return g
        B = always_redraw(barres)
        ty = always_redraw(lambda: Text(f"yaourt : {X.get_value():.0f}", font_size=34, color=DOM, weight=SEMIBOLD).move_to([-6.2, 3.1, 0], aligned_edge=LEFT)); tf = always_redraw(lambda: Text(f"fromage : {Y.get_value():.0f}", font_size=34, color=GRIS, weight=SEMIBOLD).move_to([-2.6, 3.1, 0], aligned_edge=LEFT)); tg = always_redraw(lambda: Text(f"gain : {nb(round(gain(X.get_value(), Y.get_value())))} DA", font_size=34, weight=SEMIBOLD).move_to([1.6, 3.1, 0], aligned_edge=LEFT))
        self.play(FadeIn(fixe), Create(cadres), FadeIn(ty, tf, tg), run_time=1); self.add(B, cadres)
        self.dire("Que du fromage ?", .3); self.play(Y.animate.set_value(14), run_time=2.4, rate_func=linear); r = Text("reste 72 litres", font_size=26, color=ROUGE, weight=SEMIBOLD).move_to([3.4, 1.1, 0]); self.play(FadeIn(r), run_time=.4); self.dire("Il n'y a plus de travail, et il reste du lait : 11\u00a0200 dinars.", 2.6); self.play(FadeOut(r), Y.animate.set_value(0), run_time=.8)
        self.dire("Que du yaourt ?", .3); self.play(X.animate.set_value(40), run_time=2.4, rate_func=linear); r = Text("reste 4 heures", font_size=26, color=ROUGE, weight=SEMIBOLD).move_to([3.4, -.7, 0]); self.play(FadeIn(r), run_time=.4); self.dire("Il n'y a plus de lait, et il reste du travail : 12\u00a0000 dinars.", 2.6); self.play(FadeOut(r), run_time=.3)
        self.dire("Échangeons deux caisses de yaourt contre une de fromage.", .4); self.play(X.animate.set_value(24), Y.animate.set_value(8), run_time=3.6, rate_func=linear); self.play(cadres.animate.set_color(OPT), run_time=.4); self.dire("Tout est utilisé : 13\u00a0600 dinars.", 2.4); self.vider()
        # 3. tous les plans
        U = lambda g: -5.6 + g * .00078; yb = -2; k = {}; pts = VGroup(); base = Line([U(0), yb - .09, 0], [U(15000), yb - .09, 0], stroke_width=2)
        for x, y in sorted(PLANS, key=lambda p: gain(*p)): c = min(gain(x, y) // 400, 33); k[c] = k.get(c, 0) + 1; pts.add(Dot([U(c * 400 + 200), yb + .2 * (k[c] - 1) + .06, 0], radius=.075, color=DOM))
        pts[-1].set_color(OPT); self.play(Create(base), FadeIn(VGroup(*[Text(nb(v) if v else "0", font_size=22, color=GRIS).move_to([U(v), yb - .38, 0]) for v in (0, 4000, 8000, 12000)], Text("gain du plan, en dinars", font_size=24, color=GRIS).move_to([U(0), 2.9, 0], aligned_edge=LEFT))), run_time=.8)
        self.play(LaggedStart(*[FadeIn(p) for p in pts], lag_ratio=.012, run_time=3.6)); self.dire("Il y a 363 plans possibles. Chaque point est un plan.", 2.4)
        li = DashedLine([U(13620), yb - .09, 0], [U(13620), 2.5, 0], color=OPT, stroke_width=4); self.play(Create(li), FadeIn(Text("13\u00a0600", font_size=30, color=OPT, weight=SEMIBOLD).move_to([U(13620), 2.85, 0])), run_time=.8); self.dire("Aucun ne dépasse 13\u00a0600 dinars. Pourquoi ?", 2.4); self.vider()
        # 4. la preuve
        e = VGroup(MathTex(r"300\,x+800\,y", "=", r"200\,(x+2y)+100\,(x+4y)", font_size=52), MathTex(r"\le", r"200\times40+100\times56", font_size=52), MathTex("=", r"13\,600", font_size=60, color=OPT)); e[0].shift(UP * 2); e[1].next_to(e[0][1], DOWN, buff=.9, aligned_edge=LEFT); e[2].next_to(e[1], DOWN, buff=.8, aligned_edge=LEFT)
        self.play(Write(e[0]), run_time=1.8); self.dire("Le gain s'écrit avec le lait et le travail utilisés.", 2.2); self.play(Write(e[1]), run_time=1.4); self.dire("On ne peut pas utiliser plus que 40 et 56.", 2.2); self.play(Write(e[2]), run_time=.9); self.dire("Aucun plan ne peut donc gagner plus. C'est une preuve.", 3); self.vider()
        # 5. synthèse
        z = VGroup(*[Text(s, font_size=40) for s in ("On choisit, on veut, on est limité.", "Avec deux limites, le bon sens peut se tromper.", "Une preuve évite de tout essayer.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for m in z: self.play(FadeIn(m, run_time=.6)); self.wait(1.2)
        self.play(FadeIn(Text("OPTIM. Introduction à la recherche opérationnelle, chapitre 1. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.4)
