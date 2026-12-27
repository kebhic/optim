"""Un dépôt trop petit (chapitre 8).   manim -qh --fps 30 ENT_08_ANI.py Charges
Données fictives du chapitre."""
import sys
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_08 import CAMIONS, LIVRER, TAILLE, cout, sans_partage, seul
FOND, TEXTE, GRIS, DOM, ROUGE, JAUNE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2A08F", "#F2D21F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
assert cout((2, 3))[0] == 37 and sans_partage() == (40, (2, 3)) and seul((2, 3))[1] == (2, 3, 3, 3, 2, 2)
U, X0 = .52, -4.6
class Charges(Scene):
    def dire(self, s, t=2):
        n = Text(s, font_size=32).to_edge(DOWN, buff=.35)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def bloc(self, j, q, c=DOM):
        r = Rectangle(width=U * q - .05, height=.8, stroke_width=0, fill_color=c, fill_opacity=1); return VGroup(r, Text(f"C{j + 1}", font_size=26, weight=SEMIBOLD, color=FOND).move_to(r)) if q > 1 else VGroup(r)
    def poser(self, b, s, y): return b.animate.move_to([X0 + U * s + (b[0].width + .05) / 2, y, 0])
    def depot(self, nom, y):
        c = Rectangle(width=U * TAILLE, height=1.05, stroke_color=GRIS, stroke_width=3).move_to([X0 + U * TAILLE / 2, y, 0]); return VGroup(c, Text(nom, font_size=32, weight=SEMIBOLD).move_to([X0 - .7, y, 0]))
    def charge(self, v, y, c=TEXTE): return Text(f"{v}", font_size=34, weight=SEMIBOLD, color=c).move_to([6.1, y, 0])
    def prix(self, v, mieux=0):
        n = Text(f"coût {v}", font_size=38, weight=SEMIBOLD, color=FOND if mieux else TEXTE).move_to([0, 3.2, 0]); return VGroup(Rectangle(width=n.width + .5, height=.75, stroke_width=0, fill_color=JAUNE, fill_opacity=mieux).move_to(n), n)
    def construct(self):
        a = Text("Un dépôt trop petit", font_size=48, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.1); self.dire("Une coopérative livre six communes.", 1.6); self.play(FadeOut(a, self.ph)); self.ph = None
        H, B, R = 1.75, .2, -1.6; D3, D4 = self.depot("D3", H), self.depot("D4", B); L = [self.bloc(j, q, GRIS if j == 3 else DOM) for j, q in enumerate(CAMIONS)]; s = 0
        for j, b in enumerate(L): b.move_to([-6.76 + U * s + b[0].width / 2, R, 0]); s += CAMIONS[j]
        self.play(LaggedStart(*[FadeIn(b) for b in L], lag_ratio=.15), run_time=1.2); self.dire("La longueur d'un bloc est son nombre de camions.", 2); self.play(FadeIn(D3, D4), run_time=.6); self.dire("Un dépôt a 14 places.", 1.6)
        self.dire("Le plan le moins cher : D3 et D4, pour 37.", .6); p = self.prix(37); self.play(FadeIn(p), self.poser(L[0], 0, H), self.poser(L[4], 6, H), run_time=1); c3 = self.charge(8, H); self.play(FadeIn(c3), run_time=.4)
        self.play(self.poser(L[1], 0, B), self.poser(L[2], 4, B), run_time=.8); self.play(self.poser(L[3], 7, B), run_time=.7); self.play(self.poser(L[5], 14, B), run_time=.8); c4 = self.charge(18, B, ROUGE).shift(RIGHT * .35)
        self.play(L[5][0].animate.set_fill(ROUGE), FadeIn(c4), run_time=.5); self.dire("D4 déborde : 18 camions pour 14 places.", 2.4)
        self.dire("Première idée : donner C6 à D3.", .8); n3, n4, m = self.charge(12, H), self.charge(14, B), self.prix(40); self.play(L[5][0].animate.set_fill(DOM), run_time=.3); self.play(self.poser(L[5], 8, H), FadeOut(c3, c4, p), FadeIn(n3, n4, m), run_time=1.1); self.dire("Tout tient. Le coût monte à 40.", 2.4)
        self.dire("Deuxième idée : ouvrir D1 à la place de D3.", 1); D1 = self.depot("D1", H); e = self.charge(8, H); k = self.charge(11, B); W = L[3]
        self.play(FadeOut(D3[1], n3, n4, m), FadeIn(D1[1]), self.poser(L[5], 7, B), W.animate.move_to([-2.4, R, 0]), run_time=1.2); self.play(FadeIn(e, k), run_time=.4); self.dire("Il reste C4, avec 7 camions. Elle ne tient ni en haut, ni en bas.", 2.4)
        self.dire("Partageons C4 : 6 camions en haut, 1 camion en bas.", .6); u, v = self.bloc(3, 6, GRIS), self.bloc(3, 1, GRIS); u.move_to([-2.4 - U / 2, R, 0]); v.move_to([-2.4 + 3 * U, R, 0]); self.add(u, v); self.remove(W); f3, f4, z = self.charge(14, H), self.charge(12, B), self.prix(38, 1)
        self.play(self.poser(u, 8, H), self.poser(v, 11, B), FadeOut(e, k), FadeIn(f3, f4), run_time=1.2); self.play(FadeIn(z), run_time=.5); self.dire("Avec partage, le coût est 38. C'est le minimum.", 2.8); self.dire("Sans partage, le minimum est 40.", 2.2)
        self.play(*[FadeOut(x) for x in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(q, font_size=34) for q in ("Une taille change le meilleur choix.", "Demandez d'abord si l'on peut partager.", "La réponse change les dépôts à ouvrir.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for q in z: self.play(FadeIn(q, run_time=.6)); self.wait(1.2)
        self.play(FadeIn(Text("OPTIM. Programmation en nombres entiers, chapitre 8. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
