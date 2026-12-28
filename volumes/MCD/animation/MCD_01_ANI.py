"""Les options dominées s'effacent (chapitre 1).   manim -qh --fps 30 MCD_01_ANI.py Dominance
Vingt offres tirées au hasard : données fictives."""
import sys
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from sites import domine, np, restantes
FOND, TEXTE, GRIS, DOM, JAUNE, ROUGE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2D21F", "#FF8A7A"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
OFFRES = np.random.default_rng(11).random((20, 2)) * .92 + .04
Q = lambda p: np.array([-6 + 7.6 * p[0], -2.35 + 5.3 * p[1], 0])
class Dominance(Scene):
    def dire(self, s, t=2):
        n = Text(s, font_size=32).to_edge(DOWN, buff=.35)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def compte(self, k): return VGroup(Text("offres qui restent", font_size=26, color=GRIS).move_to([4.6, 1.4, 0]), Text(str(k), font_size=88, weight=SEMIBOLD, color=DOM).move_to([4.6, .4, 0]))
    def construct(self):
        a = Text("Éliminer sans aucun poids", font_size=46, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.1); self.dire("Une option dominée est inutile. Effaçons-la.", 1.8); self.play(FadeOut(a, self.ph)); self.ph = None
        O = VGroup(Line(Q((0, 0)), Q((1.03, 0)), color=GRIS, stroke_width=3), Line(Q((0, 0)), Q((0, 1.05)), color=GRIS, stroke_width=3), Text("prix bas  →", font_size=24, color=GRIS).move_to(Q((.86, 0)) + DOWN * .27), Text("↑  qualité", font_size=24, color=GRIS).move_to(Q((0, 1.05)) + RIGHT * .95 + UP * .1))
        P = [Dot(Q(p), color=TEXTE, radius=.1) for p in OFFRES]; C = self.compte(20); self.play(FadeIn(O), LaggedStart(*[FadeIn(d, scale=.4) for d in P], lag_ratio=.05), FadeIn(C), run_time=1.6); self.dire("Vingt offres. Plus haut et plus à droite, c'est mieux.", 2)
        R = sorted(restantes(OFFRES, np.array([1, 1])), key=lambda i: OFFRES[i, 0]); vivant = set(range(20)); ordre = sorted(R, key=lambda i: -sum(domine(OFFRES[i], OFFRES[j], 1) for j in range(20)))
        for n, i in enumerate(ordre):
            K = [j for j in vivant if domine(OFFRES[i], OFFRES[j], 1)]
            if not K: self.play(P[i].animate.set_color(DOM).scale(1.4), run_time=.5); continue
            x, y = Q(OFFRES[i])[:2]; x0, y0 = Q((0, 0))[:2]; Z = Rectangle(width=x - x0, height=y - y0, stroke_width=0, fill_color=ROUGE, fill_opacity=.2).move_to([(x + x0) / 2, (y + y0) / 2, 0])
            self.play(P[i].animate.set_color(DOM).scale(1.4), run_time=.5); self.dire("Cette offre domine toutes celles du rectangle." if n == 0 else "Une autre offre en élimine encore.", .2); self.play(FadeIn(Z), *[P[j].animate.set_color(ROUGE) for j in K], run_time=.8); self.wait(.8); vivant -= set(K); N = self.compte(len(vivant)); self.play(FadeOut(Z), *[FadeOut(P[j], scale=.3) for j in K], Transform(C, N), run_time=.8); self.wait(.4)
        L = [Q(OFFRES[i]) for i in R]; F = VMobject(stroke_color=DOM, stroke_width=3).set_points_as_corners(L); self.play(Create(F), run_time=.9); self.dire(f"Il reste {len(R)} offres. Aucune ne domine une autre.", 2.2); self.dire("Maintenant, il faut un vrai choix.", 1.8)
        self.play(*[FadeOut(z) for z in list(self.mobjects)], run_time=.7); self.ph = None
        T = VGroup(Text("Offres qui restent, en moyenne, sur 20", font_size=34, weight=SEMIBOLD), *[VGroup(Text(f"{k} critères", font_size=30, color=GRIS).move_to([-3.6, 0, 0]), Rectangle(width=.33 * v, height=.5, stroke_width=0, fill_color=DOM, fill_opacity=.9).move_to([-2 + .165 * v, 0, 0]), Text(s, font_size=32, weight=SEMIBOLD).move_to([-1.4 + .33 * v, 0, 0])).shift(DOWN * (n + 1) * 1.05) for n, (k, v, s) in enumerate(((2, 3.6, "3,6"), (4, 11.03, "11"), (10, 19.67, "19,7")))]).shift(UP * 1.9)
        self.play(FadeIn(T[0])); [self.play(FadeIn(z), run_time=.7) for z in T[1:]]; self.dire("Avec beaucoup de critères, on n'élimine presque plus rien.", 2.6)
        self.play(FadeOut(T, self.ph)); self.ph = None; self.play(FadeIn(Text("Gardez une liste de critères courte.", font_size=38, weight=SEMIBOLD)), FadeIn(Text("OPTIM. Aide multicritère à la décision, chapitre 1. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.4)
