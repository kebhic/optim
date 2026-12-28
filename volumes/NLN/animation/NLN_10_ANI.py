"""Une droite tangente remplace la limite courbe à chaque étape (chapitre 10).   manim -qh --fps 30 NLN_10_ANI.py Tangentes
Données fictives du chapitre."""
import sys
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from niveaux import courbe, f, niveaux, np, successive
FOND, TEXTE, GRIS, DOM, JAUNE, ROUGE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2D21F", "#FF8A7A"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
X = lambda x: -6.4 + 2.5 * (float(x) - .8)
Y = lambda y: -2.05 + 1.85 * (float(y) - .6)
Q = lambda p: np.array([X(p[0]), Y(p[1]), 0])
nb = lambda v, d=3: f"{v:.{d}f}".replace(".", ",")
class Tangentes(Scene):
    def dire(self, s, t=2):
        n = Text(s, font_size=32).to_edge(DOWN, buff=.35)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def etat(self, k):
        p, m, _ = self.S[k]; g = VGroup()
        for i, (n, s, h) in enumerate((("étape", str(k), TEXTE), ("limite (0 au plus)", nb(max(0, courbe(p)), 2 if k < 3 else 4), ROUGE), ("prix", nb(m), DOM), ("coût", nb(f(*p), 2), TEXTE))): g.add(Text(n, font_size=25, color=GRIS).move_to([5.3, 3.35 - 1.32 * i, 0]), Text(s, font_size=42, weight=SEMIBOLD, color=h).move_to([5.3, 2.8 - 1.32 * i, 0]))
        return g
    def droite(self, p):
        y = lambda x: p[1] - (courbe(p) + 6 * p[0] * (x - p[0])) / (4 * p[1]); P = [(x, y(x)) for x in np.linspace(.8, 4.4, 721) if .6 <= y(x) <= 3.55]; return DashedLine(Q(P[0]), Q(P[-1]), color=TEXTE, stroke_width=4, dash_length=.14)
    def construct(self):
        self.S = successive((4, 2), 4)
        a = Text("Des droites à la place d'une courbe", font_size=46, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.1); self.dire("Un problème difficile devient une suite de petits problèmes.", 1.9); self.play(FadeOut(a, self.ph)); self.ph = None
        x, y = np.linspace(.8, 4.4, 400), np.linspace(.6, 3.55, 400); K = VGroup(*[VMobject(stroke_color=DOM, stroke_width=2.4, stroke_opacity=.55).set_points_as_corners([Q(p) for p in P]) for _, P in niveaux(f, x, y, (12.2, 13, 14, 16, 19))]); J = Dot(Q((4, 2)), color=JAUNE, radius=.15)
        O = VGroup(Line(Q((.8, .6)), Q((4.45, .6)), color=GRIS, stroke_width=2), Line(Q((.8, .6)), Q((.8, 3.6)), color=GRIS, stroke_width=2), Text("chauffage", font_size=22, color=GRIS).move_to(Q((4.05, .6)) + DOWN * .25), Text("ventilation", font_size=22, color=GRIS).move_to(Q((.8, 3.6)) + RIGHT * .85 + UP * .16))
        A = [(v, ((20 - 3 * v * v) / 2) ** .5) for v in np.linspace(.8, 2.5349, 90)]; Z = Polygon(*[Q(p) for p in A + [(4.4, .6), (4.4, 3.55), (.8, 3.55)]], stroke_width=0, fill_color=GRIS, fill_opacity=.2); M = VMobject(stroke_color=ROUGE, stroke_width=5).set_points_as_corners([Q(p) for p in A])
        self.play(FadeIn(O), Create(K), FadeIn(J), run_time=1.2); self.play(FadeIn(Z), Create(M), run_time=.9); self.dire("La limite est courbe. Le point jaune est interdit.", 1.8)
        B = Dot(Q(self.S[0][0]), color=TEXTE, radius=.11); E = self.etat(0); self.play(FadeIn(B), FadeIn(E)); T = None
        for k, s in enumerate(("On remplace la courbe par une droite.", "On calcule le meilleur point sur cette droite.", "Nouvelle droite. Elle est plus proche de la courbe.", "Puis le point avance encore.")): 
            if k % 2 == 0: N = self.droite(self.S[k // 2][0]); self.dire(s, .2); self.play(*([FadeOut(T)] if T else []), Create(N), run_time=1.1); T = N; self.wait(.8)
            else: self.avancer(B, E, k // 2 + 1, s)
        for k in (3, 4):
            N = self.droite(self.S[k - 1][0]); self.play(FadeOut(T), Create(N), run_time=.8); T = N; self.avancer(B, E, k, "La droite touche presque la courbe." if k == 3 else "En quatre étapes, on est arrivé.")
        self.wait(.6); self.dire("Le prix de la limite est 0,25.", 2)
        self.play(*[FadeOut(z) for z in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(q, font_size=34) for q in ("Le coût devient quadratique.", "Les limites deviennent des droites.", "On résout, on avance, on recommence.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for q in z: self.play(FadeIn(q, run_time=.6)); self.wait(1.2)
        self.play(FadeIn(Text("OPTIM. Algorithmes de l'optimisation non linéaire, chapitre 10. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
    def avancer(self, B, E, k, s):
        self.dire(s, .2); L = Line(B.get_center(), Q(self.S[k][0]), color=TEXTE, stroke_width=4); self.play(Create(L), B.animate.move_to(Q(self.S[k][0])), Transform(E, self.etat(k)), run_time=1.3); self.wait(1.1)
