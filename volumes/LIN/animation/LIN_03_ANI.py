"""Le produit qui entre, puis qui sort (chapitre 3).   manim -qh --fps 30 LIN_03_ANI.py Simplexe
Données fictives du chapitre : les trois pas du simplexe sur la conserverie, avec les gains nets."""
import sys
from pathlib import Path
import numpy as np
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_01 import A, B, G
from figures_03 import simplexe, plan
FOND, TEXTE, GRIS, DOM, OPT, ROUGE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2D21B", "#F2A08F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
O, J, C, S, M, K = (0, 0, 0), (40, 0, 0), (0, 20, 0), (0, 0, 35), (10, 0, 30), (0, 10, 20)
L, FIN = simplexe(A, B, G); assert [plan(e, 3) for e in L] == [O, C, K, M] and [e[3] for e in L] == [0, 180, 210, 220]
NETS = [[float(v) for v in e[2][:3]] for e in L]; assert NETS == [[4, 9, 6], [-.5, 0, 1.5], [1, 0, 0], [0, -1, 0]]
def P(p, f=.0118): return np.array([-3.3 - 4.3 * f * p[0] + 12.2 * f * p[1], .05 - 2.5 * f * p[0] - 2.0 * f * p[1] + 6.1 * f * p[2], 0]) + np.array([-.1, -.55, 0])
ECH = 1.36; Pp = lambda p: P(p, .0118 * ECH)
f_ = lambda v: f"{v:g}".replace(".", ",").replace("-", "−")
class Simplexe(Scene):
    def dire(self, s, t=2.2):
        n = Text(s, font_size=32).to_edge(DOWN, buff=.35)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def nets(self, k):
        """Les gains nets des trois produits, à droite ; l'inconnue de base est marquée « dans le plan »."""
        g = VGroup(); base = L[k][0]
        for i, n in enumerate(("jus", "concentré", "sauce")):
            y = 1.75 - .95 * i; v = NETS[k][i]; dedans = i in base; m = v == max(NETS[k]) and v > 0
            g.add(Text(n, font_size=30).move_to([2.35, y, 0], aligned_edge=RIGHT), Text("dans le plan" if dedans else ("+" if v > 0 else "") + f_(v), font_size=26 if dedans else 34, weight=NORMAL if dedans else SEMIBOLD, color=GRIS if dedans else OPT if m else TEXTE).move_to([2.75, y, 0], aligned_edge=LEFT))
            if v > 0 and not dedans: g.add(Rectangle(width=.22 * v, height=.34, stroke_width=0, fill_color=OPT if m else DOM, fill_opacity=.8).move_to([4.0, y, 0], aligned_edge=LEFT))
        gain = VGroup(Text("gain total", font_size=26, color=GRIS), Text(f_(float(L[k][3])), font_size=50, weight=SEMIBOLD, color=OPT if k == 3 else TEXTE)).arrange(RIGHT, buff=.35, aligned_edge=DOWN).move_to([4.0, -1.35, 0]); g.add(gain)
        if getattr(self, "g", None): self.play(FadeOut(self.g), FadeIn(g), run_time=.6)
        else: self.play(FadeIn(g), run_time=.6)
        self.g = g
    def construct(self):
        a = Text("Quoi faire ensuite pour gagner plus ?", font_size=46, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.4); self.dire("Une usine est à l'arrêt. Elle peut fabriquer trois produits.", 2.2); self.play(FadeOut(a, self.ph)); self.ph = None
        F = VGroup(Polygon(*map(Pp, (J, C, K, M)), stroke_color=DOM, stroke_width=4, fill_color=DOM, fill_opacity=.28), Polygon(*map(Pp, (S, M, K)), stroke_color=DOM, stroke_width=4, fill_color=DOM, fill_opacity=.5)); D = VGroup(*[DashedLine(Pp(O), Pp(q), color=GRIS, stroke_width=2) for q in (J, C, S)])
        no = VGroup(Text("jus", font_size=24, color=GRIS).next_to(Pp(J), DOWN, buff=.12), Text("concentré", font_size=24, color=GRIS).next_to(Pp(C), DOWN, buff=.15), Text("sauce", font_size=24, color=GRIS).next_to(Pp(S), UP, buff=.12)); ti = Text("gain net d'un lot de plus", font_size=26, color=GRIS).move_to([3.4, 2.7, 0])
        self.play(FadeIn(F, D, no), run_time=1); b = Dot(Pp(O), radius=.13, color=OPT); self.play(FadeIn(b, scale=2), FadeIn(ti), run_time=.6); self.nets(0); self.dire("On part de zéro. Le concentré rapporte le plus : il entre.", 2.4)
        T = ("Les tomates sont épuisées. Le gain est de 180.", "La cuisson est épuisée. Le gain est de 210.", "Le concentré ressort. Le gain est de 220."); E = ("La sauce remplace un peu de concentré. Elle rapporte encore 1,5.", "Maintenant, c'est le jus qui rapporte encore. Il entre.", None)
        for k, (p, q) in enumerate(((O, C), (C, K), (K, M))):
            tr = Line(Pp(p), Pp(q), color=TEXTE, stroke_width=7); self.play(Create(tr), b.animate.move_to(Pp(q)), run_time=1.6); self.bring_to_front(b); self.nets(k + 1); self.dire(T[k], 2.2 if k < 2 else 2.6)
            if E[k]: self.dire(E[k], 2.6)
        self.dire("Plus aucun produit ne rapporte. C'est fini.", 2.6); self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(s, font_size=38) for s in ("On fait entrer ce qui rapporte.", "On fait sortir ce qui s'épuise le premier.", "On s'arrête quand plus rien ne rapporte.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for m in z: self.play(FadeIn(m, run_time=.6)); self.wait(1.2)
        self.play(FadeIn(Text("OPTIM. Programmation linéaire, chapitre 3. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
