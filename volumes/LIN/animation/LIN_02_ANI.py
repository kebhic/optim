"""Marcher vers un sommet (chapitre 2).   manim -qh --fps 30 LIN_02_ANI.py Sommets
Données fictives du chapitre : le solide des plans de la conserverie et ses six sommets."""
import sys
from pathlib import Path
import numpy as np
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_01 import gain
from figures_02 import sommets
FOND, TEXTE, GRIS, DOM, OPT, ROUGE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2D21B", "#F2A08F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
O, J, C, S, M, K = (0, 0, 0), (40, 0, 0), (0, 20, 0), (0, 0, 35), (10, 0, 30), (0, 10, 20)
assert set(sommets()) == {O, J, C, S, M, K} and [gain(p) for p in ((10, 5, 20), (5, 5, 25), M)] == [205, 215, 220]
P = lambda p: np.array([p[0] * .085, p[1] * .17, p[2] * .105]) - np.array([1.05, 1.1, 1.55])
ARETES = ((O, J), (O, C), (O, S), (J, C), (J, M), (C, K), (S, M), (S, K), (M, K))
class Sommets(ThreeDScene):
    def fixe(self, *m): self.add_fixed_in_frame_mobjects(*m); [self.remove(x) for x in m]
    def dire(self, s, t=2.2):
        n = Text(s, font_size=32).to_edge(DOWN, buff=.35); self.fixe(n)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def montre(self, s, v, c=TEXTE):
        n = VGroup(Text(s, font_size=26, color=GRIS), Text(str(v), font_size=52, weight=SEMIBOLD, color=c)).arrange(DOWN, buff=.15).move_to([5.3, 2.7, 0]); self.fixe(n)
        if getattr(self, "g", None): self.play(FadeOut(self.g), FadeIn(n), run_time=.45)
        else: self.play(FadeIn(n), run_time=.45)
        self.g = n
    def construct(self):
        self.set_camera_orientation(phi=68 * DEGREES, theta=12 * DEGREES)
        a = Text("Où chercher le meilleur plan ?", font_size=48, weight=SEMIBOLD).shift(UP * .6); self.fixe(a); self.play(Write(a), run_time=1.3); self.dire("Une usine fabrique trois produits. Un plan est un point de l'espace.", 2.4); self.play(FadeOut(a, self.ph)); self.ph = None
        # 1. le solide
        axes = VGroup(*[Line(P(O), P(q), color=GRIS, stroke_width=3) for q in ((50, 0, 0), (0, 26, 0), (0, 0, 43))]); no = [Text(s, font_size=28, color=GRIS) for s in ("jus", "concentré", "sauce")]
        for n, q in zip(no, ((55, 0, 0), (0, 29, 0), (0, 0, 46))): n.move_to(P(q)); self.add_fixed_orientation_mobjects(n); self.remove(n)
        F = VGroup(*[Polygon(*map(P, f), stroke_width=0, fill_color=DOM, fill_opacity=o) for f, o in (((J, C, K, M), .3), ((S, M, K), .5), ((O, J, M, S), .16), ((O, C, K, S), .16), ((O, J, C), .16))]); E = VGroup(*[Line(P(u), P(v), color=DOM, stroke_width=5) for u, v in ARETES])
        self.play(Create(axes), *[FadeIn(n) for n in no], run_time=1); self.play(FadeIn(F), Create(E), run_time=1.6); self.begin_ambient_camera_rotation(rate=.075); self.dire("Les limites de l'usine découpent un solide.", 3.4)
        B = {p: Dot(point=P(p), radius=.09, color=TEXTE) for p in (O, J, C, S, K, M)}
        for d in B.values(): self.add_fixed_orientation_mobjects(d); self.remove(d)
        self.play(LaggedStart(*[FadeIn(d, scale=2) for d in B.values()], lag_ratio=.18), run_time=1.5); self.dire("Il a six coins : ce sont ses sommets.", 2.6); self.stop_ambient_camera_rotation(); self.move_camera(phi=66 * DEGREES, theta=32 * DEGREES, run_time=1.4)
        # 2. la marche
        b = Dot(point=P((10, 5, 20)), radius=.14, color=ROUGE); self.add_fixed_orientation_mobjects(b); self.remove(b); self.dire("Prenons un plan sur une face. Il rapporte 205.", .2); self.play(FadeIn(b, scale=2), run_time=.5); self.montre("gain", 205, ROUGE); self.wait(1.2)
        self.dire("On peut bouger dans les deux sens. On choisit celui où l'on gagne.", 1.6)
        for k, (p, q, s) in enumerate((((10, 5, 20), (5, 5, 25), "La cuisson est épuisée : on arrive sur une arête."), ((5, 5, 25), M, "On suit l'arête, jusqu'au sommet."))):
            tr = Line(P(p), P(q), color=TEXTE, stroke_width=7); self.play(Create(tr), b.animate.move_to(P(q)), run_time=1.5); self.montre("gain", gain(q), OPT if k else ROUGE); self.dire(s, 2)
        # 3. tous les sommets
        self.play(b.animate.set_color(OPT).scale(1.3), run_time=.4); self.dire("De chaque plan, on peut marcher ainsi vers un sommet.", 2.2); V = VGroup(*[Text(str(gain(p)), font_size=30, weight=SEMIBOLD, color=OPT if p == M else TEXTE) for p in B])
        for t, p in zip(V, B): t.move_to(P(p) + (P(p) - P((8, 5, 12))) * .22 + (np.array([-.2, .3, .25]) if p == O else np.array([0, 0, .1]))); self.add_fixed_orientation_mobjects(t); self.remove(t)
        self.play(FadeOut(self.g, axes), *[FadeOut(n) for n in no], LaggedStart(*[FadeIn(t) for t in V], lag_ratio=.15), run_time=1.6); self.dire("Il suffit donc de comparer six nombres.", 2.8)
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None
        # 4. synthèse
        z = VGroup(*[Text(s, font_size=38) for s in ("Un sommet n'est au milieu de rien.", "De chaque plan, on marche vers un sommet aussi bon.", "Le meilleur sommet est donc un meilleur plan.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for m in z: self.fixe(m); self.play(FadeIn(m, run_time=.6)); self.wait(1.2)
        f = Text("OPTIM. Programmation linéaire, chapitre 2. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4); self.fixe(f); self.play(FadeIn(f)); self.wait(2.2)
