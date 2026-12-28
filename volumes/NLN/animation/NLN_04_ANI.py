"""Une matrice qui apprend (chapitre 4).   manim -qh --fps 30 NLN_04_ANI.py Apprendre
Données fictives du chapitre."""
import sys
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from niveaux import bfgs, ellipse, f, niveaux, np
FOND, TEXTE, GRIS, DOM, JAUNE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2D21F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
X = lambda x: -6.4 + .8 * float(x)
Y = lambda y: -1.75 + .8 * float(y)
O2 = np.array([4.2, .55, 0])
class Apprendre(Scene):
    def dire(self, s, t=2):
        n = Text(s, font_size=32).to_edge(DOWN, buff=.35)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def ligne(self, P, c, w=4): return VMobject(stroke_color=c, stroke_width=w).set_points_as_corners(P)
    def forme(self, A, c, w=5): return self.ligne([O2 + .95 * np.array([*d, 0]) for d in ellipse(A, 100)], c, w)
    def construct(self):
        a = Text("Une matrice qui apprend", font_size=46, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.1); self.dire("Deviner les courbures avec les pentes déjà vues.", 1.8); self.play(FadeOut(a, self.ph)); self.ph = None
        x, y = np.linspace(.6, 9.2, 500), np.linspace(.5, 5.75, 400); K = VGroup(*[self.ligne([[X(p), Y(q), 0] for p, q in L], DOM, 2.5).set_stroke(opacity=.6) for _, L in niveaux(f, x, y, (12.2, 13, 14, 16))]); J = Dot([X(4), Y(2), 0], color=JAUNE, radius=.13)
        O = VGroup(Line([X(0), Y(0), 0], [X(9.4), Y(0), 0], color=GRIS, stroke_width=2), Line([X(0), Y(0), 0], [X(0), Y(5.9), 0], color=GRIS, stroke_width=2), Text("chauffage", font_size=22, color=GRIS).move_to([X(8.3), Y(0) + .3, 0]), Text("ventilation", font_size=22, color=GRIS).move_to([X(0) + .95, Y(5.8), 0])); self.play(FadeIn(O), Create(K), FadeIn(J), run_time=1.2); self.dire("À gauche, la carte des coûts du séchoir.", 1.5)
        V = DashedVMobject(self.forme(np.array([[.5, .5], [.5, 2]]), DOM, 4), num_dashes=44); self.play(Create(V), run_time=1); self.dire("À droite, en pointillé, la vraie forme du creux.", 1.9)
        L = bfgs((2, 4)); assert len(L) == 6; E = self.forme(np.linalg.inv(L[0][1]), TEXTE); D = Dot([X(2), Y(4), 0], color=TEXTE, radius=.09); self.play(FadeIn(D), Create(E), run_time=1); self.dire("Au départ, la méthode imagine un cercle.", 1.8)
        N = lambda k, c: VGroup(Text("étape", font_size=26, color=GRIS).move_to([2.9, 3.35, 0]), Text(str(k), font_size=42, weight=SEMIBOLD).move_to([2.9, 2.75, 0]), Text("coût", font_size=26, color=GRIS).move_to([5.5, 3.35, 0]), Text(f"{c:.2f}".replace(".", ","), font_size=42, weight=SEMIBOLD).move_to([5.5, 2.75, 0])); T = N(0, 14); self.play(FadeIn(T), run_time=.3)
        for k, (p, q) in enumerate(zip(L, L[1:]), 1):
            if k == 1: self.dire("On avance. Les pentes changent, et la forme se corrige.", .6)
            if k == 3: self.dire("À chaque étape, elle ressemble plus au vrai creux.", .6)
            s = Line([X(p[0][0]), Y(p[0][1]), 0], [X(q[0][0]), Y(q[0][1]), 0], color=TEXTE, stroke_width=4); d = Dot(s.get_end(), color=TEXTE, radius=.08); self.play(Create(s), run_time=.7); self.add(d); self.remove(T); T = N(k, f(*q[0])); self.add(T); self.play(Transform(E, self.forme(np.linalg.inv(q[1]), TEXTE)), run_time=1.1); self.wait(.9)
        self.dire("En cinq étapes, elle a trouvé la forme et le minimum.", 2.4); self.play(*[FadeOut(z) for z in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(q, font_size=34) for q in ("Une pente qui change donne une courbure.", "La méthode corrige sa matrice à chaque étape.", "Personne ne lui a donné les courbures.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for q in z: self.play(FadeIn(q, run_time=.6)); self.wait(1.2)
        self.play(FadeIn(Text("OPTIM. Algorithmes de l'optimisation non linéaire, chapitre 4. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
