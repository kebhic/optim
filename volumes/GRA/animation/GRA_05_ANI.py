"""L'eau la moins chère (chapitre 5).   manim -qh --fps 30 GRA_05_ANI.py Prix
Données fictives du chapitre."""
import sys
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_05 import CAP5, E5, LIEUX, XY, suivre
FOND, TEXTE, GRIS, DOM, ROUGE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2A08F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
assert sum(p * m for _, p, m in E5) == 172
Q = {x: np.array([-5.9 + 1.9 * XY[x][0], 2.0 - 1.6 * XY[x][1], 0]) for x in LIEUX}
X0, Y0, UX, UY = 3.05, -1.55, .315, .92
class Prix(Scene):
    def dire(self, s, t=2.2):
        n = Text(s, font_size=32).to_edge(DOWN, buff=.3)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def fl(self, e, f):
        a, b = Q[e[0]], Q[e[1]]; u = (b - a) / np.linalg.norm(b - a); return Arrow(a + .28 * u, b - .34 * u, buff=0, stroke_width=3 + 1.1 * f, color=ROUGE if f == CAP5[e] else DOM if f else GRIS, tip_length=.22, max_stroke_width_to_length_ratio=20)
    def et(self, e, f): return VGroup(Rectangle(width=.8, height=.36, stroke_width=0, fill_color=FOND, fill_opacity=1), Text(f"{f} / {CAP5[e]}", font_size=21, color=ROUGE if f == CAP5[e] else TEXTE)).move_to(Q[e[0]] * .53 + Q[e[1]] * .47).set_z_index(4)
    def construct(self):
        a = Text("Comment envoyer l'eau au plus petit prix ?", font_size=44, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.4); self.dire("L'hôpital demande 10 mètres cubes par heure.", 2); self.play(FadeOut(a, self.ph)); self.ph = None
        R = {x: VGroup(Circle(radius=.31, stroke_width=0, fill_color=DOM, fill_opacity=1), Text(x, font_size=25, weight=SEMIBOLD, color=FOND)).move_to(Q[x]).set_z_index(5) for x in LIEUX}; L = {e: self.fl(e, 0) for e in CAP5}; K = {e: self.et(e, 0) for e in CAP5}
        self.play(LaggedStart(*[FadeIn(m) for m in R.values()], lag_ratio=.08), LaggedStart(*[GrowArrow(m) for m in L.values()], lag_ratio=.08), run_time=1.8); self.play(*[FadeIn(m) for m in K.values()], run_time=.6); self.dire("Pomper 1 mètre cube sur 1 kilomètre coûte 1 dinar.", 2)
        P = lambda n, p: np.array([X0 + UX * n, Y0 + UY * (p - 15), 0]); ax = VGroup(Line(P(0, 15), P(11.4, 15), stroke_width=3, color=TEXTE), Line(P(0, 15), P(0, 19), stroke_width=3, color=TEXTE)); g = VGroup(*[Text(str(p), font_size=22).next_to(P(0, p), LEFT, buff=.15) for p in (16, 17, 18)], *[Text(str(n), font_size=22).next_to(P(n, 15), DOWN, buff=.15) for n in (3, 5, 10)], Text("Prix de chaque mètre cube", font_size=22, weight=SEMIBOLD).next_to(P(0, 19), UP, buff=.15).align_to(P(0, 0) + LEFT * .4, LEFT)); self.play(Create(ax), FadeIn(g), run_time=.8)
        TXT = ["Le moins cher : par B, C et D, à 16 dinars.", "Le suivant : par A, C et D, à 17 dinars.", "Puis par B et E, à 18 dinars."]; n = 0
        for i, (t, p, m) in enumerate(E5):
            self.dire(TXT[i], .8); f = suivre([(u, w) for u, _, w in E5[:i + 1]], CAP5); z = Dot(Q["R"], radius=.15, color=TEXTE).set_z_index(9); self.play(FadeIn(z, scale=2), run_time=.25)
            for x, y in zip(t, t[1:]):
                e = x + y; A, B = self.fl(e, f[e]), self.et(e, f[e]); self.play(z.animate.move_to(Q[y]), Transform(L[e], A), FadeOut(K[e]), FadeIn(B), run_time=.7); K[e] = B
            b = VGroup(*[Rectangle(width=UX * .9, height=UY * (p - 15), stroke_width=0, fill_color=DOM, fill_opacity=.85).move_to(P(n + j + .5, 15), aligned_edge=DOWN) for j in range(m)]); self.play(FadeOut(z), LaggedStart(*[GrowFromEdge(r, DOWN) for r in b], lag_ratio=.25), run_time=1.1); n += m; self.wait(.5)
        self.dire("Le total est 172 dinars. Personne ne peut payer moins.", 2.6); self.dire("Un camion vend l'eau à 17,5. Est-ce trop cher ?", 1.2)
        c = DashedLine(P(0, 17.5), P(11.2, 17.5), stroke_width=4, color=ROUGE); d = Text("17,5", font_size=24, weight=SEMIBOLD, color=ROUGE).next_to(P(11.2, 17.5), UP, buff=.1); self.play(Create(c), FadeIn(d), run_time=.8); self.wait(1)
        self.play(*[r.animate.set_fill(ROUGE) for r in b], run_time=.6); self.dire("Non. Les 5 derniers coûtent 18 : on les achète au camion.", 2.8)
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(q, font_size=34) for q in ("On remplit le trajet le moins cher d'abord.", "Le prix du dernier mètre cube ne baisse jamais.", "On décide avec ce prix, et non avec la moyenne.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for q in z: self.play(FadeIn(q, run_time=.6)); self.wait(1.3)
        self.play(FadeIn(Text("OPTIM. Graphes, flots et réseaux, chapitre 5. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
