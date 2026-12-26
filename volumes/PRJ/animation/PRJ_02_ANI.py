"""Avancer, puis reculer dans le réseau (chapitre 2).   manim -qh --fps 30 PRJ_02_ANI.py Dates
Données fictives du chapitre."""
import sys
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_01 import AVANT, DUREE, RANG, niveaux
from figures_02 import tot, tard, chemins
FOND, TEXTE, GRIS, DOM, ROUGE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2A08F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
N = niveaux(AVANT); S, D = tot(); T = tard(D); LONG = max(chemins(), key=lambda c: sum(DUREE[x] for x in c)); assert D == 18 and LONG == "ABCHJ"
XY = {x: [-5.3 + 2.65 * (N[x] - 1), 2.55 - 1.22 * RANG[x], 0] for x in AVANT}
class Dates(Scene):
    def dire(self, s, t=2.2):
        n = Text(s, font_size=32).to_edge(DOWN, buff=.35)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def construct(self):
        a = Text("Quand la crèche ouvre-t-elle ?", font_size=46, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.3); self.dire("On connaît les dix tâches, leurs durées et leurs liens.", 1.8); self.play(FadeOut(a, self.ph)); self.ph = None
        B = {x: VGroup(Rectangle(width=.66, height=.62, stroke_width=0, fill_color=DOM, fill_opacity=1), Text(x, font_size=28, weight=SEMIBOLD, color=FOND)).move_to(XY[x]) for x in AVANT}
        C = {x: Rectangle(width=1.82, height=.62, stroke_color=DOM, stroke_width=3).move_to(XY[x]) for x in AVANT}
        F = {(p, x): Arrow([XY[p][0] + .92, XY[p][1], 0], [XY[x][0] - .92, XY[x][1], 0], buff=.02, stroke_width=4, color=GRIS, tip_length=.17, max_tip_length_to_length_ratio=.3) for x in AVANT for p in AVANT[x]}
        L = {x: Text(f"{DUREE[x]} sem.", font_size=20, color=GRIS).next_to(C[x], DOWN, buff=.07) for x in AVANT}
        self.play(*[FadeIn(q) for q in (*B.values(), *C.values(), *L.values())], *[FadeIn(f) for f in F.values()], run_time=1); self.dire("On avance. Chaque tâche attend la fin de la précédente.", 1.2)
        G = {}
        def ecrit(x): G[x] = Text(str(S[x]), font_size=28, weight=SEMIBOLD).move_to([XY[x][0] - .62, XY[x][1], 0]); return FadeIn(G[x], scale=1.5)
        self.play(ecrit("A"), run_time=.5)
        for q in ("BD", "CFIE", "G"): self.play(*[F[p, x].animate.set_color(TEXTE) for x in q for p in AVANT[x]], run_time=.4); self.play(*[ecrit(x) for x in q], run_time=.6); self.wait(.5)
        self.dire("Les travaux finissent à 15, les meubles arrivent à 11.", 2.2); self.dire("On garde le plus grand nombre : on installe à 15.", .3); self.play(ecrit("H"), run_time=.6); self.wait(1.7)
        self.dire("De même, la visite attend la formation et l'installation.", .3); self.play(ecrit("J"), run_time=.6); self.wait(1.5)
        z = Text("18 semaines", font_size=36, weight=SEMIBOLD).move_to([4.9, 2.5, 0]); self.play(FadeIn(z)); self.dire("La visite finit à 18. La crèche ouvre après 18 semaines.", 2.4)
        self.dire("Pourquoi pas moins ? Remontons depuis la fin.", .5)
        for x in LONG[::-1]:
            p = LONG[LONG.index(x) - 1] if x != "A" else None; self.play(C[x].animate.set_stroke(TEXTE, 6), *([F[p, x].animate.set_stroke(TEXTE, 9)] if p else []), run_time=.5)
        self.dire("Ces cinq tâches se suivent : 3 + 4 + 8 + 2 + 1 = 18.", 2.8)
        self.play(*[C[x].animate.set_stroke(DOM, 3) for x in LONG], *[F[p, x].animate.set_stroke(GRIS, 4) for p, x in F], FadeOut(z), run_time=.6); self.dire("Maintenant, on part de la fin, et l'on recule.", 1.2); H = {}
        def tardif(x): H[x] = Text(str(T[x]), font_size=28, weight=SEMIBOLD, color=ROUGE).move_to([XY[x][0] + .62, XY[x][1], 0]); return FadeIn(H[x], scale=1.5)
        for q in ("J", "GH", "FCEI"): self.play(*[tardif(x) for x in q], run_time=.6); self.wait(.6)
        self.dire("L'autorisation est attendue à 7, à 9 et à 14.", 2); self.dire("On garde le plus petit nombre : 7, moins 4, cela fait 3.", .3); self.play(tardif("B"), tardif("D"), run_time=.6); self.wait(1.7); self.play(tardif("A"), run_time=.5)
        lib = [x for x in AVANT if S[x] != T[x]]; self.dire("Ici, les deux dates sont égales : on ne peut pas attendre.", .3); self.play(*[VGroup(B[x], G[x], H[x], L[x]).animate.set_opacity(.22) for x in lib], *[C[x].animate.set_stroke(opacity=.3) for x in lib], run_time=.6); self.wait(2.4)
        self.play(*[FadeOut(q) for q in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(s, font_size=34) for s in ("En avançant, on garde le plus grand nombre.", "En reculant, on garde le plus petit.", "La durée du projet est celle du plus long chemin.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for s in z: self.play(FadeIn(s, run_time=.6)); self.wait(1.3)
        self.play(FadeIn(Text("OPTIM. Gestion de projet, chapitre 2. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
