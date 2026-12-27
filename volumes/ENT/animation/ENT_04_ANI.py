"""Une contrainte de plus, une fraction de moins (chapitre 4).   manim -qh --fps 30 ENT_04_ANI.py Coupes
Données fictives du chapitre."""
import sys
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_04 import BOIS, COUPES, HEURES, entiers, meilleur, sommets
FOND, TEXTE, GRIS, DOM, ROUGE, JAUNE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2A08F", "#F2D21F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
K = [BOIS, HEURES]; assert [float(meilleur(K + COUPES[:k])[0]) for k in range(3)] == [13.5, 12.5, 12] and entiers(K) == entiers(K + COUPES)
P = lambda p: np.array([-5.6 + 1.25 * float(p[0]), -2.1 + 1.6 * float(p[1]), 0])
class Coupes(Scene):
    def dire(self, s, t=2):
        n = Text(s, font_size=32).to_edge(DOWN, buff=.35)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def dom(self, k): return Polygon(*[P(p) for p in sommets(K + COUPES[:k])], color=DOM, stroke_width=5, fill_color=DOM, fill_opacity=.22)
    def gain(self, k, c=ROUGE):
        g, p = meilleur(K + COUPES[:k]); f = lambda v: str(int(v)) if v == int(v) else f"{float(v):.1f}".replace(".", ","); return VGroup(Text(f"x = {f(p[0])}    y = {f(p[1])}", font_size=34), Text(f"gain {f(g)}", font_size=42, weight=SEMIBOLD, color=c)).arrange(DOWN, buff=.35, aligned_edge=LEFT).move_to([2.6, 1.9, 0], aligned_edge=LEFT)
    def construct(self):
        a = Text("Une contrainte de plus,\nune fraction de moins", font_size=46, weight=SEMIBOLD, line_spacing=1).shift(UP * .6); self.play(Write(a), run_time=1.2); self.dire("Un atelier fabrique des tables et des armoires.", 2); self.play(FadeOut(a, self.ph)); self.ph = None
        ax = VGroup(Line(P((0, 0)), P((5.9, 0)), color=GRIS, stroke_width=3), Line(P((0, 0)), P((0, 3)), color=GRIS, stroke_width=3), Text("tables", font_size=24, color=GRIS).move_to(P((5.6, -.2))), Text("armoires", font_size=24, color=GRIS).next_to(P((0, 3)), UP, buff=.12)); D = self.dom(0); self.play(Create(ax), run_time=.8); self.play(FadeIn(D)); self.dire("Dans cette zone, on respecte le bois et les heures.", 2)
        G = VGroup(*[Dot(P(p), radius=.085, color=TEXTE) for p in entiers(K)]); self.play(LaggedStart(*[FadeIn(d) for d in G], lag_ratio=.08), run_time=1.2); self.dire("Les vrais plans sont ces douze points.", 2)
        R = Circle(radius=.19, color=ROUGE, stroke_width=6).move_to(P(meilleur(K)[1])); V = self.gain(0); self.play(Create(R), FadeIn(V)); self.dire("Le meilleur gain est ici : une demi-table !", 2.4)
        self.dire("Le total des heures est toujours pair : 10, et non 11.", 1.6)
        for k, s, w in ((1, "x + 2y ≤ 5", "Cette coupe enlève la fraction et garde les douze points."), (2, "y ≤ 2", "Avec le bois, on fait au plus deux armoires.")):
            if k == 2: self.dire("Il reste deux armoires et demie. On coupe encore.", 1.8)
            A, B = (P((-.15, 2.575)), P((5.3, -.15))) if k == 1 else (P((-.15, 2)), P((3, 2))); L = Line(A, B, color=TEXTE, stroke_width=4); n = Text(s, font_size=34, weight=SEMIBOLD).move_to([2.6, .35 - .75 * (k - 1), 0], aligned_edge=LEFT); self.play(Create(L), FadeIn(n), run_time=.9); self.dire(w, .5); self.play(Transform(D, self.dom(k)), run_time=1)
            W = self.gain(k, ROUGE if k == 1 else TEXTE); self.play(R.animate.move_to(P(meilleur(K + COUPES[:k])[1])), FadeOut(V), FadeIn(W), FadeOut(L), run_time=1); V = W; self.wait(1.5)
        o = Dot(P((1, 2)), radius=.17, color=JAUNE); self.play(FadeOut(R), FadeIn(o)); self.dire("Une table et deux armoires. La solution est entière.", 2.2); self.dire("C'est le meilleur plan, avec un gain de 12.", 2.6)
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(q, font_size=34) for q in ("Une coupe garde tous les plans entiers.", "Elle enlève la solution en fractions.", "On ajoute seulement les contraintes utiles.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for q in z: self.play(FadeIn(q, run_time=.6)); self.wait(1.3)
        self.play(FadeIn(Text("OPTIM. Programmation en nombres entiers, chapitre 4. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
