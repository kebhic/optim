"""Un journal de plus ? (chapitre 7).   manim -qh --fps 30 STK_07_ANI.py Journal
Données fictives du chapitre : demande normale (100 ; 20), achat 20, vente 50, reprise 10 dinars."""
from math import exp, sqrt, pi, erf
from manim import *
FOND, TEXTE, GRIS, DOM, OPT, ROUGE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2D21B", "#F2A08F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE); MathTex.set_default(color=TEXTE)
F = lambda q: .5 * (1 + erf((q - 100) / 20 / sqrt(2))); gain = lambda k: 30 - 40 * F(k - .5)
def profit(q): z = (q - 100) / 20; return 4000 - 800 * (exp(-z * z / 2) / sqrt(2 * pi) - z * (1 - F(q))) - 10 * q
nb = lambda v: f"{v:,.0f}".replace(",", "\u00a0")
class Journal(Scene):
    def dire(self, s, t=2.4):
        """Une phrase en bas de l'écran, remplacée par la suivante."""
        n = Text(s, font_size=32).to_edge(DOWN, buff=.4)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def construct(self):
        # 1. la question et les deux coûts
        a = Text("Combien de journaux commander ?", font_size=54, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.4); self.dire("Il faut décider le matin, avant de connaître la demande.", 2.2); self.play(FadeOut(a, self.ph)); self.ph = None
        boite = lambda s, v, c: VGroup(Text(s, font_size=34), Text(v, font_size=48, color=c, weight=SEMIBOLD)).arrange(DOWN, buff=.35)
        b = VGroup(boite("un journal qui manque", "− 30 dinars", ROUGE), boite("un journal de trop", "− 10 dinars", DOM)).arrange(RIGHT, buff=2.2).shift(UP * .7); self.play(FadeIn(b[0]), run_time=.6); self.wait(.5); self.play(FadeIn(b[1]), run_time=.6); self.dire("Les deux erreurs n'ont pas le même prix.", 2.2); self.play(FadeOut(b, self.ph)); self.ph = None
        # 2. les journaux, un par un
        X = lambda k: -5.5 + (k - 60) * .122; Y = lambda g: 1.55 + g * .055
        ax = VGroup(Line([X(60), Y(-11), 0], [X(60), Y(32), 0], color=TEXTE, stroke_width=2), Line([X(60), Y(0), 0], [X(151), Y(0), 0], color=TEXTE, stroke_width=2)); et = VGroup(*[Text(str(v).replace("-", "−"), font_size=20, color=GRIS).move_to([X(60) - .35, Y(v), 0]) for v in (30, 0, -10)], Text("gain moyen du journal ajouté", font_size=24, color=GRIS).move_to([X(125), Y(30), 0]))
        R = {k: Rectangle(width=.1, height=max(.02, abs(gain(k)) * .055), stroke_width=0, fill_color=DOM if gain(k) > 0 else ROUGE, fill_opacity=.9).move_to([X(k - .5), Y(gain(k) / 2), 0]) for k in range(61, 151)}
        Yp = lambda p: -2.75 + (p - 1750) * .00235; ay = VGroup(Line([X(60), Yp(1750), 0], [X(60), Yp(2850), 0], color=TEXTE, stroke_width=2), Line([X(60), Yp(1750), 0], [X(151), Yp(1750), 0], color=TEXTE, stroke_width=2)); ep = VGroup(*[Text(nb(v), font_size=20, color=GRIS).move_to([X(60) - .5, Yp(v), 0]) for v in (2000, 2400, 2800)], Text("profit moyen", font_size=24, color=GRIS).move_to([X(142), Yp(1950), 0]))
        self.play(Create(ax), Create(ay), FadeIn(et, ep), run_time=1); q = ValueTracker(60)
        co = always_redraw(lambda: VMobject(stroke_color=TEXTE, stroke_width=4).set_points_as_corners([[X(60 + (q.get_value() - 60) * i / 60), Yp(profit(60 + (q.get_value() - 60) * i / 60)), 0] for i in range(61)]) if q.get_value() > 60.01 else VMobject())
        pt = always_redraw(lambda: Dot([X(q.get_value()), Yp(profit(q.get_value())), 0], radius=.08, color=TEXTE)); cp = always_redraw(lambda: Text(f"{q.get_value():.0f} journaux : {nb(profit(q.get_value()))} DA", font_size=28, weight=SEMIBOLD).move_to([X(133), Yp(2290), 0])); self.add(co, pt); self.play(FadeIn(cp), run_time=.3)
        def ajouter(i, j, d): self.play(LaggedStart(*[FadeIn(R[k], shift=UP * .1) for k in range(i, j + 1)], lag_ratio=.6), q.animate.set_value(j), run_time=d, rate_func=linear)
        self.dire("Les premiers journaux se vendent presque toujours.", .4); ajouter(61, 80, 2.6); self.wait(.8)
        self.dire("Chaque journal de plus se vend un peu moins souvent.", .4); ajouter(81, 100, 2.6); self.wait(.6); self.dire("À 100, la moyenne, il rapporte encore 10 dinars.", 2); ajouter(101, 113, 2)
        o = DashedLine([X(113), Y(0), 0], [X(113), Yp(1750), 0], color=OPT, stroke_width=4); l = Text("113", font_size=32, color=OPT, weight=SEMIBOLD).move_to([X(113), Y(10), 0]); d = Dot([X(113), Yp(profit(113)), 0], radius=.12, color=OPT); self.play(Create(o), FadeIn(l, d), run_time=.8); self.dire("À 113, le suivant ne rapporte plus rien. On s'arrête.", 2.6)
        ajouter(114, 147, 3.2); self.dire("Au-delà, chaque journal fait baisser le profit.", 2.6)
        # 3. le théorème
        for m in (co, pt, cp): m.clear_updaters()
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None
        e = MathTex(r"F(Q^{*})=\frac{c_u}{c_u+c_o}=\frac{30}{30+10}=75\,\%", font_size=62, color=OPT).shift(UP * 2.1); self.play(Write(e), run_time=1.6); self.wait(1)
        z = VGroup(*[Text(s, font_size=40) for s in ("On compare le coût de trop et le coût de manquer.", "La moyenne n'est pas toujours la bonne réponse.", "Il est normal de manquer un jour sur quatre.")]).arrange(DOWN, buff=.6, aligned_edge=LEFT).shift(DOWN * .6)
        for m in z: self.play(FadeIn(m, run_time=.6)); self.wait(1.2)
        self.play(FadeIn(Text("OPTIM. Gestion des stocks, chapitre 7. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.5))); self.wait(2.4)
