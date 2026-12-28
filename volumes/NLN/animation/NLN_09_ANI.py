"""Le chemin central entre deux murs (chapitre 9).   manim -qh --fps 30 NLN_09_ANI.py Chemin
Données fictives du chapitre."""
import sys
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from niveaux import DEUX, barriere, f, niveaux, np
FOND, TEXTE, GRIS, DOM, JAUNE, ROUGE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2D21F", "#FF8A7A"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
X = lambda x: -6.4 + 2.35 * (float(x) - .4)
Y = lambda y: -2.05 + 1.72 * (float(y) - .5)
Q = lambda p: np.array([X(p[0]), Y(p[1]), 0])
nb = lambda v, d=3: f"{v:.{d}f}".replace(".", ",")
class Chemin(Scene):
    def dire(self, s, t=2):
        n = Text(s, font_size=32).to_edge(DOWN, buff=.35)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def etat(self, i):
        t, p, m = self.C[i]; c = f(*p); g = VGroup()
        if i: g.add(VMobject(stroke_color=TEXTE, stroke_width=5).set_points_as_corners([Q(q[1]) for q in self.C[:i + 1]]))
        g.add(Dot(Q(p), color=TEXTE, radius=.12))
        for k, (n, s, h) in enumerate((("nombre t", nb(t, 1 if t >= 1 else 3), TEXTE), ("prix estimés", f"{nb(m[0], 2)} et {nb(m[1], 2)}", DOM), ("écart réel", nb(c - self.m), TEXTE), ("écart garanti", nb(2 * t), ROUGE))): g.add(Text(n, font_size=25, color=GRIS).move_to([5.2, 3.35 - 1.32 * k, 0]), Text(s, font_size=36 if k == 1 else 42, weight=SEMIBOLD, color=h).move_to([5.2, 2.8 - 1.32 * k, 0]))
        return g
    def construct(self):
        self.m = f(1.6, 2.6); self.C = []; p = (1., 1.)
        for t in np.geomspace(20, .001, 121): p, m, _, _ = barriere(t, DEUX, p); self.C.append((t, p, m))
        a = Text("Le chemin central", font_size=46, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.1); self.dire("Avancer vers la réponse, sans jamais toucher un mur.", 1.8); self.play(FadeOut(a, self.ph)); self.ph = None
        x, y = np.linspace(.4, 4.4, 400), np.linspace(.5, 3.7, 400); K = VGroup(*[VMobject(stroke_color=DOM, stroke_width=2.4, stroke_opacity=.55).set_points_as_corners([Q(p) for p in P]) for _, P in niveaux(f, x, y, (12.2, 13, 14, 16, 19))]); J = Dot(Q((4, 2)), color=JAUNE, radius=.15)
        O = VGroup(Line(Q((.4, .5)), Q((4.5, .5)), color=GRIS, stroke_width=2), Line(Q((.4, .5)), Q((.4, 3.75)), color=GRIS, stroke_width=2), Text("chauffage", font_size=22, color=GRIS).move_to(Q((4.1, .5)) + DOWN * .25), Text("ventilation", font_size=22, color=GRIS).move_to(Q((.4, 3.75)) + RIGHT * .85 + UP * .16)); h = (10 - 2 * 3.7) / 3
        Z = Polygon(*[Q(p) for p in ((h, 3.7), (1.6, 2.6), (1.6, .5), (4.4, .5), (4.4, 3.7))], stroke_width=0, fill_color=GRIS, fill_opacity=.2); M = VGroup(Line(Q((h, 3.7)), Q((3, .5)), color=ROUGE, stroke_width=5), Line(Q((1.6, .5)), Q((1.6, 3.7)), color=ROUGE, stroke_width=5))
        self.play(FadeIn(O), Create(K), FadeIn(J), run_time=1.2); self.play(FadeIn(Z), Create(M), run_time=.8); self.dire("Deux murs. Le point jaune est interdit.", 1.7)
        S = self.etat(0); self.play(FadeIn(S)); self.dire("Avec un grand t, la barrière garde le point loin des murs.", 1.9); go = lambda a, b, d: self.play(UpdateFromAlphaFunc(S, lambda m, u: m.become(self.etat(a + round(u * (b - a))))), run_time=d, rate_func=linear)
        self.dire("On diminue t. Le point avance.", .3); go(0, 40, 3.5); self.wait(.4); self.dire("L'écart réel reste plus petit que l'écart garanti.", .3); go(40, 80, 3.5); self.wait(.6); self.dire("Le chemin finit dans le coin, entre les deux murs.", .3); go(80, 120, 3.5); self.wait(1); self.dire("On trouve aussi les deux prix : 0,48 et 2,37.", 2.2)
        self.play(*[FadeOut(z) for z in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(q, font_size=34) for q in ("Une barrière garde le point à l'intérieur.", "On connaît l'écart au meilleur coût.", "Les prix apparaissent en chemin.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for q in z: self.play(FadeIn(q, run_time=.6)); self.wait(1.2)
        self.play(FadeIn(Text("OPTIM. Algorithmes de l'optimisation non linéaire, chapitre 9. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
