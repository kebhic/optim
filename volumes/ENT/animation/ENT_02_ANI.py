"""Personne ne fait moins (chapitre 2).   manim -qh --fps 30 ENT_02_ANI.py Bornes
Données fictives du chapitre."""
import sys
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_02 import DEMI, OUVRIR, PRIX, cout, descente, faible, gains, permis, remplir, valeur
FOND, TEXTE, GRIS, DOM, ROUGE, JAUNE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2A08F", "#F2D21F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
assert [cout(S)[0] for S in descente((0,))] == [39, 38, 37] and round(float(faible()[0]), 2) == 25.83 and valeur(remplir(DEMI), DEMI) == 36 == sum(PRIX) and permis(PRIX)
X = lambda v: -5.9 + (v - 24) * .73
class Bornes(Scene):
    def dire(self, s, t=2.2):
        n = Text(s, font_size=32).to_edge(DOWN, buff=.35)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def marque(self, v, s, c, haut):
        d = UP if haut else DOWN; return VGroup(Line([X(v), .25 * d[1] + .6, 0], [X(v), .95 * d[1] + .6, 0], color=c, stroke_width=7), Text(s, font_size=34, weight=SEMIBOLD, color=c).move_to([X(v), 1.35 * d[1] + .6, 0]))
    def depots(self, y):
        g = VGroup()
        for i, f in enumerate(y):
            c = Rectangle(width=1.3, height=.95, stroke_color=DOM if f else GRIS, stroke_width=3); n = Text(f"D{i + 1}", font_size=30, weight=SEMIBOLD, color=TEXTE if f else GRIS); p = Rectangle(width=1.3, height=max(.95 * float(f), .001), stroke_width=0, fill_color=DOM, fill_opacity=.45 if f else 0).align_to(c, DOWN); g.add(VGroup(p, c, n))
        for k, m in enumerate(g): m.move_to([-3.3 + 2.2 * k, -1.75, 0]); m[0].align_to(m[1], DOWN)
        return g
    def construct(self):
        a = Text("Personne ne fait moins", font_size=48, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.1); self.dire("Un plan coûte 39 millions par an. Est-ce un bon plan ?", 2.2); self.play(FadeOut(a, self.ph)); self.ph = None
        L = Line([X(23.8), .6, 0], [X(40.4), .6, 0], color=TEXTE, stroke_width=3); G = VGroup(*[Line([X(v), .5, 0], [X(v), .7, 0], color=TEXTE, stroke_width=2) for v in range(24, 41)]); self.play(Create(L), FadeIn(G), run_time=1)
        U = self.marque(39, "39", ROUGE, False); D = self.depots([1, 0, 0, 0]); self.play(FadeIn(U), FadeIn(D)); self.dire("D1 seul coûte 39. Le minimum est donc 39 ou moins.", 2.4); self.play(FadeOut(D))
        self.dire("Cherchons une limite : personne ne fait moins.", 1.6); D = self.depots([1 / 3, 0, 1 / 6, 1 / 2]); self.dire("On accepte d'ouvrir une partie d'un dépôt.", .3); self.play(FadeIn(D), run_time=.9); self.wait(1.2)
        B = self.marque(25.83, "25,83", DOM, True); self.play(FadeIn(B)); self.dire("Première limite : 25,83. C'est vrai, mais c'est loin.", 2.4)
        self.dire("On écrit mieux le modèle. Il accepte moins de fractions.", .4); E = self.depots(DEMI); B2 = self.marque(36, "36", DOM, True); self.play(FadeOut(D), FadeIn(E), run_time=.9); self.play(Transform(B, B2), run_time=1.6); self.wait(.6); self.dire("Personne ne peut faire moins de 36.", 2.4); self.play(FadeOut(E))
        self.dire("Améliorons le plan. On ajoute D4.", .3); D = self.depots([1, 0, 0, 1]); self.play(FadeIn(D), run_time=.6); self.play(Transform(U, self.marque(38, "38", ROUGE, False)), run_time=.9); self.wait(1.2)
        self.dire("On échange D1 contre D3.", .3); E = self.depots([0, 0, 1, 1]); self.play(FadeOut(D), FadeIn(E), run_time=.6); self.play(Transform(U, self.marque(37, "37", ROUGE, False)), run_time=.9); self.wait(1.2)
        z = Rectangle(width=.73, height=.32, stroke_width=0, fill_color=JAUNE, fill_opacity=1).move_to([X(36.5), .6, 0]); self.play(FadeIn(z)); self.dire("Le minimum est ici : 36 ou 37.", 2.4); self.dire("Il reste au plus 1 million à gagner. On sait quand s'arrêter.", 2.8)
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(q, font_size=34) for q in ("Un plan possible donne une borne haute.", "Des fractions donnent une borne basse.", "Un modèle bien écrit donne une meilleure limite.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for q in z: self.play(FadeIn(q, run_time=.6)); self.wait(1.3)
        self.play(FadeIn(Text("OPTIM. Programmation en nombres entiers, chapitre 2. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
