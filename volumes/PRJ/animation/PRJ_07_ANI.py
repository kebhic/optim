"""Des cases à ranger sous une limite (chapitre 7).   manim -qh --fps 30 PRJ_07_ANI.py Equipe
Données fictives du chapitre."""
import sys
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_07 import AVANT, BESOIN, DUREE, URGENTE, liste, tot
FOND, TEXTE, GRIS, DOM, ROUGE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2A08F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
S0 = tot()[0]; S6 = {**S0, "I": 11}; S5, D5 = liste(URGENTE, 5); S9, D9 = liste("ABCDFGEHIJ", 5); assert (D5, D9) == (20, 24)
W, HH, X0, B0 = .5, .56, -6.1, -2.1
class Equipe(Scene):
    def dire(self, s, t=2.2):
        n = Text(s, font_size=32).to_edge(DOWN, buff=.3)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def places(self, s):
        P = {}
        for u in range(30):
            n = 0
            for x in sorted((x for x in s if s[x] <= u < s[x] + DUREE[x]), key=lambda x: (s[x], x)):
                for q in range(BESOIN[x]): P[x, u - s[x], q] = ([X0 + W * (u + .5), B0 + HH * (n + .5), 0], n); n += 1
        return P
    def ranger(self, s, K, F, t=1.6, vif=""):
        P = self.places(s); an = []
        for k, c in self.C.items(): p, n = P[k]; an.append(Transform(c, self.case(k[0], p, ROUGE if n >= K else DOM, 1 if n >= K or k[0] in vif else .5)))
        an += [Transform(self.lim, DashedLine([X0, B0 + HH * K, 0], [X0 + 24.4 * W, B0 + HH * K, 0], color=ROUGE, stroke_width=4)), Transform(self.lt, Text(f"{K} personnes", font_size=26, color=ROUGE, weight=SEMIBOLD).move_to([X0 + 1.3, B0 + HH * K + .28, 0])), Transform(self.fin, Line([X0 + W * F, B0, 0], [X0 + W * F, B0 + 4.4, 0], stroke_width=4)), Transform(self.ft, Text(f"{F} semaines", font_size=28, weight=SEMIBOLD).move_to([X0 + W * F, B0 + 4.7, 0]))]
        self.play(*an, run_time=t)
    def case(self, x, p, c, o): return VGroup(Rectangle(width=W - .04, height=HH - .04, stroke_width=0, fill_color=c, fill_opacity=o), Text(x, font_size=20, color=FOND if o > .6 else TEXTE)).move_to(p)
    def construct(self):
        a = Text("Et si l'on manque de personnes ?", font_size=46, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.3); self.dire("La mairie prête 5 personnes à la crèche.", 1.6); self.play(FadeOut(a, self.ph)); self.ph = None
        P = self.places(S0); self.C = {k: self.case(k[0], p, DOM, .5) for k, (p, n) in P.items()}
        ax = VGroup(Line([X0, B0, 0], [X0 + 24.4 * W, B0, 0], color=GRIS), *[Text(str(v), font_size=22, color=GRIS).move_to([X0 + W * v, B0 - .25, 0]) for v in range(0, 25, 2)])
        self.lim = DashedLine([X0, B0 + HH * 5, 0], [X0 + 24.4 * W, B0 + HH * 5, 0], color=ROUGE, stroke_width=4); self.lt = Text("5 personnes", font_size=26, color=ROUGE, weight=SEMIBOLD).move_to([X0 + 1.3, B0 + HH * 5 + .28, 0]); self.fin = Line([X0 + W * 18, B0, 0], [X0 + W * 18, B0 + 4.4, 0], stroke_width=4); self.ft = Text("18 semaines", font_size=28, weight=SEMIBOLD).move_to([X0 + W * 18, B0 + 4.7, 0])
        self.play(FadeIn(ax)); self.dire("Une case est une personne, pendant une semaine.", .2); self.play(LaggedStart(*[FadeIn(c, shift=DOWN * .2) for k, c in sorted(self.C.items(), key=lambda q: P[q[0]][0][0])], lag_ratio=.015), run_time=2.2); self.play(FadeIn(self.fin, self.ft)); self.wait(.8)
        self.play(FadeIn(self.lim, self.lt)); self.ranger(S0, 5, 18, .6); self.dire("Pendant quatre semaines, il manque deux personnes.", 2.2)
        self.dire("Les inscriptions ont une marge. On les reporte.", .3); self.ranger(S6, 5, 18, 1.4, "I"); self.dire("Il ne manque plus qu'une personne, sans aucun retard.", 2)
        self.dire("Mais la mairie n'a que 5 personnes. Il faut refaire le plan.", 1.5); self.ranger(S5, 5, 20, 1.8, "F"); self.dire("Le recrutement attend la fin de la livraison.", 2); self.dire("Le projet dure 20 semaines. On ne peut pas faire mieux.", 2.3)
        self.dire("Et si l'on choisit mal l'ordre des tâches ?", .4); self.ranger(S9, 5, 24, 1.8, "E"); self.dire("La livraison passe trop tard : 24 semaines.", 2.4)
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(s, font_size=34) for s in ("On compte les personnes, semaine par semaine.", "On utilise d'abord les marges.", "Ensuite, l'ordre des tâches fait la différence.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for s in z: self.play(FadeIn(s, run_time=.6)); self.wait(1.3)
        self.play(FadeIn(Text("OPTIM. Gestion de projet, chapitre 7. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
