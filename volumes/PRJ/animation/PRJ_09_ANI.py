"""Six projets à ranger dans un budget (chapitre 9).   manim -qh --fps 30 PRJ_09_ANI.py Budget
Données fictives du chapitre."""
import sys
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_09 import COUT, NOMS9, VALEUR, meilleurs, remplir, somme
FOND, TEXTE, GRIS, DOM, ROUGE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2A08F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
RAP, VAL, MIEUX, PLUS = remplir(100, lambda i: VALEUR[i] / COUT[i])[0], remplir(100, VALEUR.get)[0], meilleurs()[1][0], meilleurs(110)[1][0]
assert (RAP, VAL, MIEUX, PLUS) == ("RMTB", "PTR", "STM", "STMR")
E, X0, YB = .1, -5.7, -1.75
class Budget(Scene):
    def dire(self, s, t=2.2):
        n = Text(s, font_size=32).to_edge(DOWN, buff=.3)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def bloc(self, i):
        w = E * COUT[i]; r = Rectangle(width=w - .05, height=1, stroke_width=0, fill_color=DOM, fill_opacity=.9); n = Text(NOMS9[i] if COUT[i] >= 40 else i, font_size=26, color=FOND, weight=SEMIBOLD).shift(UP * .2)
        return VGroup(r, n, Text(str(VALEUR[i]), font_size=24, color=FOND).shift(DOWN * .24))
    def total(self, v): return Text(f"Valeur : {v}", font_size=38, weight=SEMIBOLD).move_to([X0 + 1.5, YB + 1.25, 0])
    def ranger(self, s, t=.7):
        k = v = 0
        for i in s: v += VALEUR[i]; self.play(self.b[i].animate.move_to([X0 + E * (k + COUT[i] / 2), YB, 0]), Transform(self.v, self.total(v)), run_time=t); k += COUT[i]
    def rendre(self): self.play(*[self.b[i].animate.move_to(self.p[i]) for i in self.b], Transform(self.v, self.total(0)), run_time=.9)
    def construct(self):
        a = Text("Quels projets faut-il garder ?", font_size=46, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.3); self.dire("La mairie a 100 millions de dinars, et six demandes.", 2); self.play(FadeOut(a, self.ph)); self.ph = None
        self.b = {i: self.bloc(i) for i in COUT}; self.p = {}
        for y, s in ((3.05, "SPR"), (1.65, "TBM")):
            k = X0
            for i in s: self.p[i] = [k + E * COUT[i] / 2, y, 0]; self.b[i].move_to(self.p[i]); k += E * COUT[i] + .35
        self.play(LaggedStart(*[FadeIn(self.b[i], shift=DOWN * .2) for i in COUT], lag_ratio=.15), FadeIn(Text("B : bibliothèque, M : marché, R : route", font_size=24, color=GRIS).move_to([X0, .75, 0], aligned_edge=LEFT)), run_time=1.6); self.dire("La largeur est le coût. Le nombre est la valeur.", 2.2)
        cadre = lambda B: VGroup(Rectangle(width=E * B, height=1.16, color=GRIS, stroke_width=3).move_to([X0 + E * B / 2, YB, 0]), Text(f"budget : {B}", font_size=26, color=GRIS).move_to([X0 + E * B - .85, YB + .85, 0]))
        self.c = cadre(100); self.v = self.total(0); self.play(FadeIn(self.c, self.v))
        self.dire("Première idée : les meilleurs rapports d'abord.", .5); self.ranger(RAP); vide = Text("10", font_size=34, color=ROUGE, weight=SEMIBOLD).move_to([X0 + 9.5, YB, 0]); self.play(FadeIn(vide)); self.dire("Il reste un trou, et la valeur est 133.", 2); self.play(FadeOut(vide)); self.rendre()
        self.dire("Deuxième idée : les plus grandes valeurs d'abord.", .5); self.ranger(VAL); self.dire("Tout le budget est utilisé. La valeur est 145.", 2); self.rendre()
        self.dire("Le calcul compare tous les choix, sans en oublier.", .5); self.ranger(MIEUX); self.dire("Le meilleur choix vaut 149. Il refuse même la route.", 2.6)
        self.dire("Et avec 10 millions de plus ?", .4); self.play(Transform(self.c, cadre(110)), run_time=.8); self.play(self.b["R"].animate.move_to([X0 + E * 105, YB, 0]), Transform(self.v, self.total(somme(PLUS, VALEUR))), run_time=.9); self.dire("La route revient. La valeur passe à 166.", 2.4)
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(q, font_size=34) for q in ("On ne juge pas un projet tout seul.", "On juge le groupe.", "Si le budget change, on refait tout le choix.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for q in z: self.play(FadeIn(q, run_time=.6)); self.wait(1.3)
        self.play(FadeIn(Text("OPTIM. Gestion de projet, chapitre 9. Données fictives, en millions de dinars.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
