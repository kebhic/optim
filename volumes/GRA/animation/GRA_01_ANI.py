"""Le tour du technicien (chapitre 1).   manim -qh --fps 30 GRA_01_ANI.py Tour
Données fictives du chapitre."""
import sys
from collections import Counter
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_01 import LIEUX, LONG, TOUR, XY, degres, impairs, lg, postier
FOND, TEXTE, GRIS, DOM, ROUGE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2A08F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
D = degres(LONG); assert impairs(LONG) == "ABDE" and postier()[0][0] == 9 and lg(TOUR) == 62
Q = {x: np.array([-4.8 + 2.4 * XY[x][0], 2.3 - 1.75 * XY[x][1], 0]) for x in LIEUX}; DBL = ("AC", "CD", "BE")
def cote(e, s):
    a, b = Q[e[0]], Q[e[1]]; u = (b - a) / np.linalg.norm(b - a); n = np.array([-u[1], u[0], 0]) * .13 * s; return a + n, b + n
class Tour(Scene):
    def dire(self, s, t=2.2):
        n = Text(s, font_size=32).to_edge(DOWN, buff=.3)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def rond(self, x, s, c=DOM): return VGroup(Circle(radius=.38, stroke_width=0, fill_color=c, fill_opacity=1), Text(s, font_size=28, weight=SEMIBOLD, color=FOND)).move_to(Q[x]).set_z_index(5)
    def construct(self):
        a = Text("Peut-on voir chaque route une seule fois ?", font_size=44, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.4); self.dire("Un technicien part du réservoir R, voit toutes les routes, et revient.", 2.2); self.play(FadeOut(a, self.ph)); self.ph = None
        L = {e: Line(Q[e[0]], Q[e[1]], stroke_width=5, color=GRIS) for e in LONG}; K = {e: VGroup(Rectangle(width=.42, height=.42, stroke_width=0, fill_color=FOND, fill_opacity=1), Text(str(w), font_size=24)).move_to((Q[e[0]] + Q[e[1]]) / 2) for e, w in LONG.items()}; R = {x: self.rond(x, x) for x in LIEUX}
        self.play(LaggedStart(*[Create(m) for m in L.values()], lag_ratio=.08), LaggedStart(*[FadeIn(m) for m in R.values()], lag_ratio=.08), run_time=2); self.play(*[FadeIn(m) for m in K.values()], run_time=.6); self.dire("Dix routes, 53 kilomètres.", 1.8)
        self.dire("On compte les routes de chaque lieu.", .4); N = {x: Text(x, font_size=26, weight=SEMIBOLD).move_to(Q[x] + dict(R=LEFT, H=RIGHT).get(x, UP if XY[x][1] < 2 else DOWN) * .62) for x in LIEUX}
        self.play(*[Transform(R[x], self.rond(x, str(D[x]), ROUGE if D[x] % 2 else DOM)) for x in LIEUX], *[FadeIn(m) for m in N.values()], run_time=1); self.wait(1); self.dire("Quatre lieux ont trois routes : on arrive, on repart, et il en reste une.", 2.8); self.dire("Il faut donc repasser quelque part.", 1.8)
        self.dire("On relie ces lieux deux par deux, au plus court.", .4); E2 = {e: [Line(*cote(e, s), stroke_width=5, color=DOM) for s in (1, -1)] for e in DBL}
        for g in (("AC", "CD"), ("BE",)): self.play(*[ReplacementTransform(L[e], E2[e][0]) for e in g], *[Create(E2[e][1]) for e in g], *[FadeOut(K[e]) for e in g], run_time=1)
        self.play(*[Transform(R[x], self.rond(x, str(D[x] + sum(x in e for e in DBL)), DOM)) for x in LIEUX], run_time=.8); self.dire("Trois routes sont doublées : 9 kilomètres de plus. Tout est pair.", 2.6)
        self.play(*[FadeOut(m) for m in N.values()], *[Transform(R[x], self.rond(x, x)) for x in LIEUX], *[FadeOut(K[e]) for e in LONG if e not in DBL], run_time=.7); self.dire("Le tour existe maintenant.", .3)
        km = ValueTracker(0); c = always_redraw(lambda: Text(f"{km.get_value():.0f} km", font_size=38, weight=SEMIBOLD).move_to([5.9, 2.9, 0])); self.add(c); p = Dot(Q["R"], radius=.2, color=TEXTE).set_z_index(9); self.play(FadeIn(p, scale=2), run_time=.4); vu = Counter(); s = 0
        for x, y in zip(TOUR, TOUR[1:]):
            e = x + y if x + y in LONG else y + x; k = vu[e]; vu[e] += 1; u = E2[e][k] if e in DBL else L[e]; A, B = u.get_start(), u.get_end(); A, B = (A, B) if e[0] == x else (B, A); s += LONG[e]; tr = Line(A, B, stroke_width=9, color=TEXTE); self.play(p.animate.move_to(Q[y]), Create(tr), km.animate.set_value(s), run_time=.62, rate_func=linear)
        self.dire("Toutes les routes sont vues : 62 kilomètres. On ne peut pas faire moins.", 2.8)
        c.clear_updaters(); self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(q, font_size=34) for q in ("Un graphe garde les liens, et oublie le reste.", "On compte les routes de chaque lieu.", "On relie les lieux impairs deux par deux.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for q in z: self.play(FadeIn(q, run_time=.6)); self.wait(1.3)
        self.play(FadeIn(Text("OPTIM. Graphes, flots et réseaux, chapitre 1. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
