"""Une amende qui augmente, puis un prix que l'on corrige (chapitre 8).   manim -qh --fps 30 NLN_08_ANI.py Amende
Données fictives du chapitre."""
import sys
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from niveaux import f, niveaux, np, penalite
FOND, TEXTE, GRIS, DOM, JAUNE, ROUGE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2D21F", "#FF8A7A"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
X = lambda x: -6.4 + 2. * (float(x) - 1)
Y = lambda y: -2. + 2.2 * (float(y) - 1)
Q = lambda p: np.array([X(p[0]), Y(p[1]), 0])
nb = lambda v, d=3: f"{v:.{d}f}".replace(".", ",")
def am(M): return f"{M:,.0f}".replace(",", " ") if M >= 10 else nb(M, 1 if M >= 1 else 2)
class Amende(Scene):
    def dire(self, s, t=2):
        n = Text(s, font_size=32).to_edge(DOWN, buff=.35)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def tableau(self, L):
        g = VGroup()
        for i, (n, s, k) in enumerate(L): g.add(Text(n, font_size=26, color=GRIS).move_to([5.15, 3.25 - 1.55 * i, 0]), Text(s, font_size=44, weight=SEMIBOLD, color=k).move_to([5.15, 2.62 - 1.55 * i, 0]))
        return g
    def etat(self, M):
        x, y, m = penalite(M); e = 3 * x + 2 * y - 10; return VGroup(Dot(Q((x, y)), color=TEXTE, radius=.12), self.tableau((("amende", am(M), TEXTE), ("dépassement", nb(e), ROUGE), ("prix estimé", nb(M * e), DOM))))
    def construct(self):
        a = Text("Faire payer les fautes", font_size=46, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.1); self.dire("Au lieu d'interdire, on fait payer une amende.", 1.8); self.play(FadeOut(a, self.ph)); self.ph = None
        x, y = np.linspace(1, 5.4, 400), np.linspace(1, 3.4, 400); K = VGroup(*[VMobject(stroke_color=DOM, stroke_width=2.4, stroke_opacity=.6).set_points_as_corners([Q(p) for p in P]) for _, P in niveaux(f, x, y, (12.2, 13, 14, 16))]); J = Dot(Q((4, 2)), color=JAUNE, radius=.15)
        O = VGroup(Line(Q((1, 1)), Q((5.5, 1)), color=GRIS, stroke_width=2), Line(Q((1, 1)), Q((1, 3.45)), color=GRIS, stroke_width=2), Text("chauffage", font_size=22, color=GRIS).move_to(Q((5, 1)) + DOWN * .25), Text("ventilation", font_size=22, color=GRIS).move_to(Q((1, 3.45)) + RIGHT * .9 + UP * .18)); Z = Polygon(*[Q(p) for p in ((3.2 / 3, 3.4), (8 / 3, 1), (5.4, 1), (5.4, 3.4))], stroke_width=0, fill_color=GRIS, fill_opacity=.2); L = Line(Q((3.2 / 3, 3.4)), Q((8 / 3, 1)), color=ROUGE, stroke_width=5)
        self.play(FadeIn(O), Create(K), FadeIn(J), run_time=1.2); self.play(FadeIn(Z), Create(L), run_time=.8); self.dire("La zone grise dépasse la limite. Elle n'est plus interdite.", 1.9)
        S = self.etat(.01); self.play(FadeIn(S)); self.dire("Avec une amende très faible, on dépasse beaucoup.", 1.6); self.dire("On augmente l'amende. Le point glisse vers la limite.", .3)
        n = 90; self.play(UpdateFromAlphaFunc(S, lambda m, u: m.become(self.etat(10 ** (-2 + 4 * round(u * n) / n)))), run_time=6, rate_func=linear); self.dire("Il reste une petite faute, et le prix estimé approche de 1.", 2.2)
        self.play(FadeOut(S)); self.dire("Autre idée : une amende de 1, et un prix que l'on corrige.", 1.6); m = 0; D = None; T = None
        for k in range(1, 5):
            px, py, w = penalite(1, m); d = Dot(Q((px, py)), color=TEXTE, radius=.12); U = self.tableau((("tour", str(k), TEXTE), ("dépassement", nb(3 * px + 2 * py - 10), ROUGE), ("nouveau prix", nb(w), DOM)))
            if D is None: self.play(FadeIn(d), FadeIn(U), run_time=.5)
            else: self.remove(T); self.add(U); D.set_color(GRIS); self.play(TransformFromCopy(D, d), run_time=.6)
            D, T, m = d, U, w; self.wait(1.1)
        self.dire("Le point arrive sur la limite, sans grande amende.", 2.2); self.play(*[FadeOut(z) for z in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(q, font_size=34) for q in ("Une amende remplace une limite.", "Une très grande amende rend le calcul difficile.", "Mieux vaut corriger le prix, tour après tour.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for q in z: self.play(FadeIn(q, run_time=.6)); self.wait(1.2)
        self.play(FadeIn(Text("OPTIM. Algorithmes de l'optimisation non linéaire, chapitre 8. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
