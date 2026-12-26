"""Acheter des semaines, au moindre prix (chapitre 5).   manim -qh --fps 30 PRJ_05_ANI.py Accelerer
Données fictives du chapitre."""
import sys
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_05 import AVANT, DUREE, GAIN, PRIX, court, meilleur, tot, marges
FOND, TEXTE, GRIS, DOM, ROUGE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2A08F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
LET = list(AVANT); BEST = {k: v[0] for k, v in meilleur().items()}; assert BEST == {18: 0, 17: 30, 16: 60, 15: 105, 14: 155, 13: 215}
NOM = dict(A="plans", B="autorisation", C="travaux", D="commande", E="livraison", F="recrutement", G="formation", H="meubles", I="inscriptions", J="visite")
X = lambda v: -2.55 + .342 * v
Y = lambda i: 3.25 - .54 * i
def barre(a, b, i, c, o): return Rectangle(width=max(.001, X(b) - X(a)), height=.38, stroke_width=0, fill_color=c, fill_opacity=o).move_to([(X(a) + X(b)) / 2, Y(i), 0])
class Accelerer(Scene):
    def dire(self, s, t=2.2):
        n = Text(s, font_size=32).to_edge(DOWN, buff=.3)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def aller(self, y, paye, t=1.1):
        d = court(DUREE, y); s, D = tot(d=d); M = marges(d=d)[0]
        dt = Text(f"{D} semaines", font_size=34, weight=SEMIBOLD).move_to([5.4, 2.3, 0]); pr = Text(f"payé : {paye}", font_size=34, color=ROUGE, weight=SEMIBOLD).move_to([5.4, 1.6, 0])
        self.play(*[Transform(self.B[x], barre(s[x], s[x] + d[x], i, ROUGE if y.get(x) else DOM, 1 if not M[x] else .35)) for i, x in enumerate(LET)], Transform(self.fin, Line([X(D), Y(0) + .3, 0], [X(D), Y(9) - .28, 0], color=TEXTE, stroke_width=5)), Transform(self.dt, dt), Transform(self.pr, pr), run_time=t)
    def construct(self):
        a = Text("Comment finir plus tôt ?", font_size=46, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.3); self.dire("Le maire veut ouvrir la crèche après 15 semaines, et non 18.", 1.9); self.play(FadeOut(a, self.ph)); self.ph = None
        s, D = tot(); M = marges()[0]; self.B = {x: barre(s[x], s[x] + DUREE[x], i, DOM, 1 if not M[x] else .35) for i, x in enumerate(LET)}
        N = {x: Text(f"{x}  {NOM[x]}", font_size=24).move_to([0, Y(i), 0]).align_to([-6.7, 0, 0], LEFT) for i, x in enumerate(LET)}; K = {x: Text(str(PRIX[x]) if GAIN[x] else "fixe", font_size=24, color=ROUGE if GAIN[x] else GRIS, weight=SEMIBOLD).move_to([-3.3, Y(i), 0]) for i, x in enumerate(LET)}
        self.fin = Line([X(18), Y(0) + .3, 0], [X(18), Y(9) - .28, 0], color=TEXTE, stroke_width=5); ref = DashedLine([X(18), Y(0) + .3, 0], [X(18), Y(9) - .28, 0], color=GRIS, stroke_width=3); mai = DashedLine([X(15), Y(0) + .3, 0], [X(15), Y(9) - .28, 0], color=GRIS, stroke_width=2)
        self.dt = Text("18 semaines", font_size=34, weight=SEMIBOLD).move_to([5.4, 2.3, 0]); self.pr = Text("payé : 0", font_size=34, color=ROUGE, weight=SEMIBOLD).move_to([5.4, 1.6, 0])
        self.play(*[FadeIn(n) for n in N.values()], *[GrowFromEdge(b, LEFT) for b in self.B.values()], run_time=1.2); self.add(ref); self.play(FadeIn(self.fin, self.dt, self.pr, mai)); self.dire("En clair, les tâches critiques. Les autres ont une marge.", 1.7)
        self.dire("Voici le prix d'une semaine gagnée sur chaque tâche.", .2); self.play(*[FadeIn(k) for k in K.values()], run_time=.7); self.wait(1.8)
        self.dire("La moins chère est la commande : 5.", .3); self.play(Indicate(K["D"], color=TEXTE)); self.aller({"D": 1}, 5); self.dire("On a payé pour rien. La fin n'a pas bougé.", 1.9); self.aller({}, 0, .7)
        self.dire("Sur le chemin critique, les travaux sont les moins chers.", .3); self.play(Indicate(K["C"], color=TEXTE)); self.aller({"C": 1}, 30); self.wait(.6); self.dire("Encore une semaine sur les travaux.", .2); self.aller({"C": 2}, 60); self.wait(.6)
        self.dire("Le recrutement et la formation sont devenus critiques aussi.", 2.2); self.dire("Il faut maintenant agir sur les deux chemins à la fois.", 1.7)
        z = VGroup(*[Text(q, font_size=30) for q in ("A : 50", "C et G : 45", "C et F : 50", "H et G : 55")]).arrange(DOWN, buff=.22, aligned_edge=LEFT).move_to([5.4, -.6, 0]); self.play(FadeIn(z)); self.dire("On compare les prix. C et G ensemble coûtent moins que A.", .3); self.play(z[1].animate.set_color(ROUGE), run_time=.4); self.wait(1.9)
        self.aller({"C": 3, "G": 1}, 105); self.dire("15 semaines, pour 105. Le maire est content.", 2.1); self.play(FadeOut(z)); self.dire("Peut-on aller plus loin ?", .3); self.aller({"C": 3, "G": 1, "A": 1}, 155); self.wait(.5); self.aller({"C": 3, "G": 1, "A": 1, "F": 1, "H": 1}, 215)
        self.dire("À 13 semaines, on s'arrête : le chemin des travaux est au minimum.", 2.4); self.play(*[FadeOut(q) for q in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(q, font_size=34) for q in ("Accélérer une tâche qui a une marge ne sert à rien.", "Il faut toucher chaque chemin critique.", "On compare des groupes de tâches, et non des tâches seules.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for q in z: self.play(FadeIn(q, run_time=.6)); self.wait(1.3)
        self.play(FadeIn(Text("OPTIM. Gestion de projet, chapitre 5. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
