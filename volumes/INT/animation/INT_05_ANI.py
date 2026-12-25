"""Mille journées au hasard (chapitre 5).   manim -qh --fps 30 INT_05_ANI.py Hasard
Données fictives du chapitre : demande de fromage de 2, 6 ou 10 caisses, plans (28, 6) et (36, 2)."""
import random, sys
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_05 import DEM, gain
FOND, TEXTE, GRIS, DOM, OPT, ROUGE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2D21B", "#F2A08F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
nb = lambda v: f"{v:,.0f}".replace(",", "\u00a0")
r = random.Random(5); JOURS = [r.choice(DEM) for _ in range(1000)]
A = [gain(28, 6, d) for d in JOURS]; MOY = [sum(A[:n]) / n for n in range(1, 1001)]
class Hasard(Scene):
    def dire(self, s, t=2.4):
        """Une phrase en bas de l'écran, remplacée par la suivante."""
        n = Text(s, font_size=32).to_edge(DOWN, buff=.35)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def vider(self):
        for m in self.mobjects: m.clear_updaters()
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None
    def construct(self):
        a = Text("Peut-on se fier à la moyenne ?", font_size=50, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.3); self.dire("On fabrique le fromage avant de connaître la demande.", 2.2); self.play(FadeOut(a, self.ph)); self.ph = None
        # 1. la demande
        ti = Text("Demande de fromage, en caisses", font_size=34, weight=SEMIBOLD).move_to([0, 3.2, 0]); self.play(FadeIn(ti), run_time=.4)
        for k, d in enumerate(DEM):
            g = VGroup(*[Rectangle(width=1.5, height=.27, stroke_width=0, fill_color=DOM, fill_opacity=.85).move_to([-3.5 + 3.5 * k, -1.4 + .34 * i, 0]) for i in range(d)]); self.play(FadeIn(g, shift=UP * .2), FadeIn(Text(str(d), font_size=40, weight=SEMIBOLD).move_to([-3.5 + 3.5 * k, -2, 0])), run_time=.5)
        self.dire("Les trois cas sont aussi fréquents. La moyenne est 6.", 2.6); self.vider()
        # 2. les plans, puis douze journées
        pa = Text("Plan A : 6 caisses de fromage", font_size=32, weight=SEMIBOLD, color=ROUGE).move_to([-6.2, 3.1, 0], aligned_edge=LEFT); pb = Text("Plan B : 2 caisses de fromage", font_size=32, weight=SEMIBOLD, color=DOM).move_to([-6.2, .3, 0], aligned_edge=LEFT); self.play(FadeIn(pa, pb), run_time=.5); self.dire("Le reste de la journée sert au yaourt.", 1.8); self.dire("Voici douze journées au hasard, et le gain de chaque plan.", .3)
        H = lambda v: v * .000115; B = VGroup()
        for k, d in enumerate(JOURS[:12]):
            x = -5.7 + k * 1.03; n = Text(str(d), font_size=26, color=GRIS).move_to([x, -2.75, 0]); m = VGroup(n)
            for v, y0, c in ((A[k], .95, ROUGE), (12400, -1.95, DOM)): m.add(Rectangle(width=.8, height=H(v), stroke_width=0, fill_color=c, fill_opacity=.85 if v > 11000 else .45).move_to([x, y0 + H(v) / 2, 0]), Text(nb(v), font_size=18).move_to([x, y0 + H(v) + .16, 0]))
            B.add(m); self.play(FadeIn(m), run_time=.32)
        self.play(FadeIn(Text("demande", font_size=22, color=GRIS).move_to([-6.1, -2.28, 0], aligned_edge=LEFT)), run_time=.2); self.dire("Le plan A gagne souvent un peu, et perd parfois beaucoup.", 2.8); self.vider()
        # 3. mille journées
        X = lambda n: -5 + n * .0102; Y = lambda g: -2.2 + (g - 11000) * .0019; ax = VGroup(Line([X(0), Y(11000), 0], [X(1030), Y(11000), 0], stroke_width=2), Line([X(0), Y(11000), 0], [X(0), Y(13500), 0], stroke_width=2), *[Text(nb(v), font_size=22, color=GRIS).move_to([X(0) - .65, Y(v), 0]) for v in (11000, 12000, 13000)], *[Text(nb(v), font_size=22, color=GRIS).move_to([X(v), Y(11000) - .28, 0]) for v in (0, 500, 1000)], Text("gain moyen depuis le début, en dinars", font_size=26).move_to([X(0) + .2, Y(13500) + .25, 0], aligned_edge=LEFT)); self.play(FadeIn(ax), run_time=.6)
        T = ValueTracker(1); lim = lambda v: min(max(v, 11000), 13450)
        def courbe():
            n = max(2, int(T.get_value())); p = max(1, n // 400); q = list(range(1, n + 1, p)); q += [n] if q[-1] != n else []; return VMobject(stroke_color=ROUGE, stroke_width=4).set_points_as_corners([[X(i), Y(lim(MOY[i - 1])), 0] for i in q])
        ca = always_redraw(courbe); cb = always_redraw(lambda: Line([X(0), Y(12400), 0], [X(max(2, T.get_value())), Y(12400), 0], color=DOM, stroke_width=5)); j = always_redraw(lambda: Text(f"jour {nb(int(T.get_value()))}", font_size=32, weight=SEMIBOLD).move_to([5, 3.2, 0])); self.add(ca, cb, j)
        self.dire("Au début, le hasard cache la différence.", .2); self.play(T.animate.set_value(60), run_time=4, rate_func=linear); self.dire("Puis les deux moyennes se séparent.", .2); self.play(T.animate.set_value(1000), run_time=6, rate_func=rate_functions.ease_in_quad)
        self.play(FadeIn(Text("plan B : 12\u00a0400", font_size=30, color=DOM, weight=SEMIBOLD).move_to([X(820), Y(12400) + .32, 0])), FadeIn(Text("plan A : vers 12\u00a0133", font_size=30, color=ROUGE, weight=SEMIBOLD).move_to([X(780), Y(12133) - .55, 0])), run_time=.5); self.dire("Le comptable annonçait 13\u00a0200 dinars avec le plan A.", 2.8); self.vider()
        # 4. synthèse
        z = VGroup(*[Text(s, font_size=40) for s in ("Un calcul fait avec la moyenne promet trop.", "Un bon jour ne compense pas toujours un mauvais.", "Il faut essayer le plan dans plusieurs cas.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for m in z: self.play(FadeIn(m, run_time=.6)); self.wait(1.2)
        self.play(FadeIn(Text("OPTIM. Introduction à la recherche opérationnelle, chapitre 5. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
