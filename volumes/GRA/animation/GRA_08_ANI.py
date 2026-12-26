"""Un stage pour chacun ? (chapitre 8).   manim -qh --fps 30 GRA_08_ANI.py Couplage
Données fictives du chapitre."""
import sys
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_08 import ACCORDS, BLOQUES, DEBUT, FIN, explorer, marques
FOND, TEXTE, GRIS, DOM, ROUGE, SOMBRE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2A08F", "#4A5257"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
assert len(DEBUT) == 3 and len(FIN) == 4 and BLOQUES == ["E"] and explorer(ACCORDS, "D", DEBUT)[0] == 5 and marques(ACCORDS, FIN) == ({"C", "D", "E"}, {3, 4})
class Couplage(Scene):
    def dire(self, s, t=2.2):
        n = Text(s, font_size=32).to_edge(DOWN, buff=.35)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def compte(self, n):
        k = Text(f"Placés : {n}", font_size=36, weight=SEMIBOLD).move_to([4.9, 1.6, 0]); a = [FadeIn(k)]
        if getattr(self, "k", None): a.append(FadeOut(self.k))
        self.k = k; self.play(*a, run_time=.4)
    def trait(self, x, s, c, w=9): return Line(self.P[x], self.S[s], color=c, stroke_width=w).set_z_index(1)
    def construct(self):
        a = Text("Un stage pour chacun ?", font_size=48, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.2); self.dire("Cinq étudiants cherchent un stage. Il y a cinq stages.", 2); self.play(FadeOut(a, self.ph)); self.ph = None
        self.P = {x: np.array([-4.6, 2.9 - 1.25 * i, 0]) for i, x in enumerate(ACCORDS)}; self.S = {s: np.array([1.4, 2.9 - 1.25 * (s - 1), 0]) for s in range(1, 6)}
        rond = lambda p, s, c: VGroup(Circle(radius=.4, stroke_width=0, fill_color=c, fill_opacity=1), Text(s, font_size=27, weight=SEMIBOLD, color=FOND)).move_to(p).set_z_index(3)
        R = {x: rond(p, x, TEXTE) for x, p in self.P.items()} | {s: rond(p, f"S{s}", DOM) for s, p in self.S.items()}; E = {(x, s): self.trait(x, s, SOMBRE, 3).set_z_index(0) for x in ACCORDS for s in ACCORDS[x]}
        self.play(LaggedStart(*[FadeIn(r) for r in R.values()], lag_ratio=.08), run_time=1.4); self.play(*[Create(e) for e in E.values()], run_time=1.2); self.dire("Un trait est un accord. Un stage prend une seule personne.", 2.6)
        self.dire("Chacun prend, à son tour, le premier stage libre.", .3); F = {}; n = 0
        for s, x in sorted(DEBUT.items(), key=lambda z: z[1]): F[x] = self.trait(x, s, DOM); n += 1; self.play(Create(F[x]), run_time=.6); self.compte(n)
        c = VGroup(*[Circle(radius=.5, color=ROUGE, stroke_width=5).move_to(self.P[x]) for x in "DE"]); self.play(Create(c), run_time=.5); self.dire("D et E n'ont rien. Pourtant, S2 et S5 sont libres.", 2.4); self.play(FadeOut(c))
        self.dire("D veut S4, mais B occupe S4.", .3); d = DashedLine(self.P["D"], self.S[4], color=DOM, stroke_width=9, dash_length=.22).set_z_index(1); self.play(Create(d), run_time=.7); self.play(F["B"].animate.set_color(ROUGE), run_time=.5); self.wait(1.2)
        self.dire("B peut aller en S5, qui est libre.", .3); b = DashedLine(self.P["B"], self.S[5], color=DOM, stroke_width=9, dash_length=.22).set_z_index(1); self.play(Create(b), run_time=.8); self.wait(1)
        self.dire("On échange : deux traits de plus, un trait de moins.", .3); D, B = self.trait("D", 4, DOM), self.trait("B", 5, DOM); self.play(FadeOut(F["B"]), FadeOut(d), FadeOut(b), FadeIn(D), FadeIn(B), run_time=.9); F["B"], F["D"] = B, D; self.compte(4); self.wait(1.4)
        self.dire("Et E ? Il veut S3 ou S4. C et D les occupent.", .3); c = Circle(radius=.5, color=ROUGE, stroke_width=5).move_to(self.P["E"]); g = VGroup(self.trait("E", 3, ROUGE, 5), self.trait("E", 4, ROUGE, 5), self.trait("D", 3, ROUGE, 5)); self.play(Create(c), Create(g[0]), Create(g[1]), run_time=.8); self.wait(1); self.play(Create(g[2]), run_time=.5)
        self.play(*[R[z].animate.set_opacity(.25) for z in ("A", "B", 1, 2, 5)], F["A"].animate.set_opacity(.25), F["B"].animate.set_opacity(.25), run_time=.7); self.dire("C, D et E : trois étudiants pour deux stages. C'est impossible.", 3)
        self.play(*[R[z].animate.set_opacity(1) for z in ("A", "B", 1, 2, 5)], F["A"].animate.set_opacity(1), F["B"].animate.set_opacity(1), FadeOut(c), FadeOut(g), run_time=.6)
        c = VGroup(*[Circle(radius=.52, color=ROUGE, stroke_width=6).move_to((self.P | self.S)[z]) for z in ("A", "B", 3, 4)]); self.dire("Quatre points touchent tous les accords.", .2); self.play(LaggedStart(*[Create(z) for z in c], lag_ratio=.4), run_time=1.8); self.wait(1); self.dire("Quatre points, quatre étudiants placés : c'est le maximum.", 2.8); self.play(FadeOut(c))
        self.dire("Un nouvel accord : C avec S1. Que se passe-t-il ?", .4); q = DashedLine(self.P["C"], self.S[1], color=DOM, stroke_width=9, dash_length=.22).set_z_index(1); self.play(Create(q), run_time=.8); self.wait(1); N = {"A": 2, "B": 5, "C": 1, "D": 4, "E": 3}; V = {x: self.trait(x, s, DOM) for x, s in N.items()}
        self.play(*[FadeOut(f) for f in F.values()], FadeOut(q), *[FadeIn(v) for v in V.values()], run_time=1.1); self.compte(5); self.dire("C libère S3 pour E, et A va en S2. Tout le monde est placé.", 2.8)
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(q, font_size=34) for q in ("Un chemin vers un stage libre fait gagner une place.", "Si l'on est bloqué, on peut montrer pourquoi.", "Il faut aider le groupe qui pose problème.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for q in z: self.play(FadeIn(q, run_time=.6)); self.wait(1.3)
        self.play(FadeIn(Text("OPTIM. Graphes, flots et réseaux, chapitre 8. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
