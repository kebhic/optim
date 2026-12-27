"""Un creux et une selle (chapitre 1).   manim -qh --fps 30 NLN_01_ANI.py Creux
Données fictives du chapitre. Les deux surfaces sont dessinées avec une projection simple, calculée ici."""
import sys
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from niveaux import c, f, np, pentes
FOND, TEXTE, GRIS, DOM, ROUGE, JAUNE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2A08F", "#F2D21F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
class Surface2:
    """Surface z = g(x, y) vue de haut et de côté : projection parallèle, carreaux peints du fond vers l'avant."""
    def __init__(s, g, bx, by, bz, h, angle, pente=32 * DEGREES, L=(6.4, 5.4), centre=(-1.6, .45)):
        s.g, s.bx, s.by, s.bz, s.h, s.a, s.p, s.L, s.o = g, bx, by, bz, h, angle, pente, L, centre
    def pt(s, x, y, dz=0):
        u, v = ((x - s.bx[0]) / (s.bx[1] - s.bx[0]) - .5) * s.L[0], ((y - s.by[0]) / (s.by[1] - s.by[0]) - .5) * s.L[1]; w = ((min(s.g(x, y), s.bz[1]) + dz - s.bz[0]) / (s.bz[1] - s.bz[0]) - .5) * s.h
        e, d = u * np.cos(s.a) - v * np.sin(s.a), u * np.sin(s.a) + v * np.cos(s.a); return np.array([e + s.o[0], d * np.sin(s.p) + w * np.cos(s.p) + s.o[1], 0]), d
    def dessin(s, n=22):
        X, Y, Q = np.linspace(*s.bx, n + 1), np.linspace(*s.by, n + 1), []
        for i in range(n):
            for j in range(n):
                P = [s.pt(X[a], Y[b]) for a, b in ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))]; z = min(1, (s.g((X[i] + X[i + 1]) / 2, (Y[j] + Y[j + 1]) / 2) - s.bz[0]) / (s.bz[1] - s.bz[0]))
                Q.append((-np.mean([p[1] for p in P]), Polygon(*[p[0] for p in P], stroke_width=1, stroke_color=interpolate_color(ManimColor("#2F8F88"), ManimColor(DOM), z), fill_color=interpolate_color(ManimColor("#123B3A"), ManimColor("#3E8E88"), z), fill_opacity=1)))
        return VGroup(*[q for _, q in sorted(Q, key=lambda q: q[0])])
