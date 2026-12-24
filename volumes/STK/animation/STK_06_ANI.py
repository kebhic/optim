"""La courbe en cloche du délai (chapitre 6).   manim -qh --fps 30 STK_06_ANI.py Cloche
Données fictives du chapitre : 4 sacs par jour (loi de Poisson), délai de 15 jours, commandes de 200 sacs."""
import random
from collections import Counter
from math import exp, sqrt, pi
from manim import *
FOND, TEXTE, GRIS, DOM, OPT, ROUGE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2D21B", "#F2A08F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE); MathTex.set_default(color=TEXTE)
g = random.Random(11); s = sqrt(60)
def poisson():
    k, p = 0, g.random()
    while p > exp(-4): k += 1; p *= g.random()
    return k
def trajet():
    c = [0]
    for _ in range(15): c.append(c[-1] + poisson())
    return c
class Cloche(Scene):
    def dire(self, s, t=2.4):
        """Une phrase en bas de l'écran, remplacée par la suivante."""
        n = Text(s, font_size=32).to_edge(DOWN, buff=.4)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def construct(self):
        # 1. la question
        a = Text("Combien garder en réserve ?", font_size=54, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.4); self.dire("Le camion arrive dans 15 jours. Les ventes changent chaque jour.", 2.2); self.play(FadeOut(a, self.ph)); self.ph = None
        # 2. des délais simulés
        X = lambda j: -6 + j * .5; Y = lambda q: -2.55 + q * .066; P = lambda j, q: [X(j), Y(q), 0]
        ax = VGroup(Line(P(0, 0), P(15.4, 0), color=TEXTE, stroke_width=2), Line(P(0, 0), P(0, 88), color=TEXTE, stroke_width=2)); et = VGroup(*[Text(str(q), font_size=22, color=GRIS).move_to([X(0) - .35, Y(q), 0]) for q in (0, 20, 40, 60, 80)], Text("sacs vendus depuis la commande", font_size=24, color=GRIS).move_to([X(0) + 2.7, 3.45, 0]), Text("15 jours", font_size=24, color=GRIS).move_to([X(15), Y(0) - .28, 0]))
        tr = lambda c, w, o: VMobject(stroke_color=DOM, stroke_width=w, stroke_opacity=o).set_points_as_corners([P(j, q) for j, q in enumerate(c)])
        self.play(Create(ax), FadeIn(et), run_time=1); c = trajet(); m = tr(c, 5, 1); d = Dot(P(15, c[15]), color=DOM); self.play(Create(m), run_time=2.2, rate_func=linear); self.play(FadeIn(d), run_time=.3)
        self.dire(f"Un premier délai : {c[15]} sacs vendus en 15 jours.", 1.8); T = [trajet() for _ in range(39)]; L = [tr(q, 2, .5) for q in T]
        self.play(m.animate.set_stroke(width=2, opacity=.5), FadeOut(d), LaggedStart(*[Create(q) for q in L], lag_ratio=.05), run_time=3.2); mo = Line(P(0, 0), P(15, 60), color=TEXTE, stroke_width=5); self.play(Create(mo), run_time=.8); self.dire("Quarante délais : autour de 60 sacs, mais jamais pareil.", 2.4)
        # 3. l'histogramme, couché à droite
        n = 4000; C = Counter(trajet()[15] for _ in range(n)); k = 3.6 / .055; x0 = X(15) + .35; f = lambda q: exp(-(q - 60)**2 / 120) / s / sqrt(2 * pi)
        B = VGroup(*[Rectangle(width=max(.01, v / n * k), height=.066 * .85, stroke_width=0, fill_color=DOM, fill_opacity=.75).move_to([x0 + v / n * k / 2, Y(q), 0]) for q, v in sorted(C.items()) if 34 <= q <= 88])
        self.play(LaggedStart(*[GrowFromEdge(b, LEFT) for b in B], lag_ratio=.02), run_time=2); self.dire("Avec 4 000 délais, une forme apparaît.", 1.6)
        cl = VMobject(stroke_color=TEXTE, stroke_width=5).set_points_smoothly([[x0 + f(34 + i) * k, Y(34 + i), 0] for i in range(55)]); self.play(Create(cl), run_time=1.6); self.dire("C'est la courbe en cloche, la loi normale.", 2)
        # 4. le point de commande
        r = ValueTracker(60); lg = always_redraw(lambda: DashedLine([X(0), Y(r.get_value()), 0], [6.75, Y(r.get_value()), 0], color=OPT, stroke_width=4, dash_length=.12))
        def zone():
            q0 = r.get_value(); q = [q0 + (90 - q0) * i / 40 for i in range(41)]
            return Polygon(*[[x0, Y(q0), 0]], *[[x0 + f(a) * k, Y(a), 0] for a in q], [x0, Y(90), 0], stroke_width=0, fill_color=ROUGE, fill_opacity=.9)
        zo = always_redraw(zone); self.play(FadeOut(B, et[-2]), FadeIn(zo), Create(lg), run_time=.9)
        t1 = Text("commander à 60 : 50 % de ruptures", font_size=28, color=OPT, weight=SEMIBOLD).move_to([-2.6, Y(60) + 1.35, 0]).add_background_rectangle(FOND, .85, buff=.08); self.play(FadeIn(t1)); self.dire("Sans réserve, une livraison sur deux arrive trop tard.", 2.2)
        self.play(FadeOut(t1), r.animate.set_value(60 + 1.645 * s), run_time=2); t2 = Text("commander à 72,7 : 5 % de ruptures", font_size=28, color=OPT, weight=SEMIBOLD).move_to([-2.6, Y(72.7) + .45, 0]).add_background_rectangle(FOND, .85, buff=.08); self.play(FadeIn(t2)); self.dire("Avec 12,7 sacs de réserve, le risque tombe à 5 %.", 2.4)
        self.play(FadeOut(t2), r.animate.set_value(60 + 2.326 * s), run_time=1.4); t3 = Text("commander à 78 : 1 % de ruptures", font_size=28, color=OPT, weight=SEMIBOLD).move_to([-2.6, Y(78) + .42, 0]).add_background_rectangle(FOND, .85, buff=.08); self.play(FadeIn(t3)); self.dire("Pour descendre à 1 %, il faut 18 sacs. Le risque zéro n'existe pas.", 2.8)
        # 5. synthèse
        for q in (lg, zo): q.clear_updaters()
        self.play(*[FadeOut(q) for q in list(self.mobjects)], run_time=.7); self.ph = None
        e = MathTex(r"r=\mu+z_p\,\sigma_L", font_size=72, color=OPT).shift(UP * 2.3); self.play(Write(e), run_time=1.2)
        z = VGroup(*[Text(q, font_size=40) for q in ("On choisit un risque, et on connaît son prix.", "L'incertitude suit la racine carrée du délai.", "La courbe en cloche reste une approximation.")]).arrange(DOWN, buff=.6, aligned_edge=LEFT).shift(DOWN * .4)
        for q in z: self.play(FadeIn(q, run_time=.6)); self.wait(1.2)
        self.play(FadeIn(Text("OPTIM. Gestion des stocks, chapitre 6. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.5))); self.wait(2.4)
