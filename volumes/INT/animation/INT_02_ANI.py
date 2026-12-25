"""Un nombre était faux (chapitre 2).   manim -qh --fps 30 INT_02_ANI.py Demarche
Données fictives du chapitre : 14 heures de travail, une caisse de fromage en 60, puis 70 minutes."""
import sys
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_02 import G, JOURS, NOUVEAUX
FOND, TEXTE, GRIS, DOM, OPT, ROUGE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2D21B", "#F2A08F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE); MathTex.set_default(color=TEXTE)
nb = lambda v: f"{v:,.0f}".replace(",", "\u00a0")
hm = lambda m: f"{int(m) // 60} h {int(m) % 60:02d}"
class Demarche(Scene):
    def dire(self, s, t=2.4):
        """Une phrase en bas de l'écran, remplacée par la suivante."""
        n = Text(s, font_size=32).to_edge(DOWN, buff=.4)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def vider(self):
        for m in self.mobjects: m.clear_updaters()
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None
    def journee(self, y0, x, y, b, fin):
        """Une barre de travail qui se remplit jusqu'à la fin de la journée."""
        u = 10 / 920; x0 = -5.6; T = ValueTracker(0)
        def barre():
            g = VGroup(); v = T.get_value()
            for a, z, c in ((0, min(v, 15 * x), DOM), (15 * x, min(max(v, 15 * x), 840), GRIS), (840, max(v, 840), ROUGE)):
                if z - a > .5: g.add(Rectangle(width=(z - a) * u, height=.9, stroke_width=0, fill_color=c, fill_opacity=.9).move_to([x0 + (a + z) / 2 * u, y0, 0]))
            return g
        c = Rectangle(width=840 * u, height=.96, color=TEXTE, stroke_width=3).move_to([x0 + 420 * u, y0, 0]); h = always_redraw(lambda: Text(hm(T.get_value()), font_size=34, weight=SEMIBOLD, color=ROUGE if T.get_value() > 840.5 else TEXTE).move_to([x0 + 840 * u, y0 + 1, 0], aligned_edge=RIGHT))
        return VGroup(c), always_redraw(barre), h, T, 15 * x + b * y
    def construct(self):
        # 1. le plan échoue
        a = Text("Le plan a échoué", font_size=54, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.4); self.dire("Le calcul était juste. Alors, que s'est-il passé ?", 2.2); self.play(FadeOut(a, self.ph)); self.ph = None
        ti = Text("lundi : 24 yaourt, 8 fromage", font_size=34, weight=SEMIBOLD).move_to([-5.6, 2.9, 0], aligned_edge=LEFT); c, b, h, T, D = self.journee(.6, 24, 8, 70, 920); le = VGroup(Text("yaourt", font_size=28, color=DOM), Text("fromage", font_size=28, color=GRIS)).arrange(RIGHT, buff=.8).move_to([-5.6, -.7, 0], aligned_edge=LEFT)
        self.play(FadeIn(ti, c, le), run_time=.7); self.add(b, c, h); self.dire("Les ouvriers ont 14 heures de travail.", .3); self.play(T.animate.set_value(840), run_time=3.4, rate_func=linear); self.dire("À 14 heures, ce n'est pas fini.", .3); self.play(T.animate.set_value(D), run_time=1.6, rate_func=linear); self.dire("Il manque 1 heure et 20 minutes.", 2.2); self.vider()
        # 2. mesurer
        ti = Text("Minutes pour une caisse de fromage", font_size=34, weight=SEMIBOLD).move_to([0, 3.2, 0]); X = lambda m: -5 + (m - 55) * .5; y0 = -.6; ax = VGroup(Line([X(54), y0, 0], [X(76), y0, 0], stroke_width=2), *[Text(str(v), font_size=24, color=GRIS).move_to([X(v), y0 - .35, 0]) for v in (55, 60, 65, 70, 75)]); cr = VGroup(DashedLine([X(60), y0, 0], [X(60), 1.8, 0], color=ROUGE, stroke_width=4), Text("on croyait 60", font_size=28, color=ROUGE).move_to([X(60), 2.15, 0]))
        self.play(FadeIn(ti, ax), run_time=.6); self.play(FadeIn(cr), run_time=.5); self.dire("On relit quatre journées de travail.", .6)
        P = sorted((m - 15 * x) / y for x, y, m in JOURS); pts = VGroup(*[Dot([X(p), y0 + .25 + .3 * (k % 2), 0], radius=.12, color=DOM) for k, p in enumerate(P)])
        for p in pts: self.play(FadeIn(p, shift=DOWN * .6), run_time=.45)
        r = VGroup(DashedLine([X(70), y0, 0], [X(70), 1.8, 0], color=OPT, stroke_width=4), Text("en réalité 70", font_size=28, color=OPT, weight=SEMIBOLD).move_to([X(70), 2.15, 0])); self.play(FadeIn(r), run_time=.5); self.dire("Une caisse de fromage demande 70 minutes, et non 60.", 2.8); self.vider()
        # 3. vérifier avec des journées nouvelles
        ti = Text("Deux journées nouvelles, en minutes", font_size=34, weight=SEMIBOLD).move_to([0, 3.2, 0]); self.play(FadeIn(ti), run_time=.4); col = (-3.6, 0, 3.6)
        L = VGroup(*[Text(s, font_size=30, color=co).move_to([x, 2, 0]) for s, x, co in zip(("observé", "avec 60", "avec 70"), col, (TEXTE, ROUGE, DOM))]); self.play(FadeIn(L), run_time=.4)
        for k, (x, y, m) in enumerate(NOUVEAUX):
            R = [Text(str(v), font_size=46, weight=SEMIBOLD, color=co).move_to([p, .8 - 1.3 * k, 0]) for v, p, co in zip((m, 15 * x + 60 * y, 15 * x + 70 * y), col, (TEXTE, ROUGE, DOM))]
            for q in R: self.play(FadeIn(q), run_time=.4)
        self.dire("Le modèle corrigé se trompe de 5 minutes au plus.", 2.8); self.vider()
        # 4. le nouveau plan
        ti = Text("mardi : 28 yaourt, 6 fromage", font_size=34, weight=SEMIBOLD).move_to([-5.6, 2.9, 0], aligned_edge=LEFT); c, b, h, T, D = self.journee(.6, 28, 6, 70, 840); self.play(FadeIn(ti, c), run_time=.6); self.add(b, c, h); self.dire("On refait le calcul, et on change de plan.", .3); self.play(T.animate.set_value(D), run_time=3, rate_func=linear); self.play(c.animate.set_color(OPT), run_time=.4); self.play(FadeIn(Text("13\u00a0200 DA", font_size=44, color=OPT, weight=SEMIBOLD).move_to([-5.6, -.8, 0], aligned_edge=LEFT)), run_time=.4); self.dire("Les 14 heures suffisent, avec le meilleur gain possible.", 2.8); self.vider()
        # 5. la machine
        X = lambda v: -5 + (v - 40) * .2; Y = lambda g: -2 + (g - 12000) * .00108; ax = VGroup(Line([X(40), Y(12000), 0], [X(91), Y(12000), 0], stroke_width=2), Line([X(40), Y(12000), 0], [X(40), Y(16300), 0], stroke_width=2), *[Text(str(v), font_size=22, color=GRIS).move_to([X(v), Y(12000) - .28, 0]) for v in (50, 60, 70, 80, 90)], *[Text(nb(v), font_size=22, color=GRIS).move_to([X(40) - .65, Y(v), 0]) for v in (13000, 14000, 15000, 16000)], Text("minutes par caisse de fromage", font_size=24, color=GRIS).move_to([X(90), Y(12000) - .7, 0], aligned_edge=RIGHT), Text("meilleur gain, en dinars", font_size=24, color=GRIS).move_to([X(40) + .2, Y(16500) + .1, 0], aligned_edge=LEFT))
        cu = VMobject(stroke_color=DOM, stroke_width=5).set_points_as_corners([[X(42 + k / 2), Y(G(42 + k / 2)), 0] for k in range(97)]); self.play(FadeIn(ax), run_time=.6); self.play(Create(cu), run_time=1.6); v = ValueTracker(70); d = always_redraw(lambda: Dot([X(v.get_value()), Y(G(v.get_value())), 0], radius=.12, color=OPT)); e = always_redraw(lambda: Text(f"{nb(round(G(v.get_value())))} DA", font_size=32, color=OPT, weight=SEMIBOLD).move_to([X(v.get_value()) + .25, Y(G(v.get_value())) + .4, 0], aligned_edge=LEFT)); self.play(FadeIn(d, e), run_time=.4)
        self.dire("Une machine ramène ce temps à 50 minutes.", .4); self.play(v.animate.set_value(50), run_time=2.6); self.dire("Elle rapporte 1\u00a0200 dinars par jour. C'est son prix maximal.", 2.8); self.vider()
        # 6. synthèse
        z = VGroup(*[Text(s, font_size=40) for s in ("Écouter avant de calculer.", "Vérifier avec des données nouvelles.", "Mesurer avec soin ce qui change la décision.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for m in z: self.play(FadeIn(m, run_time=.6)); self.wait(1.2)
        self.play(FadeIn(Text("OPTIM. Introduction à la recherche opérationnelle, chapitre 2. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.4)