class Creux(Scene):
    def dire(self, s, t=2):
        n = Text(s, font_size=32).to_edge(DOWN, buff=.35)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def cout(self, S, B, V):
        """Affiche le coût au point V, qui bouge."""
        a = Text("coût", font_size=28, color=GRIS).move_to([5.3, 2.75, 0]); D = {}
        def nombre():
            k = f"{S.g(*V()):.2f}".replace(".", ",")
            if k not in D: D[k] = Text(k, font_size=48, weight=SEMIBOLD).move_to([5.3, 2.05, 0])
            return D[k].copy()
        return a, always_redraw(nombre)
    def aller(self, S, chemin, V, T):
        """Fait rouler la bille le long d'un chemin (liste de points)."""
        q = ValueTracker(0); P = np.array(chemin); n = len(P) - 1
        def lire(_):
            k = min(n - 1e-9, q.get_value() * n); i = int(k); V[:] = P[i] + (k - i) * (P[i + 1] - P[i])
        m = Mobject().add_updater(lire); self.add(m); self.play(q.animate.set_value(1), run_time=T, rate_func=smooth); m.clear_updaters(); self.remove(m); V[:] = P[-1]
    def monter(self, S, p0):
        self.teinte = TEXTE; V = np.array(p0, float); A = S.dessin(); b = always_redraw(lambda: Dot(S.pt(*V)[0] + UP * .13, radius=.15, color=self.teinte)); return V, A, b, self.cout(S, b, lambda: V)
    def construct(self):
        a = Text("Un creux et une selle", font_size=46, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.1); self.dire("Une pente nulle est-elle toujours un minimum ?", 1.8); self.play(FadeOut(a, self.ph)); self.ph = None
        S = Surface2(f, (2, 8), (1, 5), (12, 20.1), 2.8, -28 * DEGREES); V, A, b, (e, w) = self.monter(S, (2, 4)); G = VGroup(Text("chauffage", font_size=24, color=GRIS).move_to(S.pt(4.7, 1)[0] + DOWN * .75), Text("ventilation", font_size=24, color=GRIS).move_to(S.pt(8, 3)[0] + RIGHT * 1.15 + DOWN * .3))
        self.play(FadeIn(A), FadeIn(G), run_time=1); self.play(FadeIn(b), FadeIn(e), FadeIn(w), run_time=.6); self.dire("Le séchoir. La hauteur est le coût. On part de 14.", 2.2)
        C = [np.array([2., 4.])]
        for _ in range(400): C.append(C[-1] - .12 * np.array(pentes(*C[-1])))
        assert abs(f(*C[-1]) - 12) < 1e-6; C = C[:1] + [p for p in C if np.abs(p - [4, 2]).max() > .004][1::3] + [np.array([4., 2.])]
        self.dire("Les pentes disent : plus de chauffage, moins de ventilation.", 1.2); self.aller(S, C, V, 3.2); self.teinte = JAUNE; self.dire("Ici, les deux pentes sont nulles. Le coût est 12.", 2)
        self.teinte = TEXTE
        for d in ((1.5, 0), (0, 1.3), (-1.2, .9)): self.aller(S, [np.array([4, 2]) + np.array(d) * np.sin(np.pi * k / 20) for k in range(21)], V, 1.3)
        self.teinte = JAUNE; self.dire("Dans toutes les directions, le coût monte. C'est un creux.", 2.2); self.play(*[FadeOut(x) for x in (A, G, b, e, w, self.ph)], run_time=.7); self.ph = None
        S = Surface2(c, (0, 2.5), (0, 2.5), (3.5, 16.3), 3.3, -45 * DEGREES, centre=(-1.6, .8)); V, A, b, (e, w) = self.monter(S, (1, 1)); G = VGroup(Text("machine 1", font_size=24, color=GRIS).move_to(S.pt(1.3, 0)[0] + DOWN * .8 + LEFT * .5), Text("machine 2", font_size=24, color=GRIS).move_to(S.pt(2.5, 1.2)[0] + DOWN * 1.0 + RIGHT * 1.2))
        self.play(FadeIn(A), FadeIn(G), run_time=1); self.play(FadeIn(b), FadeIn(e), FadeIn(w), run_time=.6); self.dire("Deux machines qui se gênent. Ici aussi, les pentes sont nulles.", 2.2); s = lambda k: np.sin(2 * np.pi * k / 30)
        self.dire("On change une seule machine : le coût monte.", .6); self.aller(S, [(1 + .8 * s(k), 1) for k in range(31)], V, 2.2); self.aller(S, [(1, 1 + .8 * s(k)) for k in range(31)], V, 2.2); self.wait(.4)
        self.dire("On change les deux, en sens contraire : il descend !", .6); self.aller(S, [(1 + k / 20, 1 - k / 20) for k in range(21)], V, 2.2); self.aller(S, [(2 + k / 20, 0) for k in range(11)], V, .9); self.teinte = JAUNE; self.dire("Une machine s'arrête. Le coût est 3,75. C'était une selle.", 2.6)
        self.play(*[FadeOut(x) for x in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(q, font_size=34) for q in ("Au minimum, les pentes sont nulles.", "Mais une pente nulle ne suffit pas.", "Il faut regarder toutes les directions.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for q in z: self.play(FadeIn(q, run_time=.6)); self.wait(1.2)
        self.play(FadeIn(Text("OPTIM. Algorithmes de l'optimisation non linéaire, chapitre 1. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
