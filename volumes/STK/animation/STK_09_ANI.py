"""Le prix d'un mètre carré (chapitre 9).   manim -qh --fps 30 STK_09_ANI.py Place
Données fictives du chapitre : ciment, carrelage, isolant ; dépôt de 30 mètres carrés."""
import sys
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_09 import A, q, cout, place, mult
FOND, TEXTE, GRIS, DOM, OPT, ROUGE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2D21B", "#F2A08F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE); MathTex.set_default(color=TEXTE)
nb = lambda v: f"{v:,.0f}".replace(",", "\u00a0")
class Place(Scene):
    def dire(self, s, t=2.4):
        """Une phrase en bas de l'écran, remplacée par la suivante."""
        n = Text(s, font_size=32).to_edge(DOWN, buff=.4)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def construct(self):
        # 1. la question
        a = Text("Le dépôt est trop petit", font_size=54, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.4); self.dire("Trois articles, un seul dépôt. Que faut-il réduire ?", 2.2); self.play(FadeOut(a, self.ph)); self.ph = None
        # 2. le dépôt de 30 mètres carrés, et les trois articles
        u = .29; x0 = -5.8; y0 = .1; H = 1.7; l = ValueTracker(0); C = (DOM, GRIS, ROUGE); N = ("ciment", "carrelage", "isolant")
        dep = Rectangle(width=30 * u, height=H + .3, color=TEXTE, stroke_width=4).move_to([x0 + 15 * u, y0, 0]); ti = Text("dépôt : 30 m²", font_size=28, weight=SEMIBOLD).move_to([x0, y0 + 1.35, 0], aligned_edge=LEFT)
        self.play(Create(dep), FadeIn(ti), run_time=1)
        def blocs(v):
            g = VGroup(); s = 0
            for y, a_, c, n in zip(v, A, C, N):
                p = y * a_[3]; r = Rectangle(width=p * u - .04, height=H, stroke_width=0, fill_color=c, fill_opacity=.85).move_to([x0 + (s + p / 2) * u, y0, 0]); s += p
                g.add(VGroup(r, Text(n, font_size=26, color=FOND, weight=SEMIBOLD).move_to(r).shift(UP * .3) if p * u > 1.4 else Text(n, font_size=20, color=c).move_to([r.get_x(), y0 - 1.3, 0]), Text(f"{y:.0f}", font_size=30, color=FOND, weight=SEMIBOLD).move_to(r).shift(DOWN * .25)))
            return g
        B = blocs(q(0))
        for b, s in zip(B, ("Le ciment : 200 sacs, 20 mètres carrés.", "Le carrelage : 100 unités, 4 mètres carrés.", "L'isolant : 100 unités, 16 mètres carrés. Il déborde.")): self.play(FadeIn(b, shift=DOWN * .3), run_time=.6); self.dire(s, 1.3)
        self.wait(.6)
        # 3. le prix monte
        self.dire("Faisons payer la place, de plus en plus cher.", 1.2); vif = always_redraw(lambda: blocs(q(l.get_value()))); self.remove(*B); self.add(vif)
        pr = always_redraw(lambda: Text(f"prix : {nb(l.get_value())} DA par m²", font_size=32, color=OPT, weight=SEMIBOLD).move_to([x0, 2.75, 0], aligned_edge=LEFT)); pl = always_redraw(lambda: Text(f"place : {place(q(l.get_value())):.1f} m²".replace(".", ","), font_size=32).move_to([1.2, 2.75, 0], aligned_edge=LEFT)); co = always_redraw(lambda: Text(f"coût : {nb(cout(q(l.get_value())))} DA", font_size=32).move_to([x0, -2.05, 0], aligned_edge=LEFT))
        self.play(FadeIn(pr, pl, co), run_time=.5); self.play(l.animate.set_value(300), run_time=2.6, rate_func=linear); self.dire("Chacun réduit, mais pas de la même façon.", .2); self.play(l.animate.set_value(mult(30)), run_time=3.4, rate_func=linear)
        self.play(dep.animate.set_color(OPT), run_time=.4); self.dire("À 745 dinars, tout entre dans le dépôt.", 2.4)
        z = VGroup(*[Text(f"{n} : − {p} %", font_size=30, color=c, weight=SEMIBOLD) for n, p, c in zip(N, (18, 12, 37), C)]).arrange(RIGHT, buff=.9).move_to([0, -2.05, 0]); self.play(FadeOut(co), FadeIn(z), run_time=.6); self.dire("L'isolant est encombrant et bon marché : il baisse le plus.", 2.8)
        # 4. la valeur d'un mètre carré
        for m in (vif, pr, pl, co): m.clear_updaters()
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None
        X = lambda W: -4.6 + (W - 20) * .42; Y = lambda c: -2.2 + (c - 95000) * .00021; ax = VGroup(Line([X(20), Y(95000), 0], [X(41), Y(95000), 0], color=TEXTE, stroke_width=2), Line([X(20), Y(95000), 0], [X(20), Y(117500), 0], color=TEXTE, stroke_width=2)); et = VGroup(*[Text(str(v), font_size=22, color=GRIS).move_to([X(v), Y(95000) - .25, 0]) for v in (20, 25, 30, 35, 40)], *[Text(nb(v), font_size=22, color=GRIS).move_to([X(20) - .65, Y(v), 0]) for v in (100000, 110000)], Text("coût annuel minimal", font_size=26, color=GRIS).move_to([X(20) + 2, Y(117500) + .1, 0]), Text("taille du dépôt, en m²", font_size=24, color=GRIS).move_to([X(41) + .1, Y(95000) - .6, 0], aligned_edge=RIGHT))
        cu = VMobject(stroke_color=DOM, stroke_width=5).set_points_as_corners([[X(20 + k / 4), Y(cout(q(mult(20 + k / 4)))), 0] for k in range(81)]); c0 = cout(q(mult(30))); self.play(Create(ax), FadeIn(et), run_time=.9); self.play(Create(cu), run_time=2)
        ta = DashedLine([X(24), Y(c0 + 6 * mult(30)), 0], [X(35), Y(c0 - 5 * mult(30)), 0], color=OPT, stroke_width=4); d = Dot([X(30), Y(c0), 0], radius=.1, color=OPT); self.play(FadeIn(d), Create(ta), FadeIn(Text("pente : 745 DA par m²", font_size=30, color=OPT, weight=SEMIBOLD).move_to([X(30) + .3, Y(c0) + 1.1, 0], aligned_edge=LEFT)), run_time=1)
        self.dire("Ce prix est la valeur d'un mètre carré de plus.", 2.4); self.dire("Si on peut louer moins cher, il faut louer.", 2.4)
        # 5. synthèse
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None
        e = MathTex(r"Q_j=\sqrt{\frac{2K_jD_j}{h_j+2\lambda w_j}}", font_size=62, color=OPT).shift(UP * 2); self.play(Write(e), run_time=1.4)
        z = VGroup(*[Text(s, font_size=38) for s in ("Une limite se transforme en prix.", "L'article encombrant et bon marché baisse le plus.", "Ce prix dit s'il faut agrandir.")]).arrange(DOWN, buff=.6, aligned_edge=LEFT).shift(DOWN * .7)
        for m in z: self.play(FadeIn(m, run_time=.6)); self.wait(1.2)
        self.play(FadeIn(Text("OPTIM. Gestion des stocks, chapitre 9. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.4)
