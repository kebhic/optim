"""Vingt kilomètres de tuyau (chapitre 2).   manim -qh --fps 30 GRA_02_ANI.py Tuyaux
Données fictives du chapitre."""
import sys
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_02 import LIEUX, LONG, TUY, XY, chaine, km
FOND, TEXTE, GRIS, DOM, ROUGE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2A08F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
assert km(TUY) == 20 and sum(LONG.values()) == 53
Q = {x: np.array([-6.1 + 2.1 * XY[x][0], 2.3 - 1.75 * XY[x][1], 0]) for x in LIEUX}; ORDRE = sorted(LONG, key=LONG.get)
class Tuyaux(Scene):
    def dire(self, s, t=2.2):
        n = Text(s, font_size=32).to_edge(DOWN, buff=.3)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def construct(self):
        a = Text("Relier tout le monde avec le moins de tuyau", font_size=44, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.4); self.dire("L'eau part du réservoir R. Elle doit arriver partout.", 2); self.play(FadeOut(a, self.ph)); self.ph = None
        ligne = lambda e, c, w: Line(Q[e[0]], Q[e[1]], stroke_width=w, color=c)
        L = {e: DashedLine(Q[e[0]], Q[e[1]], stroke_width=3, color=GRIS, dash_length=.14) for e in LONG}; K = {e: VGroup(Rectangle(width=.42, height=.42, stroke_width=0, fill_color=FOND, fill_opacity=1), Text(str(w), font_size=24)).move_to((Q[e[0]] + Q[e[1]]) / 2).set_z_index(4) for e, w in LONG.items()}
        R = {x: VGroup(Circle(radius=.36, stroke_width=0, fill_color=DOM, fill_opacity=1), Text(x, font_size=28, weight=SEMIBOLD, color=FOND)).move_to(Q[x]).set_z_index(5) for x in LIEUX}
        self.play(LaggedStart(*[Create(m) for m in L.values()], lag_ratio=.08), LaggedStart(*[FadeIn(m) for m in R.values()], lag_ratio=.08), run_time=2); self.play(*[FadeIn(m) for m in K.values()], run_time=.6); self.dire("Dix routes, 53 kilomètres. Faut-il tout équiper ?", 2)
        self.dire("On range les routes, de la plus courte à la plus longue.", .3); B = {e: VGroup(Text(e, font_size=26, weight=SEMIBOLD), Text(f"{LONG[e]} km", font_size=26)).arrange(RIGHT, buff=.35) for e in ORDRE}
        for k, e in enumerate(ORDRE): B[e].move_to([4.1, 3.1 - .54 * k, 0], aligned_edge=LEFT)
        self.play(LaggedStart(*[FadeIn(B[e], shift=LEFT * .3) for e in ORDRE], lag_ratio=.12), run_time=1.6); self.wait(.8)
        s = 0; c = Text("0 km", font_size=40, weight=SEMIBOLD).move_to([-1.9, 3.35, 0]); self.play(FadeIn(c)); self.dire("On prend la plus courte, sauf si elle ferme un cycle.", .8); T = {}
        for e in TUY:
            s += LONG[e]; T[e] = ligne(e, DOM, 9); n = Text(f"{s} km", font_size=40, weight=SEMIBOLD).move_to(c)
            self.play(Create(T[e]), B[e].animate.set_color(DOM), FadeOut(c), FadeIn(n), run_time=.8); c = n; self.wait(.45)
        self.dire("Six routes : tout le monde est relié.", 1.8); self.dire("Les autres routes ferment un cycle.", .3)
        for e in ORDRE:
            if e in TUY: continue
            p = chaine(TUY, *e); u = ligne(e, ROUGE, 9); C = [T[x + y if x + y in LONG else y + x] for x, y in zip(p, p[1:])]
            self.play(Create(u), B[e].animate.set_color(ROUGE), *[m.animate.set_color(TEXTE) for m in C], run_time=.7); self.wait(.6); self.play(FadeOut(u), *[m.animate.set_color(DOM) for m in C], B[e].animate.set_opacity(.45), run_time=.4)
        self.dire("Chacune est la plus longue de son cycle. Le réseau est le bon.", 2.8)
        self.dire("20 kilomètres au lieu de 53. Mais attention aux pannes.", 1.8)
        self.play(T["AC"].animate.set_color(ROUGE), run_time=.4); self.play(FadeOut(T["AC"]), run_time=.5); self.dire("Sans la petite route AC, A n'a plus d'eau. Il faut prendre AD.", .3)
        v = ligne("AD", DOM, 9); n = Text("27 km", font_size=40, weight=SEMIBOLD, color=ROUGE).move_to(c); self.play(Create(v), FadeOut(c), FadeIn(n), run_time=.9); self.wait(2.2)
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(q, font_size=34) for q in ("Le réseau le plus court n'a pas de cycle.", "On prend la plus courte route, sauf si elle ferme un cycle.", "Le réseau le plus court ne résiste pas à une panne.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for q in z: self.play(FadeIn(q, run_time=.6)); self.wait(1.3)
        self.play(FadeIn(Text("OPTIM. Graphes, flots et réseaux, chapitre 2. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
