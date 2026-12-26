"""Retards et marges sur le diagramme en barres (chapitre 3).   manim -qh --fps 30 PRJ_03_ANI.py Marges
Données fictives du chapitre."""
import sys
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_03 import AVANT, DUREE, tot, marges, retard
FOND, TEXTE, GRIS, DOM, ROUGE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2A08F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
M, L = marges(); LET = list(AVANT); assert retard({"C": 1}) == 19 and retard({"E": 2}) == 18 and retard({"D": 4, "E": 4}) == 22
NOM = dict(A="plans", B="autorisation", C="travaux", D="commande", E="livraison", F="recrutement", G="formation", H="meubles", I="inscriptions", J="visite")
X = lambda v: -3.4 + .435 * v
Y = lambda i: 3.25 - .54 * i
def barre(a, b, i, c=DOM, o=1): return Rectangle(width=max(.001, X(b) - X(a)), height=.38, stroke_width=0, fill_color=c, fill_opacity=o).move_to([(X(a) + X(b)) / 2, Y(i), 0])
class Marges(Scene):
    def dire(self, s, t=2.2):
        n = Text(s, font_size=32).to_edge(DOWN, buff=.3)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def aller(self, r, t=1.2):
        """Déplace les barres : partie normale, puis retard en rouge."""
        d = {x: DUREE[x] + r.get(x, 0) for x in DUREE}; s, D = tot(d=d); an = []
        for i, x in enumerate(LET): an += [Transform(self.B[x], barre(s[x], s[x] + DUREE[x], i)), Transform(self.R[x], barre(s[x] + DUREE[x], s[x] + d[x], i, ROUGE, 1 if r.get(x) else 0))]
        n = Text(f"fin : {D}", font_size=28, weight=SEMIBOLD, color=TEXTE if D == 18 else ROUGE).move_to([X(D), Y(10) + .1, 0])
        an += [Transform(self.fin, Line([X(D), Y(0) + .3, 0], [X(D), Y(9) - .28, 0], color=TEXTE if D == 18 else ROUGE, stroke_width=5)), Transform(self.nf, n)]; self.play(*an, run_time=t)
    def construct(self):
        a = Text("Un retard est-il toujours grave ?", font_size=46, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.3); self.dire("Voici le calendrier de la crèche. Il dure 18 semaines.", 1.6); self.play(FadeOut(a, self.ph)); self.ph = None
        s, D = tot(); self.B = {x: barre(s[x], s[x] + DUREE[x], i) for i, x in enumerate(LET)}; self.R = {x: barre(s[x] + DUREE[x], s[x] + DUREE[x], i, ROUGE, 0) for i, x in enumerate(LET)}
        N = {x: Text(f"{x}  {NOM[x]}", font_size=24).move_to([0, Y(i), 0]).align_to([-6.6, 0, 0], LEFT) for i, x in enumerate(LET)}
        self.fin = Line([X(18), Y(0) + .3, 0], [X(18), Y(9) - .28, 0], stroke_width=5, color=TEXTE); self.nf = Text("fin : 18", font_size=28, weight=SEMIBOLD).move_to([X(18), Y(10) + .1, 0])
        ref = DashedLine([X(18), Y(0) + .3, 0], [X(18), Y(9) - .28, 0], color=GRIS, stroke_width=3)
        self.play(*[FadeIn(n) for n in N.values()], *[GrowFromEdge(b, LEFT) for b in self.B.values()], run_time=1.3); self.add(ref, *self.R.values()); self.play(FadeIn(self.fin), FadeIn(self.nf)); self.wait(.8)
        self.dire("Les travaux prennent une semaine de retard.", .4); self.aller({"C": 1}); self.dire("Tout est poussé. La crèche ouvre une semaine plus tard.", 2.2); self.aller({}, .7)
        self.dire("La livraison prend deux semaines de retard.", .4); self.aller({"E": 2}); self.dire("L'ouverture ne bouge pas. Les meubles attendaient les travaux.", 2.4); self.aller({}, .7)
        G = {}
        for i, x in enumerate(LET):
            if M[x]: b = barre(s[x] + DUREE[x], s[x] + DUREE[x] + M[x], i); G[x] = VGroup(DashedVMobject(Rectangle(width=b.width, height=.36, stroke_color=ROUGE, stroke_width=3).move_to(b), num_dashes=int(14 * b.width) + 8), Text(str(M[x]), font_size=24, weight=SEMIBOLD, color=ROUGE).move_to(b))
        self.dire("Ce temps libre s'appelle la marge.", .3); self.play(*[FadeIn(g) for g in G.values()], run_time=.8); self.wait(2)
        cr = [x for x in LET if not M[x]]; self.dire("Cinq tâches n'ont pas de marge. Elles se suivent sans attendre.", .3); self.play(*[self.B[x].animate.set_opacity(.3) for x in G], run_time=.6); self.wait(1.5)
        self.play(*[Indicate(self.B[x], color=TEXTE, scale_factor=1.06) for x in cr], run_time=1.1); self.dire("C'est le chemin critique : le moindre retard se voit à la fin.", 2.6); self.play(*[self.B[x].animate.set_opacity(1) for x in G], *[FadeOut(g) for g in G.values()], run_time=.6)
        self.dire("La commande et la livraison ont chacune 4 semaines de marge.", 1.8); self.dire("La commande prend 4 semaines de retard : rien ne change.", .3); self.aller({"D": 4}); self.wait(1.7)
        self.dire("Mais la livraison n'a plus de marge. Encore 4 semaines…", .3); self.aller({"D": 4, "E": 4}); self.wait(1); self.dire("L'ouverture recule de 4 semaines. La marge était partagée.", 2.6)
        self.play(*[FadeOut(q) for q in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(q, font_size=34) for q in ("Un retard qui tient dans la marge ne change pas la fin.", "Sans marge, chaque semaine de retard compte.", "Sur un même chemin, la marge se partage.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for q in z: self.play(FadeIn(q, run_time=.6)); self.wait(1.3)
        self.play(FadeIn(Text("OPTIM. Gestion de projet, chapitre 3. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
