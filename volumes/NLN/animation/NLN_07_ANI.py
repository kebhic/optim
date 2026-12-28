"""Une limite qui se desserre (chapitre 7).   manim -qh --fps 30 NLN_07_ANI.py Limite
Données fictives du chapitre."""
import sys
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from niveaux import f, limite, niveaux, np
FOND, TEXTE, GRIS, DOM, JAUNE, ROUGE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2D21F", "#FF8A7A"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
X = lambda x: -6.4 + 1.5 * float(x)
Y = lambda y: -2.1 + 1.02 * float(y)
Q = lambda p: np.array([X(p[0]), Y(p[1]), 0])
nb = lambda v, d=2: f"{v:.{d}f}".replace(".", ",")
M = (5.7, 5.3)
class Limite(Scene):
    def dire(self, s, t=2):
        n = Text(s, font_size=32).to_edge(DOWN, buff=.35)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def scene(self, L):
        """Zone interdite, droite, courbe de coût touchée, point et nombres pour une limite L."""
        x, y, m = limite(L); c = f(x, y); a = (0, L / 2) if L / 2 <= M[1] else ((L - 2 * M[1]) / 3, M[1]); b = (L / 3, 0) if L / 3 <= M[0] else (M[0], (L - 3 * M[0]) / 2)
        Z = [a, b] + ([(M[0], 0)] if b[1] == 0 else []) + [M] + ([(0, M[1])] if a[0] == 0 else []); g = VGroup(Polygon(*[Q(p) for p in Z], stroke_width=0, fill_color=GRIS, fill_opacity=.2), Line(Q(a), Q(b), color=ROUGE, stroke_width=5))
        if c > 12.03:
            for _, P in niveaux(f, self.gx, self.gy, (c,)): g.add(VMobject(stroke_color=TEXTE, stroke_width=4).set_points_as_corners([Q(p) for p in P]))
        g.add(Dot(Q((x, y)), color=TEXTE, radius=.12))
        for i, (n, s, k) in enumerate((("limite", nb(L, 1), ROUGE), ("coût", nb(c), TEXTE), ("prix", nb(m), DOM))): g.add(Text(n, font_size=26, color=GRIS).move_to([4.9, 3.25 - 1.55 * i, 0]), Text(s, font_size=46, weight=SEMIBOLD, color=k).move_to([4.9, 2.62 - 1.55 * i, 0]))
        return g
    def glisser(self, a, b, t):
        n = int(t * 15); self.play(UpdateFromAlphaFunc(self.S, lambda m, u: m.become(self.scene(a + (b - a) * (round(u * n) / n)))), run_time=t, rate_func=smooth)
    def construct(self):
        self.gx, self.gy = np.linspace(.35, M[0], 260), np.linspace(.35, M[1], 260)
        a = Text("Le prix d'une limite", font_size=46, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.1); self.dire("Combien gagne-t-on quand on desserre une limite ?", 1.8); self.play(FadeOut(a, self.ph)); self.ph = None
        K = VGroup(*[VMobject(stroke_color=DOM, stroke_width=2.2, stroke_opacity=.55).set_points_as_corners([Q(p) for p in P]) for _, P in niveaux(f, self.gx, self.gy, (12.2, 13, 16, 19))]); J = Dot(Q((4, 2)), color=JAUNE, radius=.15)
        O = VGroup(Line(Q((0, 0)), Q((5.8, 0)), color=GRIS, stroke_width=2), Line(Q((0, 0)), Q((0, 5.4)), color=GRIS, stroke_width=2), Text("chauffage", font_size=22, color=GRIS).move_to(Q((5.2, 0)) + DOWN * .25), Text("ventilation", font_size=22, color=GRIS).move_to(Q((0, 5.3)) + RIGHT * .95 + UP * .2)); self.play(FadeIn(O), Create(K), FadeIn(J), run_time=1.2); self.dire("Sans limite, le meilleur réglage est au point jaune.", 1.6)
        self.S = self.scene(8); self.play(FadeIn(self.S)); self.dire("La puissance est limitée à 8. La zone grise est interdite.", 1.9); self.dire("La courbe de coût touche la limite. Le prix est 2,41.", 2.1)
        self.dire("On desserre la limite jusqu'à 10.", .3); self.glisser(8, 10, 3); self.wait(.6); self.dire("Le coût baisse, et le prix aussi : il vaut maintenant 1.", 2.1)
        self.dire("On continue. Chaque unité rapporte de moins en moins.", .3); self.glisser(10, 16, 5); self.wait(.6); self.dire("À 16, la limite ne gêne plus. Son prix est nul.", 2.1); self.glisser(16, 18, 1.5); self.wait(.8)
        self.play(*[FadeOut(z) for z in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(q, font_size=34) for q in ("Le prix dit ce que vaut une unité de plus.", "Une limite serrée a un prix élevé.", "Une limite inutile est gratuite.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for q in z: self.play(FadeIn(q, run_time=.6)); self.wait(1.2)
        self.play(FadeIn(Text("OPTIM. Algorithmes de l'optimisation non linéaire, chapitre 7. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
