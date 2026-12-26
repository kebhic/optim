"""Deux coûts, un creux (chapitre 6).   manim -qh --fps 30 PRJ_06_ANI.py Creux
Données fictives du chapitre."""
import sys
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_06 import G6, H, total
FOND, TEXTE, GRIS, DOM, ROUGE, JAUNE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2A08F", "#F5D21E"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
DS = [18, 17, 16, 15, 14, 13]; assert min(total(), key=total().get) == 15
X = lambda D: -5.2 + 1.45 * (18 - D)
B0 = -2.3
E = .0052
def bloc(D, a, b, c, o=.9): return Rectangle(width=1.05, height=max(.002, (b - a) * E), stroke_width=0, fill_color=c, fill_opacity=o).move_to([X(D), B0 + (a + b) / 2 * E, 0])
class Creux(Scene):
    def dire(self, s, t=2.2):
        n = Text(s, font_size=32).to_edge(DOWN, buff=.3)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def loyer(self, h, t=1.2):
        C = total(h); m = min(C.values()); an = [Transform(self.hv, Text(f"coût d'une semaine : {h}", font_size=26, color=DOM, weight=SEMIBOLD).move_to([4.75, 3.3, 0]))]
        for D in DS:
            o = C[D] == m; an += [Transform(self.S[D], bloc(D, 0, h * D, DOM, 1 if o else .4)), Transform(self.A[D], bloc(D, h * D, C[D], ROUGE, 1 if o else .45)), Transform(self.T[D], Text(str(C[D]), font_size=30, weight=SEMIBOLD if o else NORMAL, color=JAUNE if o else TEXTE).move_to([X(D), B0 + C[D] * E + .28, 0]))]
        self.play(*an, run_time=t)
    def construct(self):
        a = Text("Quelle est la durée la moins chère ?", font_size=46, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.3); self.dire("Aller vite coûte cher. Aller lentement aussi.", 1.9); self.play(FadeOut(a, self.ph)); self.ph = None
        C = total(); ax = Line([-6.2, B0, 0], [3.2, B0, 0], color=GRIS); N = VGroup(*[Text(str(D), font_size=28, weight=SEMIBOLD).move_to([X(D), B0 - .3, 0]) for D in DS])
        self.S = {D: bloc(D, 0, H * D, DOM) for D in DS}; self.A = {D: bloc(D, H * D, C[D], ROUGE) for D in DS}; self.T = {D: Text(str(H * D), font_size=30).move_to([X(D), B0 + H * D * E + .28, 0]) for D in DS}
        self.hv = Text(f"coût d'une semaine : {H}", font_size=26, color=DOM, weight=SEMIBOLD).move_to([4.75, 3.3, 0]); ac = Text("accélération", font_size=26, color=ROUGE, weight=SEMIBOLD).move_to([4.75, 2.75, 0])
        self.play(Create(ax), FadeIn(N)); self.dire("Chaque semaine coûte 48 : le local et le chef de projet.", .3); self.play(FadeIn(self.hv), LaggedStart(*[GrowFromEdge(self.S[D], DOWN) for D in DS], lag_ratio=.12), run_time=1.4); self.play(*[FadeIn(t) for t in self.T.values()]); self.wait(1.4)
        self.dire("Mais pour finir plus tôt, il faut payer l'accélération.", .3); self.play(FadeIn(ac), LaggedStart(*[GrowFromEdge(self.A[D], DOWN) for D in DS if G6[D]], lag_ratio=.15), *[Transform(self.T[D], Text(str(C[D]), font_size=30).move_to([X(D), B0 + C[D] * E + .28, 0])) for D in DS], run_time=1.6); self.wait(1.6)
        self.dire("Le total descend, puis il remonte.", 1.5); fl = Triangle(color=JAUNE, fill_opacity=1).scale(.13).rotate(PI).move_to([X(18), B0 + C[18] * E + .72, 0]); self.play(FadeIn(fl))
        self.dire("Avançons semaine par semaine.", 1); q = None
        for D in (17, 16, 15):
            p = G6[D] - G6[D + 1]; r = VGroup(Text(f"elle coûte {p}", font_size=30, color=ROUGE), Text(f"elle économise {H}", font_size=30, color=DOM), Text("on continue", font_size=30, weight=SEMIBOLD)).arrange(DOWN, buff=.25).move_to([4.9, .7, 0]); an = [fl.animate.move_to([X(D), B0 + C[D] * E + .72, 0])]
            self.play(*([FadeOut(q)] if q else []), FadeIn(r), run_time=.45); self.wait(.7); self.play(*an, run_time=.6); self.wait(.4); q = r
        r = VGroup(Text("elle coûte 50", font_size=30, color=ROUGE), Text(f"elle économise {H}", font_size=30, color=DOM), Text("on s'arrête", font_size=30, weight=SEMIBOLD, color=JAUNE)).arrange(DOWN, buff=.25).move_to([4.9, .7, 0]); self.play(FadeOut(q), FadeIn(r), run_time=.45); self.dire("La meilleure durée est de 15 semaines, pour 825.", 2.3); self.play(FadeOut(r, fl), run_time=.4)
        self.dire("Et si le loyer change ?", .4); self.loyer(48, .4); self.loyer(35); self.dire("Avec 35, on peut prendre son temps : 16 semaines.", 1.9); self.loyer(55); self.dire("Avec 55, il faut se presser : 14 semaines.", 1.9)
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(s, font_size=34) for s in ("On additionne le coût des semaines et l'accélération.", "On avance tant que la semaine suivante est rentable.", "Plus une semaine coûte cher, plus on se presse.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for s in z: self.play(FadeIn(s, run_time=.6)); self.wait(1.3)
        self.play(FadeIn(Text("OPTIM. Gestion de projet, chapitre 6. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
