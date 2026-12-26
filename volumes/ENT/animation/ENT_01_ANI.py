"""Ouvrir ou fermer ? (chapitre 1).   manim -qh --fps 30 ENT_01_ANI.py Depots
Données fictives du chapitre."""
import sys
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_01 import LIVRER, OUVRIR, cout, meilleur, qui
FOND, TEXTE, GRIS, DOM, ROUGE, JAUNE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2A08F", "#F2D21F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
assert [cout(S)[0] for S in ((0,), (0, 3), (2, 3), (0, 1, 2, 3))] == [39, 38, 37, 54] and meilleur()[:2] == (37, (2, 3))
class Depots(Scene):
    def dire(self, s, t=2.2):
        n = Text(s, font_size=32).to_edge(DOWN, buff=.35)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def boite(self, i, o):
        c = Rectangle(width=1.15, height=.85, stroke_width=0 if o else 3, stroke_color=GRIS, fill_color=DOM, fill_opacity=1 if o else 0); return VGroup(c, Text(f"D{i + 1}", font_size=30, weight=SEMIBOLD, color=FOND if o else GRIS)).move_to(self.A[i]).set_z_index(3)
    def routes(self, S):
        g = VGroup()
        for j, i in enumerate(qui(S)):
            a, b = self.A[i] + RIGHT * .58, self.B[j] + LEFT * .36; w = .5 if S == (2, 3) and j == 4 else .74; n = Text(str(LIVRER[i][j]), font_size=25, weight=SEMIBOLD); f = BackgroundRectangle(n, color=FOND, fill_opacity=1, buff=.07); g.add(Line(a, b, color=DOM, stroke_width=6).set_z_index(0), VGroup(f, n).move_to(a + (b - a) * w).set_z_index(2))
        return g
    def compte(self, S, c=TEXTE):
        T, o, d = cout(S); n = VGroup(Text(f"Ouvrir : {o}", font_size=32), Text(f"Livrer : {d}", font_size=32), Text(f"Total : {T}", font_size=40, weight=BOLD, color=c)).arrange(DOWN, buff=.35, aligned_edge=LEFT).move_to([4.7, .9, 0]); a = [FadeIn(n)]
        if getattr(self, "k", None): a.append(FadeOut(self.k))
        self.k = n; return a
    def aller(self, S, c=TEXTE):
        G = {i: self.boite(i, i in S) for i in range(4)}; r = self.routes(S); a = [FadeOut(self.G[i]) for i in G] + [FadeIn(b) for b in G.values()]
        if getattr(self, "r", None): a.append(FadeOut(self.r))
        self.G, self.r = G, r; self.play(*a, FadeIn(r), *self.compte(S, c), run_time=1.1)
    def construct(self):
        a = Text("Ouvrir ou fermer ?", font_size=48, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.1); self.dire("Une coopérative livre six communes. Quels dépôts ouvrir ?", 2.2); self.play(FadeOut(a, self.ph)); self.ph = None
        self.A = {i: np.array([-4.6, 2.6 - 1.45 * i, 0]) for i in range(4)}; self.B = {j: np.array([1.1, 3.05 - 1.04 * j, 0]) for j in range(6)}
        V = VGroup(*[VGroup(Circle(radius=.36, stroke_width=0, fill_color=TEXTE, fill_opacity=1), Text(f"C{j + 1}", font_size=24, weight=SEMIBOLD, color=FOND)).move_to(p).set_z_index(3) for j, p in self.B.items()]); self.G = {i: self.boite(i, False) for i in range(4)}; F = VGroup(*[Text(str(f), font_size=28, color=GRIS).move_to(self.A[i] + LEFT * 1.05) for i, f in enumerate(OUVRIR)])
        self.play(FadeIn(V), *[FadeIn(b) for b in self.G.values()], run_time=1); self.play(FadeIn(F)); self.dire("À gauche, le prix d'ouverture de chaque dépôt.", 2)
        self.dire("On ouvre D1. Il livre tout le monde.", .3); self.aller((0,)); self.wait(1.6)
        self.dire("On ouvre aussi D4. Chacun prend le moins cher.", .3); self.aller((0, 3)); self.wait(1.8); self.dire("Ouvrir coûte plus. Mais livrer coûte beaucoup moins.", 2.2)
        self.dire("Et si l'on ouvre tout ?", .3); self.aller((0, 1, 2, 3), ROUGE); self.wait(1.4); self.dire("Livrer coûte peu, mais ouvrir coûte trop cher.", 2.2)
        self.dire("Le meilleur choix : D3 et D4.", .3); self.aller((2, 3), JAUNE); self.wait(2); self.dire("D1 était le meilleur seul. Il n'est plus là.", 2.6)
        self.dire("Une règle arrive : pas D3 et D4 ensemble.", .8); self.aller((0, 3)); self.wait(.8); self.dire("On passe de 37 à 38. La règle coûte 1 million par an.", 2.8)
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(q, font_size=34) for q in ("Une décision « oui ou non » devient 1 ou 0.", "On compare les groupes, et non les dépôts un par un.", "Une règle a un prix.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for q in z: self.play(FadeIn(q, run_time=.6)); self.wait(1.3)
        self.play(FadeIn(Text("OPTIM. Programmation en nombres entiers, chapitre 1. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
