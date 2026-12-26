"""Le réseau de la crèche, niveau par niveau, puis un cercle vicieux (chapitre 1).   manim -qh --fps 30 PRJ_01_ANI.py Reseau
Données fictives du chapitre."""
import sys
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_01 import AVANT, NOMS, RANG, niveaux, ordre
FOND, TEXTE, GRIS, DOM, ROUGE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2A08F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
N = niveaux(AVANT); NX = {**AVANT, "F": "BJ"}; assert ordre(NX)[1] == "FGJ" and max(N.values()) == 5
XY = {x: [-5.2 + 2.6 * (N[x] - 1), 2.3 - 1.18 * RANG[x], 0] for x in AVANT}
class Reseau(Scene):
    def dire(self, s, t=2.2):
        n = Text(s, font_size=32).to_edge(DOWN, buff=.4)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def rond(self, x, c=DOM): return VGroup(Circle(radius=.4, stroke_width=0, fill_color=c, fill_opacity=1), Text(x, font_size=30, weight=SEMIBOLD, color=FOND)).move_to(XY[x])
    def lien(self, a, b, c=GRIS): return Arrow(XY[a], XY[b], buff=.42, stroke_width=4, color=c, max_tip_length_to_length_ratio=.12, tip_length=.2)
    def construct(self):
        a = Text("Qu'est-ce qui dépend de quoi ?", font_size=46, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.3); self.dire("Une directrice veut ouvrir une crèche. Il y a dix tâches.", 2); self.play(FadeOut(a, self.ph)); self.ph = None
        L = VGroup(*[VGroup(Text(x, font_size=28, weight=SEMIBOLD, color=DOM), Text(NOMS[x], font_size=28)).arrange(RIGHT, buff=.25, aligned_edge=UP) for x in AVANT]).arrange_in_grid(5, 2, buff=(1.2, .38), cell_alignment=LEFT, flow_order="dr").shift(UP * .5)
        self.play(LaggedStart(*[FadeIn(q) for q in L], lag_ratio=.15), run_time=2.2); self.dire("Pour chacune, on demande : qu'est-ce qui doit être fini avant ?", 2.4); self.play(FadeOut(L), run_time=.5)
        R, F = {}, {}; M = ["Les plans n'attendent rien. On commence par eux.", "Après les plans : l'autorisation, et la commande des meubles.", "Ensuite, quatre tâches peuvent avancer en même temps.", "Puis la formation de l'équipe, et l'installation des meubles.", "La visite de sécurité attend tout cela."]
        for k in range(1, 6):
            q = [x for x in AVANT if N[x] == k]
            for x in q: R[x] = self.rond(x); F.update({(p, x): self.lien(p, x) for p in AVANT[x]})
            f = [F[p, x] for x in q for p in AVANT[x]]
            if f: self.play(*[GrowArrow(z) for z in f], run_time=.7)
            self.play(*[FadeIn(R[x], scale=.6) for x in q], run_time=.5); self.dire(M[k - 1], 1.9)
        self.dire("Toutes les flèches vont vers la droite : le projet est possible.", 2.4)
        self.dire("La directrice veut recruter seulement après la visite.", 1.2); p, q = XY["J"], XY["F"]
        n = VGroup(CubicBezier([p[0], p[1] + .42, 0], [p[0], 3.5, 0], [q[0] + 1.2, 3.5, 0], [q[0] + .42, q[1] + .38, 0], color=ROUGE, stroke_width=6)); n.add(Triangle(color=ROUGE, fill_opacity=1, stroke_width=0).scale(.15).rotate(150 * DEGREES).move_to([q[0] + .38, q[1] + .34, 0])); self.play(Create(n[0]), run_time=1.1); self.play(FadeIn(n[1]), run_time=.2); self.wait(1)
        self.dire("On recommence : on enlève les tâches qui n'attendent plus rien.", .8); o = ordre(NX)[0]; vues = set()
        for x in o:
            g = [F[e] for e in F if e[0] == x and e not in vues]; vues |= {e for e in F if e[0] == x}; self.play(R[x].animate.set_opacity(.16), *[z.animate.set_opacity(.13) for z in g], run_time=.42)
        self.dire("Trois tâches restent bloquées.", .3); self.play(*[R[x][0].animate.set_fill(ROUGE) for x in "FGJ"], *[F[e].animate.set_color(ROUGE) for e in (("F", "G"), ("G", "J"))], run_time=.6); self.wait(1.6)
        self.dire("Recruter attend la visite. La visite attend la formation.", 2.3); self.dire("La formation attend le recrutement. C'est un cercle vicieux.", 2.6)
        self.dire("On coupe la mauvaise règle. Le projet redevient possible.", .3); self.play(FadeOut(n), run_time=.6); self.play(*[R[x].animate.set_opacity(1) for x in R], *[F[e].animate.set_opacity(1).set_color(GRIS) for e in F], *[R[x][0].animate.set_fill(DOM, opacity=1) for x in "FGJ"], run_time=.9); self.wait(1.8)
        self.play(*[FadeOut(z) for z in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(s, font_size=34) for s in ("Un lien dit ce qui doit être fini avant.", "Sans cercle, il y a toujours un ordre possible.", "Avec un cercle, aucun calendrier n'existe.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for s in z: self.play(FadeIn(s, run_time=.6)); self.wait(1.3)
        self.play(FadeIn(Text("OPTIM. Gestion de projet, chapitre 1. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
