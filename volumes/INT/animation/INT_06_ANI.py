"""Le piège de l'arrondi (chapitre 6).   manim -qh --fps 30 INT_06_ANI.py Arrondi
Données fictives du chapitre : x + y <= 6, 5x + 9y <= 36, gain 4x + 7y."""
import sys
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_06 import PLANS
FOND, TEXTE, GRIS, DOM, OPT, ROUGE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2D21B", "#F2A08F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
P = lambda x, y: np.array([-5.4 + 1.18 * x, -2.2 + 1.08 * y, 0])
nb = lambda v: f"{v:.1f}".replace(".", ",").replace(",0", "")
class Arrondi(Scene):
    def dire(self, s, t=2.4):
        """Une phrase en bas de l'écran, remplacée par la suivante."""
        n = Text(s, font_size=32).to_edge(DOWN, buff=.35)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def vider(self):
        for m in self.mobjects: m.clear_updaters()
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None
    def construct(self):
        a = Text("Peut-on acheter 4 camions et demi ?", font_size=48, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.4); self.dire("On a 6 places de parking et un budget.", 2.1); self.play(FadeOut(a, self.ph)); self.ph = None
        ax = VGroup(Line(P(0, 0), P(8, 0), stroke_width=3), Line(P(0, 0), P(0, 4.8), stroke_width=3), *[Text(str(k), font_size=24, color=GRIS).move_to(P(k, 0) + DOWN * .3) for k in range(8)], *[Text(str(k), font_size=24, color=GRIS).move_to(P(0, k) + LEFT * .32) for k in range(1, 5)], Text("petits camions", font_size=26).move_to(P(8.9, 0) + UP * .3), Text("grands camions", font_size=26).move_to(P(.35, 5) + RIGHT * .55))
        self.play(FadeIn(ax), run_time=.7); D = Polygon(P(0, 0), P(6, 0), P(4.5, 1.5), P(0, 4), stroke_color=DOM, stroke_width=3, fill_color=DOM, fill_opacity=.28); self.play(FadeIn(D), run_time=.7); self.dire("Voici les achats possibles, si l'on accepte des fractions.", 2.3)
        # 1. pousser la droite
        c = ValueTracker(8); l = always_redraw(lambda: Line(P(0, c.get_value() / 7), P(c.get_value() / 4, 0), color=TEXTE, stroke_width=6)); g = always_redraw(lambda: Text(f"gain {nb(c.get_value())}", font_size=46, weight=SEMIBOLD).move_to([4.6, 2.9, 0])); self.play(FadeIn(l, g), run_time=.4); self.dire("On pousse la droite de gain.", .2); self.play(c.animate.set_value(28.5), run_time=3.6, rate_func=linear)
        s = Circle(radius=.16, color=ROUGE, stroke_width=6).move_to(P(4.5, 1.5)); e = Text("4,5 petits et 1,5 grand", font_size=30, color=ROUGE, weight=SEMIBOLD).move_to(P(4.5, 1.5) + np.array([2.35, .4, 0])); self.play(FadeIn(s, e), run_time=.4); self.dire("Le calcul donne 28,5. Mais on ne coupe pas un camion.", 2.7)
        # 2. la grille
        G = VGroup(*[Dot(P(*p), radius=.09, color=TEXTE) for p in PLANS]); self.play(FadeOut(e), LaggedStart(*[FadeIn(d) for d in G], lag_ratio=.05), run_time=1.6); self.dire("On peut acheter seulement ces 20 points.", 2.2)
        V = [((4, 1), "23"), ((5, 1), "27"), ((4, 2), None), ((5, 2), None)]; M = VGroup()
        self.dire("Essayons les quatre points voisins.", .3)
        for p, v in V: m = VGroup(Circle(radius=.2, color=OPT if v == "27" else GRIS, stroke_width=4).move_to(P(*p)), Text(v, font_size=28, weight=SEMIBOLD).move_to(P(*p) + DOWN * .42)) if v else Cross(Square(.26).move_to(P(*p)), stroke_color=ROUGE, stroke_width=5); M.add(m); self.play(FadeIn(m), run_time=.45)
        self.dire("Deux sont impossibles. Le meilleur des autres donne 27.", 2.7)
        # 3. reculer
        self.play(FadeOut(M, s), run_time=.4); self.dire("Reculons la droite, jusqu'au premier point.", .3); self.play(c.animate.set_value(28), run_time=2.4, rate_func=linear); o = Dot(P(0, 4), radius=.17, color=OPT); t = Text("0 petit, 4 grands", font_size=32, color=OPT, weight=SEMIBOLD).move_to(P(0, 4) + np.array([2.1, .35, 0])); self.play(FadeIn(o, t), run_time=.4); self.dire("Il est loin de l'arrondi, et il donne 28.", 2.6)
        self.dire("Un gain entier, sous 28,5, ne dépasse pas 28. C'est le meilleur.", 3.2); self.vider()
        # 4. synthèse
        z = VGroup(*[Text(s, font_size=40) for s in ("On n'arrondit pas les petits nombres.", "Le calcul avec des fractions donne une limite.", "Cette limite peut prouver le meilleur plan.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for m in z: self.play(FadeIn(m, run_time=.6)); self.wait(1.2)
        self.play(FadeIn(Text("OPTIM. Introduction à la recherche opérationnelle, chapitre 6. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
