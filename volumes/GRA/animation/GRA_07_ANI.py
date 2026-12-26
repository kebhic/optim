"""Qui fait quoi ? (chapitre 7).   manim -qh --fps 30 GRA_07_ANI.py Affectation
Données fictives du chapitre."""
import sys
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_07 import CHOIX, ETAPES, FIN, HEURES, retirer, total, tour
FOND, TEXTE, GRIS, DOM, ROUGE, JAUNE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2A08F", "#F2D21F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
U, V, LIGNES, DEPART = retirer(HEURES)
assert (total(HEURES, tour(HEURES)), sum(U) + sum(V), total(HEURES, CHOIX), len(ETAPES)) == (16, 11, 12, 1)
L, H, X0, Y0 = 1.5, 1.05, -4.7, 2.55
class Affectation(Scene):
    def dire(self, s, t=2.2):
        n = Text(s, font_size=32).to_edge(DOWN, buff=.35)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def c(self, i, j): return np.array([X0 + L * (j + .5), Y0 - H * (i + .5), 0])
    def nombre(self, i, j, v): return Text(str(v), font_size=34, weight=BOLD if v == 0 else NORMAL, color=DOM if v == 0 else TEXTE).move_to(self.c(i, j)).set_z_index(2)
    def passer(self, a, t=.9):
        """Remplace les nombres qui changent."""
        S = []
        for z, m in list(self.N.items()):
            v = a[z[0]][z[1]]
            if v != self.A[z[0]][z[1]]: n = self.nombre(*z, v); S += [FadeOut(m), FadeIn(n, scale=1.3)]; self.N[z] = n
        self.A = a; self.play(*S, run_time=t)
    def compte(self, s, c=TEXTE):
        n = Text(s, font_size=34, weight=SEMIBOLD, color=c).move_to([4.2, 1.4, 0]); a = [FadeIn(n)]
        if getattr(self, "k", None): a.append(FadeOut(self.k))
        self.k = n; self.play(*a, run_time=.5)
    def case(self, i, j, c, o=.3): return Rectangle(width=L, height=H, stroke_width=0, fill_color=c, fill_opacity=o).move_to(self.c(i, j)).set_z_index(-1)
    def construct(self):
        a = Text("Qui fait quoi ?", font_size=48, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.1); self.dire("Quatre techniciens, quatre réparations. Une chacun.", 2); self.play(FadeOut(a, self.ph)); self.ph = None
        g = VGroup(*[Rectangle(width=L, height=H, stroke_width=2, stroke_color=GRIS).move_to(self.c(i, j)) for i in range(4) for j in range(4)]); e = VGroup(*[Text(f"R{j + 1}", font_size=26, color=GRIS).move_to([X0 + L * (j + .5), Y0 + .3, 0]) for j in range(4)], *[Text("ABCD"[i], font_size=32, weight=SEMIBOLD).move_to([X0 - .4, Y0 - H * (i + .5), 0]) for i in range(4)])
        self.A = HEURES; self.N = {(i, j): self.nombre(i, j, HEURES[i][j]) for i in range(4) for j in range(4)}; self.play(Create(g), FadeIn(e), run_time=1.4); self.play(FadeIn(VGroup(*self.N.values())), run_time=.6); self.dire("Chaque nombre est un temps, en heures.", 1.8)
        self.dire("Chacun son tour : on prend la case la plus rapide.", .3); f = []; s = 0
        for i, j in enumerate(tour(HEURES)): f.append(self.case(i, j, GRIS)); s += HEURES[i][j]; self.play(FadeIn(f[-1]), run_time=.35); self.compte(f"Total : {s} h")
        self.dire("Le total est 16 heures. Peut-on faire mieux ?", 2); self.play(*[FadeOut(x) for x in f], FadeOut(self.k)); self.k = None
        self.dire("On retire à chaque ligne son plus petit nombre.", .8); r = VGroup(*[Text(f"−{u}", font_size=30, color=ROUGE, weight=SEMIBOLD).move_to([X0 + 4 * L + .5, Y0 - H * (i + .5), 0]) for i, u in enumerate(U)]); self.play(FadeIn(r)); self.wait(.6); self.passer(LIGNES); self.compte("Retiré : 10 h"); self.play(FadeOut(r))
        self.dire("La colonne R4 n'a pas de zéro. On lui retire 1.", .5); r = Text("−1", font_size=30, color=ROUGE, weight=SEMIBOLD).move_to([X0 + 3.5 * L, Y0 - 4 * H - .3, 0]); self.play(FadeIn(r)); self.passer(DEPART); self.compte("Retiré : 11 h"); self.play(FadeOut(r))
        self.dire("Aucun nombre n'est négatif : il faut au moins 11 heures.", 2.4)
        self.dire("On cherche un zéro par ligne et par colonne.", .3); t, q, M, K, d = ETAPES[0]; o = {}
        for j, i in sorted(q.items(), key=lambda z: z[1]): o[i] = Circle(radius=.4, color=DOM, stroke_width=5).move_to(self.c(i, j)); self.play(Create(o[i]), run_time=.5)
        b = SurroundingRectangle(Text("C", font_size=32).move_to([X0 - .4, Y0 - H * 2.5, 0]), color=ROUGE, buff=.12); self.play(Create(b), run_time=.4); self.dire("C est bloqué : B a déjà pris son seul zéro.", 2.2)
        T = [Rectangle(width=4 * L + .4, height=.42, stroke_width=0, fill_color=ROUGE, fill_opacity=.38).move_to([X0 + 2 * L, Y0 - H * (i + .5), 0]) for i in range(4) if i not in M] + [Rectangle(width=.55, height=4 * H + .3, stroke_width=0, fill_color=ROUGE, fill_opacity=.38).move_to([X0 + L * (j + .5), Y0 - 2 * H, 0]) for j in K]
        self.dire("Trois traits couvrent tous les zéros.", .2); self.play(LaggedStart(*[FadeIn(x) for x in T], lag_ratio=.5), run_time=1.5); self.wait(.8)
        self.dire("Sans trait, le plus petit nombre est 1. On le retire.", .8); self.dire("Avec deux traits, on ajoute 1.", .3); self.passer(FIN, 1.2); self.compte("Retiré : 12 h"); self.wait(.6); self.play(*[FadeOut(x) for x in (*T, *o.values(), b)], run_time=.5)
        self.dire("Maintenant, on trouve quatre zéros bien placés.", .3); F = []
        for i, j in sorted(enumerate(CHOIX), key=lambda z: (z[0] != 0, z[0] != 3, z[0])):
            r = self.case(i, j, JAUNE, 1); F.append(r); n = Text("0", font_size=34, weight=BOLD, color=FOND).move_to(self.c(i, j)).set_z_index(2); self.play(FadeIn(r), FadeOut(self.N[i, j]), FadeIn(n), run_time=.55); self.N[i, j] = n
        self.wait(.7); self.dire("On remet les vrais temps.", .3); B = []
        for (i, j), m in list(self.N.items()): n = Text(str(HEURES[i][j]), font_size=34, weight=BOLD if CHOIX[i] == j else NORMAL, color=FOND if CHOIX[i] == j else GRIS).move_to(self.c(i, j)).set_z_index(2); B += [FadeOut(m), FadeIn(n)]; self.N[i, j] = n
        self.play(*B, run_time=.9); self.compte("4 + 2 + 3 + 3 = 12 h", JAUNE); self.dire("Le total est 12 heures, et on en a retiré 12. C'est le meilleur.", 3)
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(q, font_size=34) for q in ("Retirer un nombre à une ligne ne change pas le meilleur choix.", "On cherche un zéro par ligne et par colonne.", "La somme des nombres retirés donne la preuve.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for q in z: self.play(FadeIn(q, run_time=.6)); self.wait(1.3)
        self.play(FadeIn(Text("OPTIM. Graphes, flots et réseaux, chapitre 7. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
