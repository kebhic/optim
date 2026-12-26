"""Le planning du magasin : de 15,33 à 16 employés (chapitre 9).   manim -qh --fps 30 LIN_09_ANI.py Planning
Données fictives du chapitre. Les barres sont les présents, les traits sont les besoins."""
import sys
from pathlib import Path
import numpy as np
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_09 import JOURS, BESOIN, PLAN, presents
FOND, TEXTE, GRIS, DOM, OPT, ROUGE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2D21B", "#F2A08F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
HAUT = (1, 3, 0, 5, 0, 5, 4); assert all(p >= b for p, b in zip(presents(HAUT), BESOIN)) and sum(HAUT) == 18 and sum(PLAN) == 16 and sum(BESOIN[k] for k in (0, 1, 3, 5)) == 46
X = lambda k: -4.2 + 1.4 * k
Y0, U = -2.2, .235
class Planning(Scene):
    def dire(self, s, t=2.2):
        n = Text(s, font_size=32).to_edge(DOWN, buff=.35)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def barres(self, x):
        P = presents(x); return VGroup(*[Rectangle(width=.86, height=max(p * U, .01), stroke_width=0, fill_color=DOM if p >= b else ROUGE, fill_opacity=.85).move_to([X(k), Y0, 0], aligned_edge=DOWN) for k, (p, b) in enumerate(zip(P, BESOIN))])
    def nombres(self, x): return VGroup(*[Text(str(p), font_size=26, weight=SEMIBOLD).move_to([X(k), Y0 + max(p, b) * U + .27, 0]) for k, (p, b) in enumerate(zip(presents(x), BESOIN))])
    def total(self, s, c=TEXTE): return VGroup(Text(s, font_size=46, weight=SEMIBOLD, color=c), Text("employés", font_size=28, color=GRIS)).arrange(RIGHT, buff=.25, aligned_edge=DOWN).to_edge(UP, buff=.4)
    def construct(self):
        a = Text("Combien d'employés faut-il ?", font_size=46, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.3); self.dire("Un magasin est ouvert tous les jours.", 1.6); self.play(FadeOut(a, self.ph)); self.ph = None
        sol = Line([-5.1, Y0, 0], [5.1, Y0, 0], color=GRIS, stroke_width=3); J = VGroup(*[Text(j[:3], font_size=26).move_to([X(k), Y0 - .32, 0]) for k, j in enumerate(JOURS)])
        T = VGroup(*[Line([X(k) - .56, Y0 + b * U, 0], [X(k) + .56, Y0 + b * U, 0], color=TEXTE, stroke_width=6) for k, b in enumerate(BESOIN)]); N = VGroup(*[Text(str(b), font_size=26, weight=SEMIBOLD).move_to([X(k), Y0 + b * U + .27, 0]) for k, b in enumerate(BESOIN)])
        self.play(FadeIn(sol, J), LaggedStart(*[FadeIn(q) for q in T], lag_ratio=.12), LaggedStart(*[FadeIn(q) for q in N], lag_ratio=.12), run_time=1.6); self.dire("Les traits montrent combien de personnes il faut chaque jour.", 2)
        s = VGroup(*[Rectangle(width=.86, height=U * 1.2, stroke_width=0, fill_color=DOM).move_to([X(k), Y0 + .16, 0]) for k in range(1, 6)]); self.play(LaggedStart(*[FadeIn(q) for q in s], lag_ratio=.3), run_time=1.4); self.dire("Chacun travaille cinq jours de suite, puis se repose deux jours.", 2.4); self.play(FadeOut(s), run_time=.4)
        t = self.total("15,33", ROUGE); self.play(FadeIn(t)); self.dire("Le programme linéaire répond 15,33 : impossible à embaucher.", 2.6)
        self.dire("On arrondit chaque nombre vers le haut.", .3); x = [0] * 7; B = self.barres(x); self.add(B); self.bring_to_front(T); self.play(FadeOut(N, t), run_time=.3); t = self.total("0"); self.add(t)
        for k, v in enumerate(HAUT):
            if not v: continue
            x[k] = v; C, u = self.barres(x), self.total(str(sum(x))); self.remove(t); self.add(u); t = u; self.play(Transform(B, C), run_time=.75); self.bring_to_front(T)
        n = self.nombres(x); self.play(FadeIn(n), run_time=.4); self.dire("Avec 18 personnes, tout est couvert. Mais il y en a trop partout.", 2.4)
        self.dire("On enlève deux personnes qui commencent le dimanche.", .4)
        for v in (3, 2):
            x[6] = v; C, u, m = self.barres(x), self.total(str(sum(x)), OPT if v == 2 else TEXTE), self.nombres(x); self.remove(t, n); self.add(u, m); t, n = u, m; self.play(Transform(B, C), run_time=.8); self.bring_to_front(T); self.wait(.3)
        assert tuple(x) == PLAN; self.dire("16 personnes suffisent. Peut-on descendre à 15 ?", 2.4)
        cle = (0, 1, 3, 5); N = VGroup(*[Text(str(v), font_size=30 if k in cle else 26, weight=SEMIBOLD, color=TEXTE if k in cle else GRIS).move_to([X(k), Y0 + v * U + .3, 0]) for k, v in enumerate(BESOIN)])
        self.play(FadeOut(B, n, t), *[T[k].animate.set_opacity(.35) for k in range(7) if k not in cle], *[N[k].animate.set_opacity(.35) for k in range(7) if k not in cle], *[FadeIn(N[k]) for k in cle], run_time=.7)
        c = VGroup(*[Rectangle(width=.86, height=BESOIN[k] * U, stroke_width=0, fill_color=DOM, fill_opacity=.45).move_to([X(k), Y0, 0], aligned_edge=DOWN) for k in cle]); self.play(LaggedStart(*[FadeIn(q) for q in c], lag_ratio=.2), run_time=.9); self.bring_to_front(T)
        e = Text("13 + 11 + 11 + 11 = 46 présences", font_size=36, weight=SEMIBOLD).to_edge(UP, buff=.45); self.play(FadeIn(e)); self.dire("Regardons seulement quatre jours. Ils demandent 46 présences.", 2.6)
        self.dire("Avec deux jours de repos de suite, chacun en couvre trois au plus.", 2.8)
        g = Text("15 employés × 3 = 45 présences", font_size=36, weight=SEMIBOLD, color=ROUGE).to_edge(UP, buff=.45); self.play(FadeOut(e, run_time=.25)); self.play(FadeIn(g)); self.dire("Avec 15 employés, il manque une présence. La réponse est 16.", 3)
        self.play(*[FadeOut(q) for q in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(q, font_size=34) for q in ("Arrondir n'est pas résoudre.", "Le programme linéaire donne une limite sûre.", "Un planning qui atteint la limite est le meilleur.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for q in z: self.play(FadeIn(q, run_time=.6)); self.wait(1.3)
        self.play(FadeIn(Text("OPTIM. Programmation linéaire, chapitre 9. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
