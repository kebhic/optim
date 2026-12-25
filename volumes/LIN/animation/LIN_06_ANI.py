"""Deux questions, un seul nombre (chapitre 6).   manim -qh --fps 30 LIN_06_ANI.py Offre
Données fictives du chapitre : les plans de la conserverie, les offres de l'acheteur, puis le prix d'une tonne de tomates."""
import sys
from pathlib import Path
import numpy as np
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_01 import gain
from figures_06 import accepte, cout, valeur
FOND, TEXTE, GRIS, DOM, OPT, ROUGE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2D21B", "#F2A08F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
PL = [((40, 0, 0), "40 lots de jus"), ((0, 0, 35), "35 lots de sauce"), ((10, 0, 30), "10 de jus et 30 de sauce")]; OF = [(0, 4, 0), (6, 0, 0), (2, 2, 0)]
assert [gain(p) for p, _ in PL] == [160, 210, 220] and all(map(accepte, OF)) and [cout(y) for y in OF] == [280, 240, 220] and not accepte((0, 3, 0))
X = lambda v: -5.6 + (v - 150) * 11.2 / 140
class Offre(Scene):
    def dire(self, s, t=2.2):
        n = Text(s, font_size=32).to_edge(DOWN, buff=.35)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def construct(self):
        a = Text("Combien valent les ressources ?", font_size=46, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.4); self.dire("Un acheteur veut toutes les ressources d'une usine.", 2.2); self.play(FadeOut(a, self.ph)); self.ph = None
        ax = Line([X(150), 0, 0], [X(290), 0, 0], color=GRIS, stroke_width=3); gr = VGroup(*[VGroup(Line([X(v), -.08, 0], [X(v), .08, 0], color=GRIS, stroke_width=2), Text(str(v), font_size=22, color=GRIS).move_to([X(v), -.4, 0])) for v in range(160, 281, 20)])
        g, d = Text("l'usine : ses plans", font_size=28, color=DOM).move_to([X(178), 2.5, 0]), Text("l'acheteur : ses offres", font_size=28, color=ROUGE).move_to([X(262), 2.5, 0]); self.play(Create(ax), FadeIn(gr, g), run_time=1)
        p = Dot([X(160), 0, 0], radius=.14, color=DOM); e = Text(PL[0][1], font_size=25).move_to([X(178), 1.7, 0]); self.play(FadeIn(p, scale=2), FadeIn(e), run_time=.6); self.dire("Avec du jus seul, l'usine gagne 160.", 1.9)
        for (x, n), s in zip(PL[1:], ("Avec de la sauce seule, elle gagne 210.", "Avec les deux, elle gagne 220. Peut-elle faire mieux ?")):
            m = Text(n, font_size=25).move_to([X(178), 1.7, 0]); self.play(p.animate.move_to([X(gain(x)), 0, 0]), FadeOut(e), FadeIn(m), run_time=1.1); e = m; self.dire(s, 2.1)
        nom = lambda y: VGroup(Text(f"une tonne de tomates : {y[0]}", font_size=25), Text(f"une heure de cuisson : {y[1]}", font_size=25)).arrange(DOWN, buff=.15, aligned_edge=LEFT).move_to([X(262), 1.55, 0])
        q = Dot([X(280), 0, 0], radius=.14, color=ROUGE); f = nom(OF[0]); self.play(FadeIn(d), FadeIn(q, scale=2), FadeIn(f), run_time=.7); self.dire("L'acheteur fait une offre. Elle est acceptée, mais il paie 280.", 2.6)
        for y, s in zip(OF[1:], ("Avec d'autres prix, il paie 240. L'usine accepte encore.", "Avec 2 et 2, il paie 220. Il ne peut pas descendre plus bas.")):
            m = nom(y); self.play(q.animate.move_to([X(cout(y)), 0, 0]), FadeOut(f), FadeIn(m), run_time=1.1); f = m; self.dire(s, 2.4)
        o = Dot([X(220), 0, 0], radius=.2, color=OPT); v = Text("220", font_size=48, weight=SEMIBOLD, color=OPT).move_to([X(220), -1.25, 0]); self.play(FadeIn(o, scale=2), FadeIn(v), run_time=.7); self.dire("Les deux côtés se touchent. C'est la dualité.", 2.6); self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None
        U = lambda t, w: np.array([-5 + t * .108, -2.35 + w * .0158, 0]); C = [(0, 0), (35, 210), (70, 280), (90, 280)]; assert all(valeur((t, 70, 80)) == w for t, w in C)
        rep = VGroup(Line(U(0, 0), U(92, 0), color=GRIS, stroke_width=3), Line(U(0, 0), U(0, 300), color=GRIS, stroke_width=3), Text("tonnes de tomates", font_size=24, color=GRIS).move_to(U(92, 20), aligned_edge=RIGHT), Text("gain", font_size=24, color=GRIS).next_to(U(0, 300), RIGHT, buff=.2), *[Text(str(t), font_size=22, color=GRIS).move_to(U(t, -18)) for t in (0, 35, 70)]); self.play(FadeIn(rep), run_time=.7)
        for k, (n, s) in enumerate((("6 par tonne", "Au début, une tonne de tomates vaut 6."), ("2 par tonne", "Ensuite, il faut partager avec la cuisson. Elle vaut 2."), ("0 par tonne", "Enfin, la cuisson manque. Une tonne de plus ne vaut rien."))):
            u, w = U(*C[k]), U(*C[k + 1]); self.play(Create(Line(u, w, color=DOM, stroke_width=7)), FadeIn(Text(n, font_size=30, weight=SEMIBOLD).move_to((u + w) / 2 + np.array(([.4, -.35, 0], [-.3, .5, 0], [-.5, .4, 0])[k]), aligned_edge=(LEFT, RIGHT, LEFT)[k])), run_time=1); self.dire(s, 2.2)
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(s, font_size=36) for s in ("Le meilleur plan et la meilleure offre sont égaux.", "Le prix fictif dit ce que vaut une tonne de plus.", "Il change avec la quantité.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for m in z: self.play(FadeIn(m, run_time=.6)); self.wait(1.3)
        self.play(FadeIn(Text("OPTIM. Programmation linéaire, chapitre 6. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
