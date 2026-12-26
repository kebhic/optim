"""Toutes les récoltes, puis toutes les taxes (chapitre 8).   manim -qh --fps 30 LIN_08_ANI.py Balayage
Données fictives du chapitre : la récolte de tomates varie de 0 à 90 tonnes, puis la taxe sur l'eau augmente."""
import sys
from fractions import Fraction as Fr
from pathlib import Path
import numpy as np
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_08 import resoudre, EAU
from figures_01 import G
FOND, TEXTE, GRIS, DOM, OPT, ROUGE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2D21B", "#F2A08F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
f_ = lambda v: f"{v:.1f}".rstrip("0").rstrip(".").replace(".", ",").replace("-0", "0")
R = [(0, 0), (35, 210), (70, 280), (90, 280)]; assert all(resoudre((t, 70, 80))[1] == g for t, g in R)
def plan(t): x, g, y = resoudre((Fr(round(t * 10), 10), 70, 80)); return float(x[0]), float(x[2]), float(g)
F = []
for l in (5, 3, Fr(6, 5), Fr(1, 2)): x = resoudre(c=tuple(g - l * u for g, u in zip(G, EAU)))[0]; F.append((int(sum(p * q for p, q in zip(EAU, x))), int(sum(p * q for p, q in zip(G, x)))))
assert F == [(0, 0), (40, 180), (60, 210), (70, 220)]
class Balayage(Scene):
    def dire(self, s, t=2.2):
        n = Text(s, font_size=32).to_edge(DOWN, buff=.35)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def axes(self, U, xs, ys, nx, ny, xm, ym):
        return VGroup(Line(U(0, 0), U(xm, 0), color=GRIS, stroke_width=3), Line(U(0, 0), U(0, ym), color=GRIS, stroke_width=3), Text(ny, font_size=24, color=GRIS).next_to(U(0, ym), RIGHT, buff=.2), Text(nx, font_size=24, color=GRIS).next_to(U(xm, 0), UP, buff=.12, aligned_edge=RIGHT), *[Text(str(v), font_size=22, color=GRIS).move_to(U(v, 0) + DOWN * .28) for v in xs], *[Text(str(v), font_size=22, color=GRIS).next_to(U(0, v), LEFT, buff=.15) for v in ys])
    def construct(self):
        a = Text("Un plan pour chaque récolte ?", font_size=46, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.4); self.dire("La récolte de tomates n'est pas encore connue.", 2); self.play(FadeOut(a, self.ph)); self.ph = None
        U = lambda t, g: np.array([-6 + t * .068, -2.1 + g * .0152, 0]); ax = self.axes(U, (0, 35, 70), (210, 280), "tonnes de tomates", "gain", 94, 305); v = ValueTracker(0)
        def vif():
            t = v.get_value(); j, s, g = plan(t); P = [U(*p) for p in R if p[0] < t] + [U(t, g)]; o = VGroup(*[Line(p, q, color=DOM, stroke_width=7) for p, q in zip(P, P[1:]) if np.linalg.norm(q - p) > 1e-3], Dot(U(t, g), radius=.14, color=OPT))
            o.add(VGroup(Text(f_(round(t)), font_size=42, weight=SEMIBOLD, color=OPT), Text("tonnes", font_size=27, color=GRIS)).arrange(RIGHT, buff=.2, aligned_edge=DOWN).move_to([1.9, 2.2, 0], aligned_edge=LEFT))
            for y, n, u in ((1.2, "jus", j), (.45, "sauce", s)):
                o.add(Text(n, font_size=26).move_to([2.85, y, 0], aligned_edge=RIGHT), Text(f_(round(u)), font_size=26, weight=SEMIBOLD).move_to([3.2 + u * .042, y, 0], aligned_edge=LEFT))
                if u > .3: o.add(Rectangle(width=u * .042, height=.38, stroke_width=0, fill_color=DOM, fill_opacity=.8).move_to([3.05, y, 0], aligned_edge=LEFT))
            o.add(VGroup(Text("gain", font_size=26, color=GRIS), Text(f_(round(g)), font_size=38, weight=SEMIBOLD)).arrange(RIGHT, buff=.25).move_to([1.9, -.5, 0], aligned_edge=LEFT)); return o
        m = always_redraw(vif); self.play(FadeIn(ax), FadeIn(m), run_time=.8); self.dire("Au début, tout va dans la sauce. Une tonne rapporte 6.", .3); self.play(v.animate.set_value(35), run_time=3, rate_func=linear); self.dire("À 35 tonnes, première rupture : la cuisson commence à manquer.", 2.2)
        self.dire("Le jus remplace la sauce. Une tonne rapporte 2.", .3); self.play(v.animate.set_value(70), run_time=3, rate_func=linear); self.dire("À 70 tonnes, deuxième rupture. Le reste ne sert plus.", .3); self.play(v.animate.set_value(90), run_time=1.6, rate_func=linear); self.wait(1.4)
        self.dire("Deux ruptures suffisent pour répondre à toutes les questions.", 2.4); m.clear_updaters(); self.play(FadeOut(ax, m, self.ph), run_time=.6); self.ph = None
        U = lambda e, g: np.array([-4.2 + e * .102, -2.1 + g * .0185, 0]); ax = self.axes(U, (0, 40, 60, 70), (180, 220), "eau utilisée", "gain", 82, 245); d = Dot(U(*F[3]), radius=.15, color=OPT); self.play(FadeIn(ax), FadeIn(d), run_time=.8); self.dire("Un second but : économiser l'eau.", 1.8)
        T = (("Avec une petite taxe sur l'eau, on passe à 60. Le gain baisse peu.", "taxe 1"), ("La taxe monte. On passe à 40.", "taxe 1,5"), ("Avec une taxe très forte, l'usine s'arrête.", "taxe 4,5"))
        for k, (s, n) in enumerate(T):
            p, q = U(*F[3 - k]), U(*F[2 - k]); self.add(Dot(p, radius=.11, color=DOM)); self.bring_to_front(d); self.play(Create(Line(p, q, color=DOM, stroke_width=7)), d.animate.move_to(q), FadeIn(Text(n, font_size=26, weight=SEMIBOLD, color=ROUGE).move_to((p + q) / 2 + np.array(((.5, -.55, 0), (.35, -.55, 0), (.75, -.3, 0))[k]))), run_time=1.4); self.bring_to_front(d); self.dire(s, 2.2)
        self.dire("La ligne verte réunit les meilleurs compromis.", 2.4); self.play(*[FadeOut(q) for q in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(s, font_size=34) for s in ("On cherche les ruptures. Entre elles, tout est droit.", "La pente dit ce que vaut une unité de plus.", "Une taxe qui monte donne les compromis.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for q in z: self.play(FadeIn(q, run_time=.6)); self.wait(1.3)
        self.play(FadeIn(Text("OPTIM. Programmation linéaire, chapitre 8. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
