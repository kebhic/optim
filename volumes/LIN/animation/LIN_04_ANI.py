"""Commencer par un plan interdit (chapitre 4).   manim -qh --fps 30 LIN_04_ANI.py Manque
Données fictives du chapitre : la conserverie et ses deux contrats, phase 1 puis phase 2."""
import sys
from pathlib import Path
import numpy as np
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_01 import A, B, G
from figures_04 import deux_phases, lire, CONTRATS
FOND, TEXTE, GRIS, DOM, OPT, ROUGE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2D21B", "#F2A08F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
_, L, _ = deux_phases([(a, "<", b) for a, b in zip(A, B)] + CONTRATS, G); X = [tuple(map(int, lire(e))) for e in L]; assert X == [(0, 0, 0), (0, 5, 0), (10, 5, 0), (10, 5, 20)]
D = [(max(0, 5 - x[1]), max(0, 15 - x[0] - x[1])) for x in X]; GAIN = [int(-e[1][-1][-1]) for e in L]; assert D == [(5, 15), (0, 10), (0, 0), (0, 0)] and GAIN == [0, 45, 85, 205]
O, J, C, S, M, K = (0, 0, 0), (40, 0, 0), (0, 20, 0), (0, 0, 35), (10, 0, 30), (0, 10, 20); F = .0161
def P(p): return np.array([-3.4 - 4.3 * F * p[0] + 12.2 * F * p[1], -.5 - 2.5 * F * p[0] - 2.0 * F * p[1] + 6.1 * F * p[2], 0])
class Manque(Scene):
    def dire(self, s, t=2.2):
        n = Text(s, font_size=32).to_edge(DOWN, buff=.35)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def bilan(self, k):
        """À droite : ce qui manque aux deux contrats, puis le gain."""
        g = VGroup()
        for i, (n, d) in enumerate((("5 lots de concentré", 5), ("15 lots de jus et de concentré", 15))):
            y = 1.75 - 1.35 * i; m = D[k][i]; g.add(Text(n, font_size=25, color=GRIS).move_to([1.6, y, 0], aligned_edge=LEFT)); u = 4.4 / 15
            g.add(Rectangle(width=d * u, height=.36, stroke_width=2, stroke_color=GRIS).move_to([1.6, y - .48, 0], aligned_edge=LEFT))
            if d > m: g.add(Rectangle(width=(d - m) * u, height=.36, stroke_width=0, fill_color=DOM, fill_opacity=.85).move_to([1.6, y - .48, 0], aligned_edge=LEFT))
            if m: g.add(Rectangle(width=m * u, height=.36, stroke_width=0, fill_color=ROUGE, fill_opacity=.75).move_to([1.6 + (d - m) * u, y - .48, 0], aligned_edge=LEFT))
        m = sum(D[k]); g.add(VGroup(Text("lots manquants", font_size=26, color=GRIS), Text(str(m), font_size=44, weight=SEMIBOLD, color=ROUGE if m else DOM)).arrange(RIGHT, buff=.3).move_to([1.6, -1.05, 0], aligned_edge=LEFT))
        if not m: g.add(VGroup(Text("gain", font_size=26, color=GRIS), Text(str(GAIN[k]), font_size=44, weight=SEMIBOLD, color=OPT if k == 3 else TEXTE)).arrange(RIGHT, buff=.3).move_to([1.6, -1.85, 0], aligned_edge=LEFT))
        if getattr(self, "g", None): self.play(FadeOut(self.g), FadeIn(g), run_time=.6)
        else: self.play(FadeIn(g), run_time=.6)
        self.g = g
    def construct(self):
        a = Text("Où commencer quand zéro est interdit ?", font_size=46, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.4); self.dire("Une usine doit remplir deux contrats.", 2); self.play(FadeOut(a, self.ph)); self.ph = None
        f = VGroup(*[Polygon(*map(P, q), stroke_color=GRIS, stroke_width=2, fill_color=GRIS, fill_opacity=.12) for q in ((J, C, K, M), (S, M, K))], *[DashedLine(P(O), P(q), color=GRIS, stroke_width=2) for q in (J, C, S)])
        no = VGroup(Text("jus", font_size=24, color=GRIS).next_to(P(J), DOWN, buff=.1), Text("concentré", font_size=24, color=GRIS).next_to(P(C), DOWN, buff=.15), Text("sauce", font_size=24, color=GRIS).next_to(P(S), UP, buff=.1))
        v = {k: P(k) for k in ((0, 15, 0), (0, 15, 10), (0, 20, 0), (10, 5, 0), (10, 5, 20), (30, 5, 0))}; pol = lambda *q: Polygon(*[v[k] for k in q], stroke_color=DOM, stroke_width=4, fill_color=DOM, fill_opacity=.25); n = VGroup(pol((30, 5, 0), (0, 20, 0), (0, 15, 10), (10, 5, 20)), pol((10, 5, 0), (0, 15, 0), (0, 15, 10), (10, 5, 20)), pol((10, 5, 0), (30, 5, 0), (10, 5, 20)))
        self.play(FadeIn(f, no), run_time=1); self.dire("Voici tous les plans possibles, avant les contrats.", 2); self.play(FadeIn(n), run_time=1); self.dire("Les contrats ne gardent que la partie verte.", 2.2)
        b = Dot(P(O), radius=.13, color=ROUGE); self.play(FadeIn(b, scale=2), run_time=.6); self.bilan(0); self.dire("On part quand même de zéro. Il manque 20 lots.", 2.6)
        self.dire("Phase 1 : on réduit ce manque. Le gain attendra.", 2.4)
        T = ("Le concentré aide les deux contrats. Il manque encore 10 lots.", "Le jus finit le travail. C'est un vrai plan.", "La sauce entre. Le gain monte à 205.")
        for k in range(3):
            if k == 2: self.dire("Phase 2 : on reprend le gain, avec le simplexe ordinaire.", 2.4)
            tr = Line(P(X[k]), P(X[k + 1]), color=ROUGE if k < 2 else TEXTE, stroke_width=7); self.play(Create(tr), b.animate.move_to(P(X[k + 1])).set_color(ROUGE if k == 0 else TEXTE if k == 1 else OPT), run_time=1.5); self.bring_to_front(b); self.bilan(k + 1); self.dire(T[k], 2.6)
        self.dire("Sans contrats, l'usine gagnait 220. Les contrats coûtent 15.", 2.8); self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(s, font_size=38) for s in ("On mesure ce qui manque.", "On le réduit jusqu'à zéro.", "Ensuite seulement, on cherche le meilleur plan.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for m in z: self.play(FadeIn(m, run_time=.6)); self.wait(1.2)
        self.play(FadeIn(Text("OPTIM. Programmation linéaire, chapitre 4. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
