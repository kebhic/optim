"""Des tangentes sous une courbe (chapitre 10).   manim -qh --fps 30 ENT_10_ANI.py Tangentes
Données fictives du chapitre."""
import sys
from fractions import Fraction as F
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_10 import f_ac, kelley
FOND, TEXTE, GRIS, DOM, ROUGE, JAUNE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2A08F", "#F2D21F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
D_ = lambda p: F(2, 5) * p - 14
J, T = kelley(f_ac, D_, 0, 40); assert [int(z) for z, _, _ in J] == [460, 740, 760, 770, 775]
X = lambda p: -5.4 + .225 * float(p)
Y = lambda v: -2.1 + .0082 * (float(v) - 440)
class Tangentes(Scene):
    def dire(self, s, t=2):
        n = Text(s, font_size=32).to_edge(DOWN, buff=.35)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def droite(self, t0):
        g = lambda p: f_ac(t0) + D_(t0) * (p - t0); P = [F(k, 4) for k in range(161)]; P = [p for p in P if 442 <= g(p) <= 1030]; return Line([X(P[0]), Y(g(P[0])), 0], [X(P[-1]), Y(g(P[-1])), 0], color=ROUGE, stroke_width=3)
    def tableau(self, n, z, v, fin=0):
        a = Text("limite", font_size=26, color=GRIS).move_to([5.5, 2.7, 0]); b = Text(str(z), font_size=46, weight=SEMIBOLD, color=FOND if fin else ROUGE).move_to([5.5, 2.05, 0]); c = Text("meilleur coût", font_size=26, color=GRIS).move_to([5.5, .9, 0]); d = Text(str(v), font_size=46, weight=SEMIBOLD, color=FOND if fin else DOM).move_to([5.5, .25, 0])
        return VGroup(a, *([Rectangle(width=1.6, height=.8, stroke_width=0, fill_color=JAUNE, fill_opacity=1).move_to(b)] if fin else []), b, c, *([Rectangle(width=1.6, height=.8, stroke_width=0, fill_color=JAUNE, fill_opacity=1).move_to(d)] if fin else []), d)
    def construct(self):
        a = Text("Des tangentes sous une courbe", font_size=46, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.1); self.dire("Deux centrales, A et C, fournissent 60 mégawatts.", 1.8); self.play(FadeOut(a, self.ph)); self.ph = None
        O = VGroup(Line([X(0), Y(440), 0], [X(40) + .2, Y(440), 0], color=GRIS, stroke_width=2), *[Text(str(p), font_size=22, color=GRIS).move_to([X(p), Y(440) - .25, 0]) for p in (0, 10, 20, 30, 40)], Text("puissance de A", font_size=22, color=GRIS).move_to([X(20), Y(440) - .62, 0])); C = VMobject(stroke_color=DOM, stroke_width=5).set_points_smoothly([[X(p), Y(f_ac(p)), 0] for p in range(0, 41, 2)])
        self.play(FadeIn(O), run_time=.6); self.play(Create(C), run_time=1.4); self.dire("La courbe donne le coût total. Où est son point le plus bas ?", 2.2); g = self.droite(F(0)); self.play(Create(g), run_time=.8); self.dire("Ici, une tangente est toujours sous la courbe.", 2)
        k, m, G, v0 = None, None, [g], 10 ** 9; S = ("Son point le plus bas est une limite : 460.", "Deux tangentes : la limite monte à 740.", "Trois tangentes : 760.", "Quatre tangentes : 770.", "Cinq tangentes : 775.")
        for n, ((z, x, v), t0) in enumerate(zip(J, T)):
            if n:
                h = self.droite(t0); self.play(Create(h), *[q.animate.set_stroke(opacity=.45) for q in G], run_time=.7); G.append(h)
            v0 = min(v0, v); b = Dot([X(x), Y(z), 0], color=ROUGE, radius=.1); e = Dot([X(x), Y(v), 0], color=DOM, radius=.1); r = DashedLine(b.get_center(), e.get_center(), color=TEXTE, stroke_width=2) if v > z else VGroup(); w = self.tableau(n, z, v0, z == v0)
            self.play(*([FadeOut(m)] if m else []), FadeIn(b), *([FadeOut(k)] if k else []), FadeIn(w), run_time=.6); k = w; self.dire(S[n], 1.5 if n else 2)
            if v > z:
                self.play(Create(r) if v > z else Wait(.1), FadeIn(e), run_time=.5)
                if n < 2: self.dire(("On monte sur la courbe, et l'on ajoute une tangente ici.", "On recommence.")[n], 1.2)
            m = VGroup(b, e, *([r] if v > z else []))
        self.dire("La limite touche la courbe en 35. C'est le minimum.", 2.8)
        self.play(*[FadeOut(x) for x in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(q, font_size=34) for q in ("Une tangente donne une limite.", "Chaque tangente fait monter la limite.", "Quand elle touche la courbe, c'est fini.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for q in z: self.play(FadeIn(q, run_time=.6)); self.wait(1.2)
        self.play(FadeIn(Text("OPTIM. Programmation en nombres entiers, chapitre 10. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
