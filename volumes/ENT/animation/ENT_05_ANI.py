"""Couper ou ajouter ? (chapitre 5).   manim -qh --fps 30 ENT_05_ANI.py Melange
Données fictives du chapitre."""
import sys
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_03 import fr
from figures_05 import melange
FOND, TEXTE, GRIS, DOM, ROUGE, JAUNE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2A08F", "#F2D21F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
M = [melange(t) for t in range(3)]; assert [(len(j), k) for j, _, k, _ in M] == [(9, 9), (5, 8), (3, 7)]
class Melange(Scene):
    def dire(self, s, t=2):
        n = Text(s, font_size=32).to_edge(DOWN, buff=.35)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def boite(self, v, p, c=DOM, plein=False):
        r = Rectangle(width=1.5, height=.72, stroke_color=c, stroke_width=4, fill_color=JAUNE if plein else FOND, fill_opacity=1); return VGroup(r, Text(fr(round(v, 6)), font_size=30, weight=SEMIBOLD, color=FOND if plein else TEXTE)).move_to([*p, 0])
    def lien(self, a, b, s=""):
        g = b[0] < a[0]; L = Line([a[0], a[1] - .36, 0], [b[0], b[1] + .36, 0], color=GRIS, stroke_width=3); return VGroup(L, Text(s, font_size=22, color=GRIS).next_to(L.get_center(), LEFT if g else RIGHT, buff=.4).shift(UP * .13)) if s else L
    def fin(self, d, v): return dict(c=GRIS) if d in ("arrêt",) else dict(c=ROUGE) if v != 37 else dict(c=JAUNE, plein=True)
    def arbre(self, J, P, pere):
        g = VGroup(*[self.lien(P[p], P[k]) for k, p in pere.items()])
        for k, (e, H, d) in enumerate(J): g.add(self.boite(H[-1], P[k], **({} if isinstance(d, int) else self.fin(d, round(H[-1], 6)))))
        return g
    def compte(self, a, b): return Text(f"{a} cas    {b} calculs", font_size=34, weight=SEMIBOLD).move_to([-6.6, 3.2, 0], aligned_edge=LEFT)
    def construct(self):
        a = Text("Couper ou ajouter ?", font_size=50, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.1); self.dire("Deux outils contre les fractions. Utilisons les deux.", 2); self.play(FadeOut(a, self.ph)); self.ph = None
        A = self.arbre(M[0][0], [(.6, 2.6), (-2.6, 1.1), (-5, -.4), (-1.2, -.4), (-2.9, -1.9), (.4, -1.9), (3.8, 1.1), (2.4, -.4), (5.2, -.4)], {1: 0, 2: 1, 3: 1, 4: 3, 5: 3, 6: 0, 7: 6, 8: 6}); C = self.compte(9, 9); self.play(FadeIn(A), FadeIn(C), run_time=1); self.dire("Sans contraintes de plus, il faut neuf cas.", 2.4); self.play(FadeOut(A), FadeOut(C), run_time=.6)
        J = M[1][0]; P = [(0, 2.3), (-3, .4), (2.6, .4), (.6, -1.5), (4.6, -1.5)]; N = {1: (0, "D1 ouvert"), 2: (0, "D1 fermé"), 3: (2, "D4 ouvert"), 4: (2, "D4 fermé")}; T = ["six liens", "un lien", "deux liens"]; k = 0; C = None; self.dire("Maintenant, on ajoute des liens avant de couper.", 1.4)
        for i, (e, H, d) in enumerate(J):
            if i in N: p, s = N[i]; self.play(Create(self.lien(P[p], P[i], s)), run_time=.6)
            b = self.boite(H[0], P[i]); k += 1; D = self.compte(i + 1, k); self.play(FadeIn(b), *([FadeOut(C)] if C else []), FadeIn(D), run_time=.5); C = D
            if len(H) > 1:
                n = Text(f"+ {T[i]}", font_size=26, color=DOM).next_to(b, LEFT if i < 2 else RIGHT, buff=.2); self.dire([f"La limite est 25,83. On ajoute six liens.", "Ici, un lien suffit, et l'on trouve un plan à 38.", "On ajoute deux liens. Il reste une fraction."][i], .5); self.play(FadeIn(n), run_time=.4); k += 1; D = self.compte(i + 1, k); self.play(Transform(b, self.boite(H[1], P[i], **({} if isinstance(d, int) else self.fin(d, round(H[1], 6))))), FadeOut(C), FadeIn(D), run_time=.8); C = D; self.wait(1.5); self.play(FadeOut(n), run_time=.3)
                if i == 0: self.dire("La limite monte à 31,83. Puis on coupe sur D1.", 1.4)
            else: self.dire("Voici le plan à 37." if i == 3 else "43,33 est trop cher. C'est fini.", .3); self.play(Transform(b, self.boite(H[0], P[i], **self.fin(d, round(H[0], 6)))), run_time=.5); self.wait(1.3)
        self.dire("Cinq cas au lieu de neuf, et huit calculs.", 2.2); self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None
        A = self.arbre(M[2][0], [(0, 1.8), (-2.4, -.4), (2.4, -.4)], {1: 0, 2: 0}); C = self.compte(3, 7); self.play(FadeIn(A), FadeIn(C), run_time=.9); self.dire("Avec deux tours de liens, trois cas suffisent.", 2.6)
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(q, font_size=34) for q in ("On ajoute des contraintes, puis on coupe en deux.", "On compte aussi les calculs.", "Un bon modèle aide même un bon logiciel.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for q in z: self.play(FadeIn(q, run_time=.6)); self.wait(1.3)
        self.play(FadeIn(Text("OPTIM. Programmation en nombres entiers, chapitre 5. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
