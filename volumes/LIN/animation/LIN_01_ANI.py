"""Le produit qui rapporte le plus (chapitre 1).   manim -qh --fps 30 LIN_01_ANI.py Conserverie
Données fictives du chapitre : trois produits, trois ressources, gains 4, 9 et 6 par lot."""
import sys
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_01 import A, B, usage, gain
FOND, TEXTE, GRIS, DOM, OPT, ROUGE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2D21B", "#F2A08F"
COUL = (GRIS, ROUGE, DOM); config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
assert gain((0, 20, 0)) == 180 and gain((10, 0, 30)) == 220 and usage((10, 0, 30)) == (40, 70, 40)
X0, ECH, H = -3.05, .085, .62; Y = (1.35, .3, -.75)
def barres(x):
    """Pour chaque ressource, la part de chaque produit."""
    g = VGroup()
    for i in range(3):
        c = X0
        for j in range(3): w = max(A[i][j] * x[j] * ECH, .001); g.add(Rectangle(width=w, height=H, stroke_width=0, fill_color=COUL[j], fill_opacity=.85 if x[j] else 0).move_to([c + w / 2, Y[i], 0])); c += w if x[j] else 0
    return g
class Conserverie(Scene):
    def dire(self, s, t=2.4):
        n = Text(s, font_size=32).to_edge(DOWN, buff=.35)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def vider(self): self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None
    def plan(self, x, c=TEXTE, t=1.3):
        """Passe au plan x : les barres et le gain changent ensemble."""
        n = VGroup(Text("gain", font_size=26, color=GRIS), Text(str(gain(x)), font_size=52, weight=SEMIBOLD, color=c)).arrange(DOWN, buff=.15).move_to([5.5, 2.6, 0]); b = barres(x)
        if getattr(self, "b", None): self.play(Transform(self.b, b), FadeOut(self.g), FadeIn(n), run_time=t)
        else: self.b = barres((0, 0, 0)); self.add(self.b); self.play(Transform(self.b, b), FadeIn(n), run_time=t)
        self.g = n
    def construct(self):
        a = Text("Faut-il fabriquer ce qui rapporte le plus ?", font_size=46, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.4); self.dire("Une usine fabrique trois produits à partir de tomates.", 2.2); self.play(FadeOut(a, self.ph)); self.ph = None
        # 1. les gains et les ressources
        L = VGroup(*[VGroup(Square(.32, stroke_width=0, fill_color=COUL[j], fill_opacity=.85), Text(f"{n} : {g} par lot", font_size=28)).arrange(RIGHT, buff=.2) for j, (n, g) in enumerate((("jus", 4), ("concentré", 9), ("sauce", 6)))]).arrange(RIGHT, buff=.6).scale(.92).move_to([-1.3, 2.75, 0])
        for m in L: self.play(FadeIn(m), run_time=.45)
        cadres = VGroup(*[Rectangle(width=B[i] * ECH, height=H, stroke_color=TEXTE, stroke_width=3).move_to([X0 + B[i] * ECH / 2, Y[i], 0]) for i in range(3)]); noms = VGroup(*[Text(n, font_size=28).move_to([X0 - .25, Y[i], 0], aligned_edge=RIGHT) for i, n in enumerate(("tomates, 40 t", "cuisson, 70 h", "mise en boîte, 80 h"))])
        self.play(Create(cadres), FadeIn(noms), run_time=1); self.dire("Trois ressources limitent la production.", 2)
        # 2. le concentré
        self.dire("Le concentré rapporte 9 par lot. Essayons 20 lots.", .4); self.plan((0, 20, 0), ROUGE); self.dire("Toutes les tomates sont prises. Le gain est de 180.", 2.4)
        # 3. la sauce, puis le mélange
        self.dire("Avec 35 lots de sauce, le gain est de 210.", .3); self.plan((0, 0, 35), DOM); self.wait(1.7); self.dire("On remplace 5 lots de sauce par 10 lots de jus.", .3); self.plan((10, 0, 30), OPT); self.dire("Toutes les tomates et toute la cuisson servent : 220.", 2.6)
        self.play(FadeOut(self.b, cadres, noms, self.g, L, self.ph), run_time=.6); self.ph = None
        # 4. le prix des ressources
        pr = VGroup(Text("1 tonne de tomates vaut 2", font_size=36), Text("1 heure de cuisson vaut 2", font_size=36)).arrange(DOWN, buff=.35, aligned_edge=LEFT).move_to([0, 2.5, 0]); self.play(FadeIn(pr), run_time=.6); self.dire("Donnons un prix à chaque ressource rare.", 2)
        u = .62; y0 = -.1; bloc = lambda k, y, c: Square(u, stroke_color=FOND, stroke_width=3, fill_color=c, fill_opacity=.9).move_to([-2.3 + u * k, y, 0])
        cout = VGroup(*[bloc(k, y0, DOM if k < 4 else GRIS) for k in range(10)]); rap = VGroup(*[bloc(k, y0 - 1.15, ROUGE) for k in range(9)]); trou = Square(u, stroke_color=OPT, stroke_width=5).move_to([-2.3 + 9 * u, y0 - 1.15, 0])
        t1 = Text("il utilise", font_size=28).move_to([-2.85, y0, 0], aligned_edge=RIGHT); t2 = Text("il rapporte", font_size=28).move_to([-2.85, y0 - 1.15, 0], aligned_edge=RIGHT); n1 = Text("4 + 6 = 10", font_size=32, weight=SEMIBOLD).move_to([4.1, y0, 0], aligned_edge=LEFT); n2 = Text("9", font_size=32, weight=SEMIBOLD, color=ROUGE).move_to([4.1, y0 - 1.15, 0], aligned_edge=LEFT)
        self.dire("Un lot de concentré utilise 2 tonnes et 3 heures.", .3); self.play(FadeIn(t1), LaggedStart(*[FadeIn(b) for b in cout], lag_ratio=.12), run_time=1.6); self.play(FadeIn(n1), run_time=.4); self.wait(1); self.play(FadeIn(t2), LaggedStart(*[FadeIn(b) for b in rap], lag_ratio=.12), run_time=1.4); self.play(FadeIn(n2), Create(trou), run_time=.6); self.dire("Chaque lot de concentré fait perdre 1.", 2.8); self.vider()
        # 5. synthèse
        z = VGroup(*[Text(s, font_size=40) for s in ("Un grand gain peut coûter trop de ressources.", "On compare le gain à la valeur de ce qu'il utilise.", "Ces prix prouvent aussi que 220 est le maximum.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for m in z: self.play(FadeIn(m, run_time=.6)); self.wait(1.2)
        self.play(FadeIn(Text("OPTIM. Programmation linéaire, chapitre 1. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
