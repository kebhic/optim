"""Couper en deux, et s'arrêter tôt (chapitre 3).   manim -qh --fps 30 ENT_03_ANI.py Arbre
Données fictives du chapitre."""
import sys
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_03 import fr, recherche
FOND, TEXTE, GRIS, DOM, ROUGE, JAUNE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2A08F", "#F2D21F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
T, FIN = recherche(); assert FIN == 37 and len(T) == 9
P = [(.6, 3.1), (-2.6, 1.6), (-5, .1), (-1.2, .1), (-2.9, -1.4), (.4, -1.4), (3.8, 1.6), (2.4, .1), (5.2, .1)]
PERE = {1: (0, "D4 ouvert"), 2: (1, "D1 ouvert"), 3: (1, "D1 fermé"), 4: (3, "D3 ouvert"), 5: (3, "D3 fermé"), 6: (0, "D4 fermé"), 7: (6, "D1 ouvert"), 8: (6, "D1 fermé")}
class Arbre(Scene):
    def dire(self, s, t=2):
        n = Text(s, font_size=32).to_edge(DOWN, buff=.35)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def boite(self, k, c=DOM):
        r = Rectangle(width=1.5, height=.72, stroke_color=c, stroke_width=4, fill_color=FOND, fill_opacity=1); return VGroup(r, Text(fr(T[k][1]), font_size=30, weight=SEMIBOLD)).move_to([*P[k], 0])
    def cas(self, k):
        b = self.boite(k); self.B[k] = b
        if k in PERE:
            p, s = PERE[k]; a, z = P[p], P[k]; g = z[0] < a[0]; L = Line([a[0], a[1] - .36, 0], [z[0], z[1] + .36, 0], color=GRIS, stroke_width=3); n = Text(s, font_size=22, color=GRIS); n.next_to(L.get_center(), LEFT if g else RIGHT, buff=.4).shift(UP * .13); self.play(Create(L), FadeIn(n), run_time=.5)
        self.play(FadeIn(b), run_time=.4)
    def arret(self, k, s="trop cher"):
        b = self.B[k]; n = Text(s, font_size=22, color=GRIS).next_to(b, DOWN, buff=.1); self.play(b[0].animate.set_stroke(GRIS, 2), b[1].animate.set_color(GRIS), FadeIn(n), run_time=.5)
    def plan(self, k, v):
        n = Text("plan", font_size=22, color=ROUGE).next_to(self.B[k], DOWN, buff=.1); u = Text(f"meilleur plan : {v}", font_size=30, weight=SEMIBOLD, color=ROUGE).move_to(self.U, aligned_edge=LEFT); self.play(self.B[k][0].animate.set_stroke(ROUGE), FadeIn(n), run_time=.5); self.play(FadeOut(self.U, run_time=.2)); self.U = u; self.play(FadeIn(u, run_time=.3))
    def construct(self):
        self.B = {}; a = Text("Couper en deux, et s'arrêter tôt", font_size=48, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.1); self.dire("Le calcul ouvre une moitié de dépôt. Que faire ?", 2); self.play(FadeOut(a, self.ph)); self.ph = None
        self.U = Text("meilleur plan : 39", font_size=30, weight=SEMIBOLD, color=ROUGE).move_to([-6.6, 3.2, 0], aligned_edge=LEFT); self.play(FadeIn(self.U)); self.dire("On connaît un plan à 39. Cherchons mieux.", 1.6)
        self.cas(0); self.dire("Au départ, personne ne fait moins de 25,83.", 2); self.dire("D4 est ouvert à moitié. On coupe sur D4.", 1.6)
        self.cas(1); self.dire("Si D4 est ouvert, la limite monte à 30,17.", 2); self.cas(2); self.dire("D1 est ouvert aussi : voici un vrai plan, à 38.", .4); self.plan(2, 38); self.wait(1.4)
        self.cas(3); self.dire("Ici, il reste des fractions. On coupe encore, sur D3.", 1.8); self.cas(4); self.dire("Voici un meilleur plan, à 37.", .4); self.plan(4, 37); self.wait(1.4)
        self.cas(5); self.dire("37,67 est plus grand que 37. On s'arrête.", .4); self.arret(5); self.wait(1.4)
        self.dire("On revient en arrière : D4 est fermé.", .4); self.cas(6); self.wait(1); self.cas(7); self.dire("Les coûts sont entiers : 36,5 devient 37. On s'arrête.", .4); self.arret(7); self.wait(1.6); self.cas(8); self.arret(8); self.wait(.6)
        o = Rectangle(width=1.5, height=.72, stroke_width=0, fill_color=JAUNE, fill_opacity=1).move_to(self.B[4]); n = Text("37", font_size=30, weight=SEMIBOLD, color=FOND).move_to(o); self.dire("Il ne reste aucun cas. Le minimum est 37.", .3); self.play(FadeIn(o), FadeIn(n)); self.wait(2.6)
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(q, font_size=34) for q in ("On coupe en deux cas : on ne perd aucun plan.", "Une bonne limite arrête les cas très tôt.", "À la fin, le minimum est prouvé.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for q in z: self.play(FadeIn(q, run_time=.6)); self.wait(1.3)
        self.play(FadeIn(Text("OPTIM. Programmation en nombres entiers, chapitre 3. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
