"""Lancer ou garder ? (chapitre 9).   manim -qh --fps 30 ENT_09_ANI.py Lots
Données fictives du chapitre."""
import sys
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_09 import LANCER, VENTE, cout, plans
FOND, TEXTE, GRIS, DOM, ROUGE, JAUNE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2A08F", "#F2D21F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
assert [cout(S) for S in ((1, 2, 3, 4, 5), (1, 2, 3, 4), (1, 2, 4), (1, 4), (1,))] == [600, 560, 520, 580, 1060] and min(cout(S) for S in plans()) == 520
L, G, B, U = 1.9, -5.55, -1.55, .0165
class Lots(Scene):
    def dire(self, s, t=2):
        n = Text(s, font_size=32).to_edge(DOWN, buff=.35)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def dessin(self, S):
        """Un bloc par vente, empilé sur la semaine de fabrication ; gris s'il attend."""
        D = {}; h = 0; a = 1
        for t, d in enumerate(VENTE, 1):
            if t in S: a, h = t, 0
            D[t] = (np.array([G + L * (a - 1) + L / 2, B + U * (h + d / 2), 0]), GRIS if t > a else DOM); h += d
        return D
    def compte(self, S):
        z = cout(S); g = z - LANCER * len(S); m = z == 520; T = Text(f"{z:,}".replace(",", "\u00a0"), font_size=46, weight=SEMIBOLD, color=FOND if m else TEXTE).move_to([5.45, 1.1, 0]); K = VGroup(Text(f"lancer {LANCER * len(S)}", font_size=26, color=GRIS).move_to([5.45, 2.6, 0]), Text(f"garder {g}", font_size=26, color=GRIS).move_to([5.45, 2.05, 0]))
        return VGroup(K, *([Rectangle(width=T.width + .5, height=.85, stroke_width=0, fill_color=JAUNE, fill_opacity=1).move_to(T)] if m else []), T)
    def aller(self, S):
        D = self.dessin(S); n = self.compte(S); self.play(*[self.b[t].animate.move_to(p) for t, (p, _) in D.items()], FadeOut(self.k), FadeIn(n), run_time=1.1); self.k = n; self.play(*[self.b[t][0].animate.set_fill(c) for t, (_, c) in D.items()], *[self.m[t].animate.set_opacity(1 if t in S else .15) for t in self.m], run_time=.4)
    def construct(self):
        a = Text("Lancer ou garder ?", font_size=48, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.1); self.dire("Une usine vend un produit pendant cinq semaines.", 1.8); self.play(FadeOut(a, self.ph)); self.ph = None
        S = (1, 2, 3, 4, 5); D = self.dessin(S); X = [G + L * (t - .5) for t in S]; sem = VGroup(*[Text(f"semaine {t}", font_size=24, color=GRIS).move_to([x, B - .3, 0]) for t, x in zip(S, X)]); sol = Line([G - .1, B, 0], [G + 5 * L + .1, B, 0], color=GRIS, stroke_width=2); self.m = {t: Text("lancement", font_size=20, color=ROUGE).move_to([x, B - .75, 0]) for t, x in zip(S, X)}
        self.b = {t: VGroup(Rectangle(width=1.35, height=U * d - .05, stroke_width=0, fill_color=DOM, fill_opacity=1), Text(str(d), font_size=26, weight=SEMIBOLD, color=FOND)).move_to(D[t][0]) for t, d in enumerate(VENTE, 1)}
        self.play(Create(sol), FadeIn(sem), run_time=.6); self.play(LaggedStart(*[FadeIn(b, shift=UP * .2) for b in self.b.values()], lag_ratio=.15), run_time=1); self.dire("Chaque bloc est une vente.", 1.5); self.dire("Un lancement coûte 120. Garder une unité une semaine coûte 2.", 1.6); self.k = self.compte(S); self.play(FadeIn(VGroup(*self.m.values())), FadeIn(self.k), run_time=.6); self.dire("Premier plan : lancer chaque semaine. Il coûte 600.", 2)
        self.dire("Fabriquons la vente 5 avec la vente 4.", .4); self.aller((1, 2, 3, 4)); self.dire("Un lancement de moins, un peu de stock : 560.", 2)
        self.dire("Fabriquons la vente 3 avec la vente 2.", .4); self.aller((1, 2, 4)); self.dire("Le coût descend encore : 520.", 2.2)
        self.dire("Peut-on continuer ? Regroupons les semaines 1 à 3.", .4); self.aller((1, 4)); self.dire("Le stock coûte trop cher : 580.", 2)
        self.dire("Et un seul lot ?", .3); self.aller((1,)); self.dire("C'est le plus mauvais plan : 1 060.", 2.2); self.dire("Le meilleur plan est entre les deux.", .4); self.aller((1, 2, 4)); self.dire("Trois lots : 40, 90 et 100, pour 520.", 2.8)
        self.play(*[FadeOut(x) for x in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(q, font_size=34) for q in ("Beaucoup de lots : on paie les lancements.", "Peu de lots : on paie le stock.", "Un lot sert un nombre entier de semaines.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for q in z: self.play(FadeIn(q, run_time=.6)); self.wait(1.2)
        self.play(FadeIn(Text("OPTIM. Programmation en nombres entiers, chapitre 9. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
