"""Ne calculer que l'utile (chapitre 5).   manim -qh --fps 30 LIN_05_ANI.py Utile
Données fictives du chapitre : le tableau complet de la conserverie, puis le petit tableau du simplexe révisé."""
import sys
from pathlib import Path
import numpy as np
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_01 import A, B, G
from figures_05 import revise
FOND, TEXTE, GRIS, DOM, OPT, ROUGE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2D21B", "#F2A08F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
L = revise(A, B, G); GAIN = [int(sum(u * v for u, v in zip(e[3], B))) for e in L]; assert GAIN == [0, 180, 210, 220]
N = ("jus", "concentré", "sauce", "tomates", "cuisson", "boîtes")
f_ = lambda v: f"{float(v):g}".replace(".", ",").replace("-", "−")
W, H = 1.12, .74
class Utile(Scene):
    def dire(self, s, t=2.2):
        n = Text(s, font_size=32).to_edge(DOWN, buff=.35)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def case(self, x, y, s, c, o=.3, gras=False): return VGroup(Rectangle(width=W - .07, height=H - .07, stroke_width=0, fill_color=c, fill_opacity=o).move_to([x, y, 0]), Text(s, font_size=25, weight=SEMIBOLD if gras else NORMAL).move_to([x, y, 0]))
    def petit(self, k, fin=False):
        """Le petit tableau de l'étape k : l'inverse, le plan, et les prix sur la dernière ligne."""
        base, V, x, y, *_ = L[k]; g = VGroup()
        for i in range(3):
            g.add(Text(N[base[i]] if base[i] < 3 else "reste : " + N[base[i]], font_size=21, color=GRIS).move_to([-4.35, 1.35 - H * i, 0], aligned_edge=RIGHT)); g.add(*[self.case(-3.7 + W * j, 1.35 - H * i, f_(V[i][j]), DOM) for j in range(3)], self.case(-3.7 + W * 3.12, 1.35 - H * i, f_(x[i]), GRIS, .22, True))
        g.add(Text("prix", font_size=21, color=GRIS).move_to([-4.35, 1.35 - H * 3.15, 0], aligned_edge=RIGHT), *[self.case(-3.7 + W * j, 1.35 - H * 3.15, f_(y[j]), DOM, .6, True) for j in range(3)]); return g
    def droite(self, k):
        r = L[k][4]; g = VGroup(Text("gain net d'un lot", font_size=24, color=GRIS).move_to([4.2, 2.15, 0]))
        for i in range(3):
            v = r[i]; m = i == L[k][5]; g.add(Text(N[i], font_size=28).move_to([4.0, 1.35 - .74 * i, 0], aligned_edge=RIGHT), Text(("+" if v > 0 else "") + f_(v), font_size=31, weight=SEMIBOLD, color=OPT if m else TEXTE if v <= 0 else DOM).move_to([4.4, 1.35 - .74 * i, 0], aligned_edge=LEFT))
        g.add(VGroup(Text("gain", font_size=25, color=GRIS), Text(str(GAIN[k]), font_size=46, weight=SEMIBOLD, color=OPT if k == 3 else TEXTE)).arrange(RIGHT, buff=.3).move_to([4.2, -1.2, 0])); return g
    def construct(self):
        a = Text("Peut-on ne calculer que l'utile ?", font_size=46, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.4); self.dire("À chaque pas, le simplexe recopie tout son tableau.", 2.2); self.play(FadeOut(a, self.ph)); self.ph = None
        T = [[*A[i], *[int(i == j) for j in range(3)], B[i]] for i in range(3)] + [[*G, 0, 0, 0, 0]]; X = lambda j: -3.6 + W * j; Y = lambda i: 1.5 - H * i
        C = [[self.case(X(j), Y(i), f_(T[i][j]), GRIS, .22) for i in range(4)] for j in range(7)]; tete = [Text(q, font_size=19, color=GRIS).move_to([X(j), Y(-1) - .12, 0]) for j, q in enumerate((*N, "plan"))]
        self.play(FadeIn(*[c for q in C for c in q], *tete), run_time=1); self.dire("Voici le tableau de départ : trois produits, trois ressources.", 2.4)
        self.play(*[c[0].animate.set_fill(ROUGE, .55) for c in C[1]], run_time=.7); self.dire("Le concentré entre. On ne regarde que sa colonne.", 2.3)
        self.play(*[c[0].animate.set_fill(DOM, .4) for j in (3, 4, 5, 6) for c in C[j]], run_time=.7); self.dire("On garde ces colonnes : elles permettent de tout retrouver.", 2.5)
        self.play(*[c.animate.set_opacity(.08) for j in (0, 2) for c in C[j]], *[tete[j].animate.set_opacity(.15) for j in (0, 2)], run_time=.7); self.dire("Les autres, on s'en passe.", 1.8)
        self.play(FadeOut(*[c for q in C for c in q], *tete), run_time=.6); et = VGroup(*[Text(q, font_size=20, color=GRIS).move_to([-3.7 + W * j, 2.0, 0]) for j, q in zip((0, 1, 2, 3.12), (*N[3:], "plan"))])
        p, d = self.petit(0), self.droite(0); self.play(FadeIn(p, et, d), run_time=.8); self.dire("Au départ, les ressources n'ont pas encore de prix.", 2.3); S = ("Les tomates valent 4,5. La sauce rapporte encore 1,5.", "Maintenant, c'est la cuisson qui a un prix. Le jus entre.", "Les prix sont 2, 2 et 0. Plus rien ne rapporte.")
        for k in (1, 2, 3): q, e = self.petit(k), self.droite(k); self.play(FadeOut(p, d), FadeIn(q, e), run_time=.8); p, d = q, e; self.dire(S[k - 1], 2.9)
        self.dire("Même chemin, même gain, avec moins de nombres.", 2.4); self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(s, font_size=36) for s in ("Une usine : 50 ressources, 5 000 produits.", "Tableau complet : 257 601 multiplications par pas.", "Simplexe révisé : 22 801, grâce aux zéros.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for m in z: self.play(FadeIn(m, run_time=.6)); self.wait(1.4)
        self.play(FadeIn(Text("OPTIM. Programmation linéaire, chapitre 5. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
