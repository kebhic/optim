"""Un escalier vers le minimum (chapitre 6).   manim -qh --fps 30 NLN_06_ANI.py Escalier
Données fictives du chapitre."""
import sys
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from niveaux import coordonnees, f, niveaux, np
FOND, TEXTE, GRIS, DOM, JAUNE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2D21F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
X = lambda x: -6.4 + 1.12 * float(x)
Y = lambda y: -2.1 + 1.02 * float(y)
Q = lambda p: np.array([X(p[0]), Y(p[1]), 0])
nb = lambda v: f"{v:.2f}".replace(".", ",")
class Escalier(Scene):
    def dire(self, s, t=2):
        n = Text(s, font_size=32).to_edge(DOWN, buff=.35)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def tableau(self, k, p, actif=None):
        g = VGroup()
        for i, (n, s) in enumerate((("tour", str(k)), ("chauffage", nb(p[0])), ("ventilation", nb(p[1])), ("coût", nb(f(*p))))):
            c = DOM if actif == i else TEXTE; g.add(Text(n, font_size=26, color=DOM if actif == i else GRIS).move_to([4.9, 3.35 - 1.32 * i, 0]), Text(s, font_size=42, weight=SEMIBOLD, color=c).move_to([4.9, 2.78 - 1.32 * i, 0]))
        return g
    def construct(self):
        a = Text("Un seul bouton à la fois", font_size=46, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.1); self.dire("On règle un nombre, puis l'autre, et l'on recommence.", 1.8); self.play(FadeOut(a, self.ph)); self.ph = None
        x, y = np.linspace(.6, 7.6, 500), np.linspace(.5, 5.2, 400); K = VGroup(*[VMobject(stroke_color=DOM, stroke_width=2.5, stroke_opacity=.6).set_points_as_corners([Q(p) for p in L]) for _, L in niveaux(f, x, y, (12.05, 12.35, 13, 14, 16))]); J = Dot(Q((4, 2)), color=JAUNE, radius=.13)
        O = VGroup(Line(Q((0, 0)), Q((7.8, 0)), color=GRIS, stroke_width=2), Line(Q((0, 0)), Q((0, 5.35)), color=GRIS, stroke_width=2), Text("chauffage", font_size=22, color=GRIS).move_to(Q((7, 0)) + UP * .25), Text("ventilation", font_size=22, color=GRIS).move_to(Q((0, 5.2)) + RIGHT * .95)); self.play(FadeIn(O), Create(K), FadeIn(J), run_time=1.2)
        P = coordonnees((2, 4)); assert len(P) == 11
        D = Dot(Q(P[0]), color=TEXTE, radius=.1); T = self.tableau(0, P[0]); self.play(FadeIn(D), FadeIn(T)); self.dire("La carte des coûts du séchoir. On part de (2 ; 4).", 1.6)
        for i, (p, q) in enumerate(zip(P, P[1:])):
            k, h = i // 2 + 1, i % 2 == 0
            if i == 0: self.dire("On règle le chauffage, le mieux possible.", .4)
            if i == 1: self.dire("Puis la ventilation. C'est un tour.", .4)
            if i == 2: self.dire("On recommence avec les nouveaux nombres.", .4)
            if i == 4: self.dire("Les marches deviennent de plus en plus petites.", .4)
            v = 1. if i < 4 else .5
            if i < 4: G = DashedLine(Q((.6, p[1])) if h else Q((p[0], .5)), Q((7.4, p[1])) if h else Q((p[0], 5.1)), color=GRIS, stroke_width=2.5); self.play(Create(G), run_time=.6)
            self.remove(T); T = self.tableau(k, q, 1 if h else 2); self.add(T); self.play(Create(Line(Q(p), Q(q), color=TEXTE, stroke_width=5)), run_time=v); self.add(Dot(Q(q), color=TEXTE, radius=.07)); self.wait(.9 if i < 4 else .3)
            if i < 4: self.play(FadeOut(G), run_time=.25)
        self.remove(T); self.add(self.tableau(5, P[-1])); self.dire("En cinq tours, le minimum est trouvé.", 1.8); self.dire("À chaque tour, l'erreur est divisée par quatre.", 2.2); self.play(*[FadeOut(z) for z in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(q, font_size=34) for q in ("Aucun pas à choisir, aucune hessienne.", "Des réglages peu liés : c'est rapide.", "Des réglages très liés : c'est lent.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for q in z: self.play(FadeIn(q, run_time=.6)); self.wait(1.2)
        self.play(FadeIn(Text("OPTIM. Algorithmes de l'optimisation non linéaire, chapitre 6. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
