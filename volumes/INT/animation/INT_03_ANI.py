"""Dix-neuf ou seize ? (chapitre 3).   manim -qh --fps 30 INT_03_ANI.py Equipes
Données fictives du chapitre : besoins d'un service d'urgence par tranche de 4 heures."""
import sys
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_03 import BESOIN, FIXES, SEIZE
FOND, TEXTE, GRIS, DOM, OPT, ROUGE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2D21B", "#F2A08F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
W, U, Y0 = 1.7, .47, -2.1
X = lambda k: -4.25 + W * k
class Equipes(Scene):
    def dire(self, s, t=2.4):
        """Une phrase en bas de l'écran, remplacée par la suivante."""
        n = Text(s, font_size=32).to_edge(DOWN, buff=.35)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def vider(self): self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None
    def besoins(self):
        g = VGroup()
        for k, n in enumerate(BESOIN): g.add(DashedVMobject(Rectangle(width=W - .16, height=n * U, color=GRIS, stroke_width=3).move_to([X(k), Y0 + n * U / 2, 0]), num_dashes=40), Text(f"{4 * k} h", font_size=24, color=GRIS).move_to([X(k), Y0 - .3, 0]))
        return g
    def equipe(self, k, n, pile, c):
        """n personnes qui arrivent à la tranche k : deux colonnes qui se suivent."""
        g = VGroup()
        for j in (k, (k + 1) % 6):
            for i in range(n): g.add(Rectangle(width=W - .3, height=U - .07, stroke_width=0, fill_color=c, fill_opacity=.9).move_to([X(j), Y0 + (pile[j] + i + .5) * U, 0]))
            pile[j] += n
        return g
    def poser(self, x, coul, t):
        pile = [0] * 6; tot = 0; c = Text("0", font_size=54, weight=SEMIBOLD).move_to([5.9, 2.6, 0]); l = Text("personnes", font_size=24, color=GRIS).next_to(c, DOWN, buff=.15); G = VGroup(); self.play(FadeIn(c, l), run_time=.3)
        for k, n in enumerate(x):
            if not n: continue
            g = self.equipe(k, n, pile, coul[k]); tot += n; d = Text(str(tot), font_size=54, weight=SEMIBOLD).move_to(c); self.play(FadeIn(g, shift=DOWN * .4), FadeOut(c), FadeIn(d), run_time=t); c = d; G.add(g); self.wait(.35)
        return G, c, pile
    def construct(self):
        a = Text("Combien de personnes faut-il ?", font_size=50, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.4); self.dire("Un service d'urgence est ouvert jour et nuit.", 2); self.play(FadeOut(a, self.ph)); self.ph = None
        # 1. les besoins
        ti = Text("Besoins par tranche de 4 heures", font_size=32, weight=SEMIBOLD).move_to([-5.1, 3.4, 0], aligned_edge=LEFT); B = self.besoins(); nb = VGroup(*[Text(str(n), font_size=32, weight=SEMIBOLD).move_to([X(k), Y0 + n * U + .27, 0]) for k, n in enumerate(BESOIN)])
        self.play(FadeIn(ti), run_time=.4); self.play(LaggedStart(*[FadeIn(m) for m in B], lag_ratio=.08), FadeIn(nb), run_time=1.6); self.dire("Il faut 3 personnes la nuit, et 9 à partir de midi.", 2.2); self.dire("Chacun travaille 8 heures de suite : deux tranches.", 2.2); self.play(FadeOut(nb), run_time=.3)
        # 2. trois équipes fixes
        self.dire("Première idée : trois équipes fixes.", .4); G, c, p = self.poser(FIXES, [DOM] * 6, .8)
        trop = VGroup(*[Rectangle(width=W - .3, height=(p[k] - n) * U - .07, stroke_width=0, fill_color=ROUGE, fill_opacity=1).move_to([X(k), Y0 + (p[k] + n) / 2 * U, 0]) for k, n in enumerate(BESOIN) if p[k] > n]); self.play(FadeIn(trop), run_time=.5); self.dire("Il faut 19 personnes. En rouge, les présences en trop.", 2.8); self.play(FadeOut(G, trop, c), run_time=.6); self.remove(*[m for m in self.mobjects if isinstance(m, Text) and m.text == "personnes"])
        # 3. choisir les arrivées
        self.dire("On choisit plutôt combien de personnes arrivent.", .5); C = [DOM, "#9DB7D5"] * 3
        G, c, p = self.poser(SEIZE, C, .7); self.play(c.animate.set_color(OPT), run_time=.4); self.dire("Tous les besoins sont couverts, avec 16 personnes.", 2.8)
        # 4. la preuve
        self.play(G.animate.set_opacity(.18), run_time=.5); H = VGroup(*[VGroup(Rectangle(width=W - .16, height=BESOIN[k] * U, color=OPT, stroke_width=6), Text(str(BESOIN[k]), font_size=44, weight=SEMIBOLD, color=OPT)).move_to([X(k), Y0 + BESOIN[k] * U / 2, 0]) for k in (0, 2, 4)])
        for h in H: self.play(FadeIn(h), run_time=.45)
        self.dire("Chacun travaille dans une seule de ces trois tranches.", 2.6); s = Text("3 + 6 + 7 = 16", font_size=44, weight=SEMIBOLD, color=OPT).move_to([-3.4, 2.4, 0]); self.play(FadeIn(s), run_time=.5); self.dire("Il faut donc au moins 16 personnes. On ne peut pas faire mieux.", 3); self.vider()
        # 5. synthèse
        z = VGroup(*[Text(s, font_size=40) for s in ("Compter les arrivées, et non les présents.", "Une bonne variable est une consigne claire.", "Une petite somme peut prouver le minimum.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for m in z: self.play(FadeIn(m, run_time=.6)); self.wait(1.2)
        self.play(FadeIn(Text("OPTIM. Introduction à la recherche opérationnelle, chapitre 3. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.4)
