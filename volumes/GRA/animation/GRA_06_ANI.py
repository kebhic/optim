"""Trois usines, quatre villes (chapitre 6).   manim -qh --fps 30 GRA_06_ANI.py Usines
Données fictives du chapitre."""
import sys
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_06 import COUT, DEMANDE, MEILLEUR, OFFRE, TOURS, cout
FOND, TEXTE, GRIS, DOM, ROUGE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2A08F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
assert [cout(t[0]) for t in TOURS] == [440, 320] and cout(MEILLEUR) == 310
L, H, X0, Y0 = 1.75, 1.15, -4.6, 2.25
class Usines(Scene):
    def dire(self, s, t=2.2):
        n = Text(s, font_size=32).to_edge(DOWN, buff=.3)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def c(self, i, j, dx=0, dy=0): return np.array([X0 + L * (j + .5) + dx, Y0 - H * (i + .5) + dy, 0])
    def q(self, z, v): return Text(str(v), font_size=36, weight=SEMIBOLD).move_to(self.c(*z, -.15, -.08))
    def construct(self):
        a = Text("Quelle usine pour quelle ville ?", font_size=44, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.3); self.dire("Trois usines, quatre villes. Chaque route a un prix.", 2); self.play(FadeOut(a, self.ph)); self.ph = None
        g = VGroup(*[Rectangle(width=L, height=H, stroke_width=2, stroke_color=GRIS).move_to(self.c(i, j)) for i in range(3) for j in range(4)]); p = VGroup(*[Text(str(COUT[i][j]), font_size=22, color=GRIS).move_to(self.c(i, j, L / 2 - .22, H / 2 - .22)) for i in range(3) for j in range(4)])
        e = VGroup(*[Text(f"Ville {j + 1}", font_size=25, weight=SEMIBOLD).move_to([X0 + L * (j + .5), Y0 + .3, 0]) for j in range(4)], *[Text("ABC"[i], font_size=32, weight=SEMIBOLD).move_to([X0 - .4, Y0 - H * (i + .5), 0]) for i in range(3)], *[Text(str(v), font_size=26, color=GRIS).move_to([X0 + 4 * L + .45, Y0 - H * (i + .5), 0]) for i, v in enumerate(OFFRE)], *[Text(str(v), font_size=26, color=GRIS).move_to([X0 + L * (j + .5), Y0 - 3 * H - .3, 0]) for j, v in enumerate(DEMANDE)])
        self.play(Create(g), FadeIn(e), run_time=1.6); self.play(FadeIn(p), run_time=.6); self.dire("En petit, le prix d'une tonne. Au bord, l'offre et la demande.", 2.4)
        self.dire("On remplit d'abord sans regarder les prix.", .3); N = {}; k = Text("Coût : 0", font_size=34, weight=SEMIBOLD).move_to([5.2, 1.9, 0]); self.play(FadeIn(k)); s = 0
        for z, v in TOURS[0][0].items(): N[z] = self.q(z, v); s += v * COUT[z[0]][z[1]]; n = Text(f"Coût : {s}", font_size=34, weight=SEMIBOLD).move_to(k); self.play(FadeIn(N[z], scale=1.4), FadeOut(k), FadeIn(n), run_time=.5); k = n
        self.wait(1)
        TXT = [("A peut livrer la ville 4 pour 4 seulement. On ouvre cette route.", "On tourne sur un cycle : plus, moins, plus, moins."), ("Il reste une occasion : C vers la ville 2.", "Encore un cycle. On déplace 10 tonnes.")]
        for u, (x, z0, ec, T, v) in enumerate(TOURS):
            self.dire(TXT[u][0], 1.6); f = {z: Rectangle(width=L, height=H, stroke_width=0, fill_color=ROUGE if m % 2 else DOM, fill_opacity=.28).move_to(self.c(*z)).set_z_index(-1) for m, z in enumerate(T)}; sg = {z: Text("−" if m % 2 else "+", font_size=40, weight=BOLD, color=ROUGE if m % 2 else DOM).move_to(self.c(*z, L / 2 - .25, -.25)) for m, z in enumerate(T)}
            self.play(FadeIn(f[z0]), FadeIn(sg[z0]), run_time=.6); self.dire(TXT[u][1], .3)
            for z in T[1:]: self.play(FadeIn(f[z]), FadeIn(sg[z]), run_time=.5)
            y = TOURS[u + 1][0] if u + 1 < len(TOURS) else MEILLEUR; A = []
            for z in T:
                if z in N: A.append(FadeOut(N.pop(z)))
                if z in y: N[z] = self.q(z, y[z]); A.append(FadeIn(N[z], scale=1.3))
            n = Text(f"Coût : {cout(y)}", font_size=34, weight=SEMIBOLD).move_to(k); self.play(*A, FadeOut(k), FadeIn(n), run_time=1); k = n; self.wait(1); self.play(*[FadeOut(m) for m in (*f.values(), *sg.values())], run_time=.4)
        self.dire("Aucune autre route ne fait gagner. Le meilleur plan coûte 310.", 2.8)
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(q, font_size=34) for q in ("On part d'un premier plan, puis on l'améliore.", "Pour ouvrir une route, on tourne sur un cycle.", "On s'arrête quand aucune route ne fait gagner.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for q in z: self.play(FadeIn(q, run_time=.6)); self.wait(1.3)
        self.play(FadeIn(Text("OPTIM. Graphes, flots et réseaux, chapitre 6. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
