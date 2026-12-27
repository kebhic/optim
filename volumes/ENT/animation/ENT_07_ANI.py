"""Servir tous les quartiers (chapitre 7).   manim -qh --fps 30 ENT_07_ANI.py Quartiers
Données fictives du chapitre."""
import sys
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_07 import COUT, PRIX, SERT, couvrir, fr, glouton
FOND, TEXTE, GRIS, DOM, ROUGE, JAUNE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2A08F", "#F2D21F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
ETAPES = glouton(); assert [j for j, _, _ in ETAPES] == [0, 2, 3] and couvrir() == (8, (0, 3, 5)) and float(sum(PRIX)) == 7.5
X = lambda q: -4.9 + 1.25 * (q - 1)
Y = lambda j: 1.85 - .72 * j
class Quartiers(Scene):
    def dire(self, s, t=2):
        n = Text(s, font_size=32).to_edge(DOWN, buff=.35)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def case(self, j, q, c, o=1): return Rectangle(width=1.13, height=.58, stroke_color=c, stroke_width=2, fill_color=c, fill_opacity=o).move_to([X(q), Y(j), 0])
    def construct(self):
        a = Text("Servir tous les quartiers", font_size=48, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.1); self.dire("Une ville veut ouvrir des centres de santé.", 1.8); self.play(FadeOut(a, self.ph)); self.ph = None
        T = VGroup(*[Text(f"Q{q}", font_size=26, weight=SEMIBOLD).move_to([X(q), 2.6, 0]) for q in range(1, 7)]); L = [Text(f"S{j + 1}", font_size=26, weight=SEMIBOLD).move_to([-6.2, Y(j), 0]) for j in range(6)]; K = [Text(str(c), font_size=26).move_to([2.9, Y(j), 0]) for j, c in enumerate(COUT)]; k = Text("coût", font_size=24, color=GRIS).move_to([2.9, 2.6, 0])
        G = {(j, q): self.case(j, q, GRIS, .35 if q in SERT[j] else 0) for j in range(6) for q in range(1, 7)}
        for (j, q), g in G.items(): g.set_stroke(GRIS, 2 if q in SERT[j] else 1, .9 if q in SERT[j] else .35)
        self.play(FadeIn(T, k, *L, *K), run_time=.7); self.play(LaggedStart(*[FadeIn(g) for g in G.values()], lag_ratio=.02), run_time=1); self.dire("Six sites, six quartiers. Une case pleine : ce site sert ce quartier.", 2.4); self.dire("Il faut servir chaque quartier, au moindre coût.", 1.8)
        def total(s, c=TEXTE): return Text(s, font_size=40, weight=SEMIBOLD, color=c).move_to([5.2, .9, 0])
        def ouvrir(j, V): return [G[j, q].animate.set_fill(DOM, 1).set_stroke(DOM, 2) for q in SERT[j]] + [L[j].animate.set_color(DOM), K[j].animate.set_color(DOM)] + [T[q - 1].animate.set_color(DOM) for q in V]
        self.dire("La règle rapide : le moins cher par quartier nouveau.", 2); s, m = 0, None
        for (j, V, p), d in zip(ETAPES, ("S1 sert 3 quartiers pour 2. C'est le moins cher.", "S3 ajoute Q1 et Q5, pour 3.", "S4 ajoute Q6, pour 4.")):
            self.dire(d, .3); s += COUT[j]; n = total(f"{s}"); self.play(*ouvrir(j, V), *([FadeOut(m)] if m else []), FadeIn(n), run_time=.7); m = n; self.wait(1.4)
        r = Text("la règle", font_size=26, color=GRIS).next_to(m, UP, buff=.3); self.play(FadeIn(r)); self.dire("Tout est servi. La règle coûte 9.", 1.8)
        self.dire("S6 sert aussi Q1, pour moins cher. Remplaçons S3 par S6.", 1.4); n = total("8", FOND); b = Rectangle(width=1.1, height=.85, stroke_width=0, fill_color=JAUNE, fill_opacity=1).move_to(n); r2 = Text("meilleur choix", font_size=26, color=GRIS).move_to(r)
        self.play(*[G[2, q].animate.set_fill(GRIS, .35).set_stroke(GRIS, 2, .9) for q in SERT[2]], L[2].animate.set_color(TEXTE), K[2].animate.set_color(TEXTE), *ouvrir(5, []), FadeOut(m, r), FadeIn(b), FadeIn(n), FadeIn(r2), run_time=.9); self.dire("S1, S4 et S6 servent tout, pour 8.", 2.2)
        self.dire("Peut-on payer moins ? Donnons un prix à chaque quartier.", 1.6); P = [Text(fr(p), font_size=24, color=ROUGE).move_to([X(q), 3.15, 0]) for q, p in enumerate(PRIX, 1)]; self.play(LaggedStart(*[FadeIn(x) for x in P], lag_ratio=.2), run_time=1.2); self.dire("Pour chaque site, on additionne les prix.", .6)
        Z = [Text(fr(sum(PRIX[q - 1] for q in SERT[j])), font_size=26, color=ROUGE).move_to([4.05, Y(j), 0]) for j in range(6)]; z0 = Text("prix", font_size=24, color=ROUGE).move_to([4.05, 2.6, 0]); u = VGroup(b, n, r2); self.play(u.animate.shift(RIGHT * .5), FadeIn(z0), run_time=.5); self.play(LaggedStart(*[FadeIn(x) for x in Z], lag_ratio=.35), run_time=2); self.dire("La somme ne dépasse jamais le coût du site.", 2)
        self.dire("Servir les six quartiers coûte donc au moins la somme des prix : 7,5.", 2.8); self.dire("Les coûts sont entiers. Il faut au moins 8. C'est le minimum.", 2.8)
        self.play(*[FadeOut(x) for x in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(q, font_size=34) for q in ("Une règle rapide donne une bonne réponse.", "Le meilleur choix peut coûter moins.", "Des prix prouvent que c'est le minimum.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for q in z: self.play(FadeIn(q, run_time=.6)); self.wait(1.2)
        self.play(FadeIn(Text("OPTIM. Programmation en nombres entiers, chapitre 7. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
