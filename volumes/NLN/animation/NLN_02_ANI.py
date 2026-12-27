"""Trois pas pour descendre (chapitre 2).   manim -qh --fps 30 NLN_02_ANI.py Pas
Données fictives du chapitre."""
import sys
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from niveaux import descendre, f, niveaux, np, pentes
FOND, TEXTE, GRIS, DOM, ROUGE, JAUNE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2A08F", "#F2D21F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
X = lambda x: -6.1 + .98 * float(x)
Y = lambda y: -2.35 + .98 * float(y)
class Pas(Scene):
    def dire(self, s, t=2):
        n = Text(s, font_size=32).to_edge(DOWN, buff=.35)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def tableau(self, pas, k, c, fin=0):
        L = VGroup()
        for y, a, b, u in ((2.9, "pas", pas, TEXTE), (1.35, "étape", str(k), TEXTE), (-.2, "coût", f"{c:.2f}".replace(".", ","), FOND if fin else TEXTE)):
            L.add(Text(a, font_size=26, color=GRIS).move_to([5.2, y, 0])); z = Text(b, font_size=44, weight=SEMIBOLD, color=u).move_to([5.2, y - .6, 0])
            if a == "coût" and fin: L.add(Rectangle(width=1.8, height=.8, stroke_width=0, fill_color=JAUNE, fill_opacity=1).move_to(z))
            L.add(z)
        return L
    def descente(self, pas, n, couleur, vite, fin):
        """Trace n étapes ; vite donne la durée d'une étape."""
        P = descendre(pentes, (2, 4), float(pas.replace(",", ".")), n); G = VGroup(Dot([X(2), Y(4), 0], color=couleur, radius=.08)); T = self.tableau(pas, 0, f(*P[0])); self.play(FadeIn(G), FadeIn(T), run_time=.4)
        for k in range(1, n + 1):
            s = Line([X(P[k - 1][0]), Y(P[k - 1][1]), 0], [X(P[k][0]), Y(P[k][1]), 0], color=couleur, stroke_width=4); d = Dot(s.get_end(), color=couleur, radius=.08); r = max(1 / 30, vite * (1 if k < 5 else .5)); self.play(Create(s), run_time=r); G.add(s, d); self.add(d); self.remove(T); T = self.tableau(pas, k, f(*P[k]), fin and k == n); self.add(T); self.wait(max(1 / 30, r / 3))
        return G, T
    def construct(self):
        a = Text("Trois pas pour descendre", font_size=46, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.1); self.dire("On suit les pentes. Mais de combien avancer ?", 1.8); self.play(FadeOut(a, self.ph)); self.ph = None
        x, y = np.linspace(.6, 9.4, 500), np.linspace(.5, 5.75, 400); C = VGroup(*[VMobject(stroke_color=DOM, stroke_width=2.5, stroke_opacity=.6).set_points_as_corners([[X(p), Y(q), 0] for p, q in L]) for _, L in niveaux(f, x, y, (12.2, 13, 14, 16))]); B = Dot([X(4), Y(2), 0], color=JAUNE, radius=.13)
        O = VGroup(Line([X(0), Y(0), 0], [X(9.6), Y(0), 0], color=GRIS, stroke_width=2), Line([X(0), Y(0), 0], [X(0), Y(5.9), 0], color=GRIS, stroke_width=2), Text("chauffage", font_size=22, color=GRIS).move_to([X(8.7), Y(0) + .3, 0]), Text("ventilation", font_size=22, color=GRIS).move_to([X(0) + .95, Y(5.75), 0]))
        self.play(FadeIn(O), Create(C), run_time=1.4); self.play(FadeIn(B), run_time=.4); self.dire("La carte des coûts du séchoir. Le point jaune est le minimum.", 2)
        for pas, n, c, v, fin, avant, apres in (("0,1", 40, GRIS, .22, 0, "Un petit pas : on descend, mais très lentement.", "Après 40 étapes, on n'est pas encore arrivé."), ("0,8", 16, DOM, .5, 1, "Un bon pas : le coût baisse vite.", "En 16 étapes, on est arrivé."), ("1,2", 24, ROUGE, .4, 0, "Un pas trop grand : on saute par-dessus le creux.", "On rebondit d'un bord à l'autre, sans arriver.")):
            self.dire(avant, .5); G, T = self.descente(pas, n, c, v, fin); self.dire(apres, 2); self.play(FadeOut(G), FadeOut(T), run_time=.5)
        self.play(*[FadeOut(z) for z in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(q, font_size=34) for q in ("Un pas trop petit est lent.", "Un pas trop grand rebondit.", "La courbure du creux donne le bon pas.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for q in z: self.play(FadeIn(q, run_time=.6)); self.wait(1.2)
        self.play(FadeIn(Text("OPTIM. Algorithmes de l'optimisation non linéaire, chapitre 2. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
