"""Jusqu'où le plan tient (chapitre 7).   manim -qh --fps 30 LIN_07_ANI.py Bornes
Données fictives du chapitre : le gain du jus change, puis la quantité de tomates."""
import sys
from fractions import Fraction as Fr
from pathlib import Path
import numpy as np
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_01 import A, B
from figures_05 import revise
FOND, TEXTE, GRIS, DOM, OPT, ROUGE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2D21B", "#F2A08F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
def meilleur(g, t):
    """Plan (jus, sauce), gain total et prix des tomates, en calcul exact arrondi au dixième."""
    e = revise(A, (Fr(round(t * 10), 10), 70, 80), (Fr(round(g * 10), 10), 9, 6))[-1]; x = [0] * 6
    for j, v in zip(e[0], e[2]): x[j] = v
    if x[1]: assert x[1] * 9 + x[2] * 6 == 210 and t == 40; x[1], x[2] = 0, 35  # à égalité, on montre la sauce seule
    return float(x[0]), float(x[2]), float(sum(u * v for u, v in zip((Fr(round(g * 10), 10), 9, 6), x))), float(e[3][0])
f_ = lambda v: f"{v:.1f}".rstrip("0").rstrip(".").replace(".", ",")
class Bornes(Scene):
    def dire(self, s, t=2.2):
        n = Text(s, font_size=32).to_edge(DOWN, buff=.35)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def panneau(self, v, titre, v0, v1, bornes, tomates):
        """À gauche, la valeur qui change et son intervalle ; à droite, le plan, le gain et le prix."""
        X = lambda q: -6 + 5.2 * (q - v0) / (v1 - v0); y0 = .55
        fixe = VGroup(Text(titre, font_size=27, color=GRIS).move_to([-3.4, 2.5, 0]), Line([X(v0), y0, 0], [X(v1), y0, 0], color=GRIS, stroke_width=3), Line([X(bornes[0]), y0, 0], [X(bornes[1]), y0, 0], color=DOM, stroke_width=11), *[Text(f_(b), font_size=25, color=DOM).move_to([X(b), y0 - .42, 0]) for b in bornes], Text("jus", font_size=27).move_to([1.35, 1.5, 0], aligned_edge=RIGHT), Text("sauce", font_size=27).move_to([1.35, .6, 0], aligned_edge=RIGHT))
        def vif():
            q = v.get_value(); g, t = (4, q) if tomates else (q, 40); j, s, w, p = meilleur(g, t); dans = bornes[0] - 1e-6 <= q <= bornes[1] + 1e-6; c = OPT if dans else ROUGE
            o = VGroup(Dot([X(q), y0, 0], radius=.15, color=c), Text(f_(round(q, 1)), font_size=40, weight=SEMIBOLD, color=c).move_to([X(q), y0 + .75, 0]))
            for k, u in ((1.5, j), (.6, s)):
                if u > .05: o.add(Rectangle(width=u * .052, height=.42, stroke_width=0, fill_color=DOM, fill_opacity=.8).move_to([1.6, k, 0], aligned_edge=LEFT))
                o.add(Text(f_(round(u, 1)), font_size=27, weight=SEMIBOLD).move_to([1.75 + u * .052, k, 0], aligned_edge=LEFT))
            o.add(VGroup(Text("gain", font_size=26, color=GRIS), Text(f_(round(w, 1)), font_size=38, weight=SEMIBOLD)).arrange(RIGHT, buff=.25).move_to([.6, -.75, 0], aligned_edge=LEFT))
            if tomates: o.add(VGroup(Text("une tonne vaut", font_size=26, color=GRIS), Text(f_(p), font_size=38, weight=SEMIBOLD, color=c)).arrange(RIGHT, buff=.25).move_to([.6, -1.55, 0], aligned_edge=LEFT))
            return o
        return fixe, always_redraw(vif)
    def construct(self):
        a = Text("Jusqu'où ce plan est-il bon ?", font_size=46, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.4); self.dire("Un plan est calculé avec des estimations.", 2); self.play(FadeOut(a, self.ph)); self.ph = None
        v = ValueTracker(4); f, m = self.panneau(v, "gain d'un lot de jus", 1, 8, (3, 6), False); self.play(FadeIn(f), FadeIn(m), run_time=.8); self.dire("Le meilleur plan : 10 lots de jus et 30 lots de sauce.", 2.2)
        self.dire("Le gain du jus change. Le plan ne bouge pas.", .4); self.play(v.animate.set_value(5.9), run_time=2.6, rate_func=linear); self.wait(.8); self.play(v.animate.set_value(3.1), run_time=2.6, rate_func=linear); self.wait(.6)
        self.dire("Sous 3, le jus ne vaut plus la peine. On fait de la sauce.", .3); self.play(v.animate.set_value(2.5), run_time=1); self.wait(1.8)
        self.dire("Au-dessus de 6, on ne fait plus que du jus.", .3); self.play(v.animate.set_value(6.5), run_time=1.8); self.wait(1.8); m.clear_updaters(); self.play(FadeOut(f, m, self.ph), run_time=.6); self.ph = None
        v = ValueTracker(40); f, m = self.panneau(v, "tonnes de tomates", 25, 80, (35, 70), True); self.play(FadeIn(f), FadeIn(m), run_time=.8); self.dire("Avec les tomates, c'est le contraire.", 1.8)
        self.dire("Le plan bouge tout de suite. Mais une tonne vaut toujours 2.", .3); self.play(v.animate.set_value(65), run_time=3.2, rate_func=linear); self.wait(1); self.dire("Après 70 tonnes, une tonne de plus ne vaut plus rien.", .3); self.play(v.animate.set_value(75), run_time=1.6); self.wait(1.6)
        self.dire("Sous 35 tonnes, chaque tonne vaut 6.", .3); self.play(v.animate.set_value(31), run_time=2.4); self.wait(1.8); m.clear_updaters(); self.play(FadeOut(f, m, self.ph), run_time=.6); self.ph = None
        z = VGroup(*[Text(s, font_size=32) for s in ("Un gain change : le plan tient, jusqu'à une borne.", "Une ressource change : les prix tiennent, jusqu'à une borne.", "On vérifie d'abord les petites marges.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for q in z: self.play(FadeIn(q, run_time=.6)); self.wait(1.3)
        self.play(FadeIn(Text("OPTIM. Programmation linéaire, chapitre 7. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
