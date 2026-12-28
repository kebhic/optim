"""Une parabole qui guide (chapitre 3).   manim -qh --fps 30 NLN_03_ANI.py Parabole
Données fictives du chapitre."""
import sys
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from niveaux import f, newton, niveaux, np
FOND, TEXTE, GRIS, DOM, ROUGE, JAUNE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2A08F", "#F2D21F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
fr = lambda v, n=2: f"{v:.{n}f}".replace(".", ",")
g = lambda x: x + 4 + 16 / x
U = lambda x, v: np.array([-5.9 + 2.35 * (x - 1.8), -2.3 + 2.55 * (v - 11.8), 0])
X = lambda x: -6.1 + .98 * float(x)
Y = lambda y: -2.35 + .98 * float(y)
class Parabole(Scene):
    def dire(self, s, t=2):
        n = Text(s, font_size=32).to_edge(DOWN, buff=.35)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def ligne(self, P, c, w=4): return VMobject(stroke_color=c, stroke_width=w).set_points_as_corners(P)
    def valeur(self, y, a, b, c=TEXTE): return VGroup(Text(a, font_size=26, color=GRIS).move_to([5.3, y, 0]), Text(b, font_size=42, weight=SEMIBOLD, color=c).move_to([5.3, y - .6, 0]))
    def construct(self):
        a = Text("Une parabole qui guide", font_size=46, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.1); self.dire("Comment la courbure aide à trouver le minimum.", 1.8); self.play(FadeOut(a, self.ph)); self.ph = None
        O = VGroup(Line(U(1.8, 11.8), U(6, 11.8), color=GRIS, stroke_width=2), *[Text(str(k), font_size=24, color=GRIS).move_to(U(k, 11.8) + DOWN * .3) for k in range(2, 6)]); C = self.ligne([U(x, g(x)) for x in np.linspace(2.03, 6, 160)], DOM, 5); self.play(FadeIn(O), Create(C), run_time=1.3); self.dire("Le coût du séchoir, selon le chauffage.", 1.6)
        x = 2.2; B = Dot(U(x, g(x)), color=TEXTE, radius=.12); T = self.valeur(2.6, "chauffage", fr(x)); self.play(FadeIn(B), FadeIn(T))
        for k, s in enumerate(("Une parabole suit la courbe : même pente, même courbure.", "Une nouvelle parabole, plus proche du but.", "Encore une.", "Et l'on touche presque le minimum.")):
            p, q = 1 - 16 / x ** 2, 32 / x ** 3; h = lambda z, x=x, p=p, q=q: g(x) + p * (z - x) + q / 2 * (z - x) ** 2; n = x - p / q; Z = [z for z in np.linspace(2.03, 6, 300) if h(z) < 13.85]; L = DashedVMobject(self.ligne([U(z, h(z)) for z in Z], GRIS, 4), num_dashes=46)
            self.dire(s, .2); self.play(Create(L), run_time=1.2 if k < 2 else .8); b = Dot(U(n, h(n)), color=GRIS, radius=.09); v = Line(b.get_center(), U(n, g(n)), color=GRIS, stroke_width=2)
            if k == 0: self.play(FadeIn(b)); self.dire("On va à son point le plus bas.", .5)
            self.play(B.animate.move_to(b.get_center()), run_time=.8); self.play(B.animate.move_to(U(n, g(n))), run_time=.35); x = n; N = self.valeur(2.6, "chauffage", fr(x, 2 if k < 2 else 4)); self.remove(T); T = N; self.add(T); self.wait(.6); self.play(FadeOut(L), FadeOut(b, run_time=.3) if k == 0 else Wait(.05), run_time=.4)
        self.play(B.animate.set_color(JAUNE), run_time=.3); self.dire("Quatre étapes, et l'erreur est sous un centième.", 2.2); assert abs(x - 4) < .01, x
        self.play(*[FadeOut(z) for z in list(self.mobjects)], run_time=.7); self.ph = None
        xs, ys = np.linspace(.6, 9.4, 500), np.linspace(.5, 5.75, 400); K = VGroup(*[self.ligne([[X(p), Y(q), 0] for p, q in L], DOM, 2.5).set_stroke(opacity=.6) for _, L in niveaux(f, xs, ys, (12.2, 13, 14, 16))]); J = Dot([X(4), Y(2), 0], color=JAUNE, radius=.13)
        O = VGroup(Line([X(0), Y(0), 0], [X(9.6), Y(0), 0], color=GRIS, stroke_width=2), Line([X(0), Y(0), 0], [X(0), Y(5.9), 0], color=GRIS, stroke_width=2), Text("chauffage", font_size=22, color=GRIS).move_to([X(8.7), Y(0) + .3, 0]), Text("ventilation", font_size=22, color=GRIS).move_to([X(0) + .95, Y(5.75), 0])); self.play(FadeIn(O), Create(K), FadeIn(J), run_time=1.2); self.dire("Avec deux réglages, on part de (2 ; 4). Le coût est 14.", 1.6); E = {}
        for nom, col, pr, avant, apres in (("pur", ROUGE, False, "Newton pur saute trop loin : le coût monte à 19.", "Il revient, et il arrive en 6 étapes."), ("prudent", TEXTE, True, "Newton prudent divise le premier pas par deux.", "Il arrive en 4 étapes.")):
            P = newton((2, 4), 9, pr); assert len(P) - 1 == (4 if pr else 6); d = Dot([X(2), Y(4), 0], color=col, radius=.09); T = self.valeur(2.6, "coût", fr(f(*P[0]))); self.play(FadeIn(d), FadeIn(T), run_time=.3); G = VGroup(d)
            for k, (p, q) in enumerate(zip(P, P[1:]), 1):
                s = Line([X(p[0]), Y(p[1]), 0], [X(q[0]), Y(q[1]), 0], color=col, stroke_width=4); d = Dot(s.get_end(), color=col, radius=.09); self.play(Create(s), run_time=.8 if k == 1 else .4); G.add(s, d); self.add(d); self.remove(T); T = VGroup(self.valeur(2.6, "coût", fr(f(*q))), self.valeur(1, "étape", str(k))); self.add(T)
                if k == 1: self.dire(avant, 1.4)
                else: self.wait(.25)
            self.dire(apres, 1.8); self.play(FadeOut(T), G.animate.set_opacity(.45), run_time=.4)
        self.play(*[FadeOut(z) for z in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(q, font_size=34) for q in ("La parabole donne la direction et la longueur.", "Près du but, on arrive en quelques étapes.", "Loin du but, il faut un pas prudent.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for q in z: self.play(FadeIn(q, run_time=.6)); self.wait(1.2)
        self.play(FadeIn(Text("OPTIM. Algorithmes de l'optimisation non linéaire, chapitre 3. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
