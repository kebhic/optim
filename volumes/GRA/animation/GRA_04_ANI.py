"""L'eau de l'hôpital (chapitre 4).   manim -qh --fps 30 GRA_04_ANI.py Eau
Données fictives du chapitre."""
import sys
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_04 import CAP, LIEUX, XY, coupes, flot_max, suivre
FOND, TEXTE, GRIS, DOM, ROUGE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2A08F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
assert flot_max()[0] == 10 == coupes()[0][0]
Q = {x: np.array([-4.8 + 2.4 * XY[x][0], 1.95 - 1.7 * XY[x][1], 0]) for x in LIEUX}; ETAPES = [("RACDH", 5), ("RBEH", 2), ("RBCADH", 3)]
class Eau(Scene):
    def dire(self, s, t=2.2):
        n = Text(s, font_size=32).to_edge(DOWN, buff=.3)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def fl(self, e, f, c=None):
        a, b = Q[e[0]], Q[e[1]]; u = (b - a) / np.linalg.norm(b - a); p = f == CAP[e]; c = c or (ROUGE if p else DOM if f else GRIS)
        return Arrow(a + .3 * u, b - .36 * u, buff=0, stroke_width=3 + 1.1 * f, color=c, tip_length=.24, max_stroke_width_to_length_ratio=20)
    def et(self, e, f): return VGroup(Rectangle(width=.88, height=.4, stroke_width=0, fill_color=FOND, fill_opacity=1), Text(f"{f} / {CAP[e]}", font_size=23, color=ROUGE if f == CAP[e] else TEXTE)).move_to(Q[e[0]] * .53 + Q[e[1]] * .47).set_z_index(4)
    def construct(self):
        a = Text("Combien d'eau peut arriver à l'hôpital ?", font_size=44, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.4); self.dire("L'eau va de R à H. Chaque tuyau a une limite.", 2); self.play(FadeOut(a, self.ph)); self.ph = None
        R = {x: VGroup(Circle(radius=.34, stroke_width=0, fill_color=DOM, fill_opacity=1), Text(x, font_size=27, weight=SEMIBOLD, color=FOND)).move_to(Q[x]).set_z_index(5) for x in LIEUX}; f = dict.fromkeys(CAP, 0); L = {e: self.fl(e, 0) for e in CAP}; K = {e: self.et(e, 0) for e in CAP}
        self.play(LaggedStart(*[FadeIn(m) for m in R.values()], lag_ratio=.08), LaggedStart(*[GrowArrow(m) for m in L.values()], lag_ratio=.08), run_time=1.8); self.play(*[FadeIn(m) for m in K.values()], run_time=.6); v = 0; c = Text("Arrive : 0", font_size=36, weight=SEMIBOLD).move_to([5.4, 3.1, 0]); self.play(FadeIn(c)); self.dire("À gauche, l'eau qui passe. À droite, la limite.", 2)
        TXT = ["On envoie 5 par A, C et D.", "On envoie 2 par B et E.", "B envoie 3 vers C. A envoie 3 de moins vers C, et 3 vers D."]
        for i, (t, m) in enumerate(ETAPES):
            if i == 2: self.dire("On est bloqué à 7 : les tuyaux rouges sont pleins.", 2.4); self.dire("Il faut corriger le premier choix.", 1.6)
            self.dire(TXT[i], .5 if i < 2 else 1.4); g = suivre(ETAPES[:i + 1]); v += m; n = Text(f"Arrive : {v}", font_size=36, weight=SEMIBOLD).move_to(c)
            p = Dot(Q["R"], radius=.17, color=TEXTE).set_z_index(9); self.play(FadeIn(p, scale=2), run_time=.25)
            for x, y in zip(t, t[1:]):
                e = x + y if x + y in CAP else y + x; A, B = self.fl(e, g[e]), self.et(e, g[e]); self.play(p.animate.move_to(Q[y]), Transform(L[e], A), FadeOut(K[e]), FadeIn(B), run_time=.75 if e != "AC" or i < 2 else 1.5); K[e] = B
            self.play(FadeOut(p), FadeOut(c), FadeIn(n), run_time=.4); c = n; self.wait(.5)
        f = suivre(ETAPES); self.dire("Il arrive 10. Peut-on faire mieux ?", 1.8)
        self.dire("On sépare les lieux en deux groupes. L'eau doit traverser.", .3); S = "RBE"; tr = [e for e in CAP if e[0] in S and e[1] not in S]; assert sum(CAP[e] for e in tr) == 10 and tr == ["RA", "BC", "EH"]
        self.play(*[R[x][0].animate.set_fill(TEXTE) for x in S], *[L[e].animate.set_opacity(.25) for e in CAP if e not in tr], *[K[e].animate.set_opacity(0) for e in CAP if e not in tr], run_time=.9); self.wait(1.4)
        z = Text("5 + 3 + 2 = 10", font_size=40, weight=SEMIBOLD, color=ROUGE).move_to([0, 3.1, 0]); self.play(FadeIn(z, shift=DOWN * .2)); self.dire("Ces trois tuyaux laissent passer 10, au plus. C'est la preuve.", 2.8)
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(q, font_size=34) for q in ("Pour améliorer un flot, il faut parfois retirer de l'eau.", "Le plus grand flot est égal à la plus petite coupe.", "Une petite coupe est une preuve.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for q in z: self.play(FadeIn(q, run_time=.6)); self.wait(1.3)
        self.play(FadeIn(Text("OPTIM. Graphes, flots et réseaux, chapitre 4. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
