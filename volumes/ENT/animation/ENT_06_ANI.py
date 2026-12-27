"""Que faire avec dix millions ? (chapitre 6).   manim -qh --fps 30 ENT_06_ANI.py Tableau
Données fictives du chapitre."""
import sys
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_06 import COUT, GAINS, relire, tableau
FOND, TEXTE, GRIS, DOM, ROUGE, JAUNE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2A08F", "#F2D21F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
T = tableau(); CHOIX, CASES = relire(T); assert T[-1][-1] == 47 and CHOIX == [0, 1, 3]
X = lambda b: -2.35 + .87 * b
Y = lambda k: 1.75 - .72 * k
class Tableau(Scene):
    def dire(self, s, t=2):
        n = Text(s, font_size=32).to_edge(DOWN, buff=.35)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def cadre(self, k, b, c=DOM): return Rectangle(width=.78, height=.6, stroke_color=c, stroke_width=4).move_to([X(b), Y(k), 0])
    def construct(self):
        a = Text("Que faire avec dix millions ?", font_size=48, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.1); self.dire("Une commune a cinq projets et 10 millions.", 1.8); self.play(FadeOut(a, self.ph)); self.ph = None
        E = VGroup(Text("budget", font_size=24, color=GRIS).move_to([X(5), 3.1, 0]), *[Text(str(b), font_size=26, weight=SEMIBOLD).move_to([X(b), 2.55, 0]) for b in range(11)], Line([-6.7, 2.2, 0], [6.75, 2.2, 0], color=GRIS, stroke_width=2)); L = VGroup(Text("aucun projet", font_size=24).move_to([-6.7, Y(0), 0], aligned_edge=LEFT), *[Text(f"P{k + 1}   coût {COUT[k]}, gain {GAINS[k]}", font_size=24).move_to([-6.7, Y(k + 1), 0], aligned_edge=LEFT) for k in range(5)])
        self.play(FadeIn(E), FadeIn(L[0]), run_time=.8); N = [[Text(str(v), font_size=26, color=GRIS).move_to([X(b), Y(k), 0]) for b, v in enumerate(l)] for k, l in enumerate(T)]; self.play(FadeIn(VGroup(*N[0])), run_time=.5); self.dire("Pour chaque budget, on garde le meilleur gain.", 1.8)
        for k, s in enumerate(("P1 coûte 2 et gagne 14.", "On ajoute P2. Avec 4 millions, on prend les deux.", "On ajoute P3.", "On ajoute P4.", "On ajoute P5."), 1):
            self.dire(s, .2); self.play(FadeIn(L[k]), run_time=.4)
            if k in (3, 4):
                b = 8 if k == 3 else 10; self.play(LaggedStart(*[FadeIn(n) for n in N[k][:b]], lag_ratio=.06), run_time=.8); u, v = self.cadre(k - 1, b, ROUGE), self.cadre(k - 1, b - COUT[k - 1], DOM); self.play(Create(u), run_time=.4); self.dire(f"Budget {b}, sans P{k} : {T[k - 1][b]}.", 1.1); self.play(Create(v), run_time=.4); self.dire(f"Avec P{k} : {T[k - 1][b - COUT[k - 1]]} + {GAINS[k - 1]} = {T[k][b]}. C'est mieux.", 1.7); self.play(FadeIn(VGroup(*N[k][b:])), FadeOut(u), FadeOut(v), run_time=.5)
            else: self.play(LaggedStart(*[FadeIn(n) for n in N[k]], lag_ratio=.06), run_time=.9)
        o = Rectangle(width=.78, height=.6, stroke_width=0, fill_color=JAUNE, fill_opacity=1).move_to([X(10), Y(5), 0]); n = Text("47", font_size=26, weight=SEMIBOLD, color=FOND).move_to(o); self.play(FadeIn(o), FadeIn(n)); self.dire("La dernière case donne le meilleur gain : 47.", 2)
        self.dire("On relit de bas en haut. Quels projets prend-on ?", 1.3); D = {5: "Sans P5, on a aussi 47. On le refuse.", 4: "Sans P4, on a 43. On le garde. Il reste 4 millions.", 3: "Sans P3, on a aussi 26. On le refuse.", 2: "Sans P2, on a 14. On le garde.", 1: "Et l'on garde P1."}
        for k, b in CASES[:-1]:
            c = self.cadre(k, b, DOM if k - 1 in CHOIX else GRIS); self.play(Create(c), L[k].animate.set_color(DOM if k - 1 in CHOIX else GRIS), run_time=.5); self.dire(D[k], 1.4)
        self.dire("On finance P1, P2 et P4. Tout le budget est utilisé.", 2.6)
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(q, font_size=34) for q in ("On ajoute les projets un par un.", "On compare : avec le projet, ou sans lui.", "Puis on relit le tableau.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for q in z: self.play(FadeIn(q, run_time=.6)); self.wait(1.2)
        self.play(FadeIn(Text("OPTIM. Programmation en nombres entiers, chapitre 6. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
