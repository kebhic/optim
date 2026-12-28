"""Un cercle qui grandit et se réduit (chapitre 5).   manim -qh --fps 30 NLN_05_ANI.py Confiance
Données fictives du chapitre."""
import sys
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from niveaux import f, niveaux, np, region
FOND, TEXTE, GRIS, DOM, JAUNE, ROUGE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2D21F", "#FF8A7A"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
U = .82
X = lambda x: -6.5 + U * float(x)
Y = lambda y: -1.95 + U * float(y)
P3 = lambda p: np.array([X(p[0]), Y(p[1]), 0])
nb = lambda v, d=2: f"{v:.{d}f}".replace(".", ",").replace("-", "−")
class Confiance(Scene):
    def dire(self, s, t=2):
        n = Text(s, font_size=32).to_edge(DOWN, buff=.35)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def rond(self, p, D):
        """Cercle de confiance, coupé aux axes et au bord de la carte."""
        Q = [(p[0] + D * np.cos(u), p[1] + D * np.sin(u)) for u in np.linspace(np.pi * .5, np.pi * 2.5, 361)]; g = VGroup(); L = []
        for a, b in Q + [(-9, -9)]:
            if a > .02 and .02 < b < 6.3 and a < 10.6: L.append([X(a), Y(b), 0])
            elif L:
                if len(L) > 1: g.add(VMobject(stroke_color=GRIS, stroke_width=4).set_points_as_corners(L))
                L = []
        return g
    def tableau(self, D, v="", r="", c=TEXTE):
        g = VGroup()
        for k, (n, s, h) in enumerate((("rayon", nb(D, 0), TEXTE), ("baisse prévue", v, TEXTE), ("baisse réelle", r, c))): g.add(Text(n, font_size=26, color=GRIS).move_to([5.15, 3.2 - 1.55 * k, 0])); g.add(Text(s or " ", font_size=42, weight=SEMIBOLD, color=h).move_to([5.15, 2.6 - 1.55 * k, 0])) if s else None
        return g
    def construct(self):
        a = Text("Un cercle de confiance", font_size=46, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.1); self.dire("On croit au modèle près de soi, pas plus loin.", 1.8); self.play(FadeOut(a, self.ph)); self.ph = None
        x, y = np.linspace(.6, 10.4, 500), np.linspace(.5, 6.2, 400); K = VGroup(*[VMobject(stroke_color=DOM, stroke_width=2.5, stroke_opacity=.6).set_points_as_corners([[X(p), Y(q), 0] for p, q in L]) for _, L in niveaux(f, x, y, (12.2, 13, 14, 16))]); J = Dot([X(4), Y(2), 0], color=JAUNE, radius=.13)
        O = VGroup(Line([X(0), Y(0), 0], [X(10.6), Y(0), 0], color=GRIS, stroke_width=2), Line([X(0), Y(0), 0], [X(0), Y(6.3), 0], color=GRIS, stroke_width=2), Text("chauffage", font_size=22, color=GRIS).move_to([X(9.6), Y(0) + .25, 0]), Text("ventilation", font_size=22, color=GRIS).move_to([X(0) + .9, Y(6.15), 0])); self.play(FadeIn(O), Create(K), FadeIn(J), run_time=1.2)
        E, fin = region((8, 4)); assert len(E) == 6 and [e[6] for e in E] == [True, True, False, True, True, True]
        D = Dot(P3((8, 4)), color=TEXTE, radius=.1); C = self.rond(E[0][0], 1); T = self.tableau(1); self.play(FadeIn(D)); self.dire("On part de (8 ; 4), avec un cercle de rayon 1.", .5); self.play(Create(C), FadeIn(T), run_time=1); self.wait(1)
        for k, (p, R, d, m, v, r, ok) in enumerate(E[:5]):
            if k: N = self.rond(p, R); self.play(FadeOut(C), FadeIn(N), run_time=.5); C = N; self.remove(T); T = self.tableau(R); self.add(T)
            if k == 0: self.dire("Le meilleur point du cercle est au bord.", .3)
            if k == 1: self.dire("Le modèle a dit vrai : le cercle double.", .3)
            if k == 2: self.dire("Encore une fois. Mais ce cercle est trop grand.", .6)
            if k == 3: self.dire("On réduit le cercle, et l'on essaie encore.", .6)
            if k == 4: self.dire("Le minimum est dans le cercle : c'est un pas de Newton.", .6)
            s = DashedLine(P3(p), P3(p + d), color=GRIS, stroke_width=4); e = Dot(P3(p + d), color=GRIS, radius=.09); self.play(Create(s), run_time=.6); self.play(FadeIn(e), run_time=.2); self.remove(T); T = self.tableau(R, nb(v)); self.add(T); self.wait(.7); self.remove(T); T = self.tableau(R, nb(v), nb(r), TEXTE if ok else ROUGE); self.add(T); self.wait(.8)
            if ok: L = Line(P3(p), P3(p + d), color=TEXTE, stroke_width=5); self.remove(s, e); self.play(Create(L), run_time=.4); self.add(Dot(P3(p + d), color=TEXTE, radius=.09)); self.wait(.5)
            else: Z = Cross(Square(.32), stroke_color=ROUGE, stroke_width=6).move_to(P3(p + d)); self.remove(e); self.play(Create(Z), s.animate.set_color(ROUGE), run_time=.5); self.dire("Le coût monte. On refuse, et l'on reste sur place.", 2); self.play(FadeOut(s), run_time=.3)
        p, R, d = E[5][:3]; self.play(FadeOut(C), run_time=.3); self.add(Line(P3(p), P3(p + d), color=TEXTE, stroke_width=5)); self.dire("Six essais, un seul refus, et le minimum est trouvé.", 2.3); self.play(*[FadeOut(z) for z in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(q, font_size=34) for q in ("Le modèle dit vrai : on agrandit le cercle.", "Le modèle se trompe : on le réduit.", "Un essai refusé apprend quelque chose.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for q in z: self.play(FadeIn(q, run_time=.6)); self.wait(1.2)
        self.play(FadeIn(Text("OPTIM. Algorithmes de l'optimisation non linéaire, chapitre 5. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
