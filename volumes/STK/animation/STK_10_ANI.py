"""Peut-on vivre sans stock ? (chapitre 10)   manim -qh --fps 30 STK_10_ANI.py Jat
Données fictives du chapitre : 4 sacs par jour, réserves de 12,7 et 4,7 sacs, route coupée pendant 20 jours."""
import sys
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_10 import S0, S1, cout, lot, stock
FOND, TEXTE, GRIS, DOM, OPT, ROUGE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2D21B", "#F2A08F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE); MathTex.set_default(color=TEXTE)
nb = lambda v: f"{v:,.0f}".replace(",", "\u00a0")
class Jat(Scene):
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
        a = Text("Peut-on vivre sans stock ?", font_size=54, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.4); self.dire("Le stock a des causes. Essayons de les réduire.", 2.2); self.play(FadeOut(a, self.ph)); self.ph = None
        # 2. les lots diminuent avec le coût d'une commande
        X = lambda j: -5.4 + j * .0365; Y = lambda v: -2 + v * .017
        ax = VGroup(Line([X(0), Y(0), 0], [X(306), Y(0), 0], stroke_width=2), Line([X(0), Y(0), 0], [X(0), Y(225), 0], stroke_width=2), *[Text(str(v), font_size=22, color=GRIS).move_to([X(0) - .4, Y(v), 0]) for v in (100, 200)], *[Text(str(v), font_size=22, color=GRIS).move_to([X(v), Y(0) - .27, 0]) for v in (0, 100, 200, 300)], Text("jours", font_size=22, color=GRIS).move_to([X(300) - .1, Y(0) + .25, 0])); ax[-1].move_to([X(262), Y(0) - .27, 0])
        def dents(Q):
            p = [[X(0), Y(Q), 0]]; j = Q / 4
            while j < 300.01: p += [[X(j), Y(0), 0], [X(j), Y(Q), 0]]; j += Q / 4
            return VMobject(stroke_color=DOM, stroke_width=4).set_points_as_corners(p[:-1] if j - Q / 4 > 299.9 else p + [[X(300), Y(Q - 4 * (300 - j + Q / 4)), 0]])
        k = ValueTracker(5000); c = always_redraw(lambda: dents(lot(k.get_value())))
        ti = always_redraw(lambda: Text(f"une commande : {nb(k.get_value())} DA", font_size=32, weight=SEMIBOLD).move_to([-5.4, 3.2, 0], aligned_edge=LEFT)); lo = always_redraw(lambda: Text(f"lot : {lot(k.get_value()):.0f} sacs", font_size=32, color=DOM, weight=SEMIBOLD).move_to([.6, 3.2, 0], aligned_edge=LEFT)); an = always_redraw(lambda: Text(f"par an : {nb(cout(k.get_value()))} DA", font_size=32).move_to([.6, 2.6, 0], aligned_edge=LEFT))
        self.play(FadeIn(ax), run_time=.6); self.play(Create(c), FadeIn(ti, lo, an), run_time=1.4); self.dire("Une commande coûte cher : on commande beaucoup à la fois.", 2)
        self.dire("Simplifions les commandes. Elles coûtent moins cher.", .3); self.play(k.animate.set_value(1250), run_time=3); self.wait(.8)
        self.play(k.animate.set_value(200), run_time=3); self.dire("Le lot tombe de 200 à 40 sacs. Le stock aussi.", 2.6); self.vider()
        # 3. la route est coupée, face aux deux organisations
        X = lambda j: -5.6 + j * .128; deb, dur, fin = 32, 20, 88; t = ValueTracker(0); f = .0115
        def panneau(y0, Q, s, nom, phase):
            pts = stock(Q, s, 4, deb, dur, fin, phase)
            def trace():
                T = max(t.get_value(), .05); p = []
                for (a, u), (b, v) in zip(pts, pts[1:]):
                    if a > T: break
                    p.append([X(a), y0 + u * f, 0]); w = min(b, T); p.append([X(w), y0 + (v if b <= T else u + (v - u) * (w - a) / (b - a)) * f, 0])
                return VMobject(stroke_color=DOM, stroke_width=4).set_points_as_corners(p)
            m = [b - a for (a, u), (b, v) in zip(pts, pts[1:]) if u == 0 and v == 0]; z = [(a, b) for (a, u), (b, v) in zip(pts, pts[1:]) if u == 0 and v == 0]
            vide = always_redraw(lambda: Line([X(z[0][0]), y0, 0], [X(min(max(t.get_value(), z[0][0] + .01), z[0][1])), y0, 0], color=ROUGE, stroke_width=10) if z and t.get_value() > z[0][0] else VMobject())
            return VGroup(Line([X(0), y0, 0], [X(fin) + .1, y0, 0], stroke_width=2), Text(nom, font_size=28, weight=SEMIBOLD).move_to([X(0), y0 + 2.62, 0], aligned_edge=LEFT)), always_redraw(trace), vide
        A, tA, vA = panneau(.75, 200, S0, "Lots de 200 sacs", 22); B, tB, vB = panneau(-2.35, 40, S1, "Lots de 40 sacs", 5); B[1].shift(DOWN * 1.35)
        self.play(FadeIn(A, B), run_time=.7); self.add(tA, tB, vA, vB); self.dire("Deux magasins vendent la même chose.", .2); self.play(t.animate.set_value(deb), run_time=3.6, rate_func=linear)
        zo = VGroup(*[Rectangle(width=dur * .128, height=h, stroke_width=0, fill_color=ROUGE, fill_opacity=.2).move_to([X(deb + dur / 2), y + h / 2, 0]) for y, h in ((.75, 2.5), (-2.35, 1.3))]); co = Text("route coupée", font_size=26, color=ROUGE, weight=SEMIBOLD).move_to([X(deb + dur / 2), 3.55, 0])
        self.play(FadeIn(zo, co), run_time=.5); self.dire("La route est coupée pendant 20 jours.", .4); self.play(t.animate.set_value(deb + dur), run_time=5, rate_func=linear); r = Text("plus rien à vendre", font_size=26, color=ROUGE, weight=SEMIBOLD).move_to([X(deb + dur) + .25, -1.35, 0], aligned_edge=LEFT); self.play(FadeIn(r), run_time=.4); self.dire("Le petit stock est vide. Le grand stock tient.", 2.2)
        self.play(FadeOut(r), run_time=.3); self.play(t.animate.set_value(fin), run_time=2.6, rate_func=linear); self.wait(.4); self.vider()
        # 4. les coûts
        T = Text("Un blocage tous les deux ans : coût annuel moyen", font_size=34, weight=SEMIBOLD).to_edge(UP, buff=.7); self.play(FadeIn(T), run_time=.5); g = VGroup()
        for j, (n, v, co_) in enumerate((("grands lots", 69477, GRIS), ("petits lots", 60383, DOM), ("petits lots et 56 sacs", 51713, OPT))):
            y = 1.5 - 1.35 * j; w = v / 69477 * 6; b = Rectangle(width=w, height=.75, stroke_width=0, fill_color=co_, fill_opacity=.9).move_to([-1.6 + w / 2, y, 0]); e = VGroup(Text(n, font_size=28).move_to([-1.85, y, 0], aligned_edge=RIGHT), b, Text(f"{nb(v)} DA", font_size=30, weight=SEMIBOLD).move_to([-1.6 + w + .2, y, 0], aligned_edge=LEFT)); self.play(FadeIn(e[0]), GrowFromEdge(b, LEFT), FadeIn(e[2]), run_time=.8); self.wait(.5)
        self.dire("De petits lots, et une réserve pour les blocages.", 3); self.vider()
        # 5. synthèse
        z = VGroup(*[Text(s, font_size=40) for s in ("Réduire d'abord les causes du stock.", "Le stock baisse ensuite.", "Calculer la protection contre les blocages.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for m in z: self.play(FadeIn(m, run_time=.6)); self.wait(1.2)
        self.play(FadeIn(Text("OPTIM. Gestion des stocks, chapitre 10. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.4)
