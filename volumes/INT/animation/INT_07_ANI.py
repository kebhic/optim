"""Le solveur qui triche (chapitre 7).   manim -qh --fps 30 INT_07_ANI.py Triche
Données fictives du chapitre : yaourt à 150 dinars jusqu'à 20 caisses, puis 450 ; fromage à 800."""
import sys
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_07 import fromage, reel, triche
FOND, TEXTE, GRIS, DOM, OPT, ROUGE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2D21B", "#F2A08F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
nb = lambda v: f"{v:,.0f}".replace(",", "\u00a0")
F = fromage(20); FAUX, VRAI = triche(20, F, 150, 450), reel(20, F, 150, 450); assert (round(FAUX), round(VRAI), reel(40, 0, 150, 450)) == (15171, 9171, 12000)
class Triche(Scene):
    def dire(self, s, t=2.4):
        """Une phrase en bas de l'écran, remplacée par la suivante."""
        n = Text(s, font_size=32).to_edge(DOWN, buff=.35)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def vider(self): self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None
    def gain(self, s, v, c):
        """Le gain affiché en haut à droite, remplacé à chaque étape."""
        n = VGroup(Text(s, font_size=26, color=GRIS), Text(f"{nb(v)} DA", font_size=46, weight=SEMIBOLD, color=c)).arrange(DOWN, buff=.18).move_to([4.7, 2.75, 0])
        if getattr(self, "g", None): self.play(FadeOut(self.g), FadeIn(n), run_time=.5)
        else: self.play(FadeIn(n), run_time=.5)
        self.g = n
    def construct(self):
        a = Text("Un calcul exact peut-il être faux ?", font_size=48, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.4); self.dire("Une laiterie vend du yaourt, avec une prime.", 2); self.play(FadeOut(a, self.ph)); self.ph = None
        # 1. les quarante caisses
        case = lambda k: Square(.5, stroke_color=GRIS, stroke_width=2).move_to([-5.9 + .58 * (k % 10), (1.55 if k < 20 else -.75) - .58 * (k % 20 // 10), 0])
        B = VGroup(*[case(k) for k in range(40)]); t1 = Text("caisses 1 à 20 : 150 DA", font_size=28).move_to([-6.15, 2.2, 0], aligned_edge=LEFT); t2 = Text("caisses 21 à 40 : 450 DA", font_size=28, color=OPT).move_to([-6.15, -.1, 0], aligned_edge=LEFT)
        self.play(FadeIn(t1), LaggedStart(*[FadeIn(b) for b in B[:20]], lag_ratio=.03), run_time=1.1); self.play(FadeIn(t2), LaggedStart(*[FadeIn(b) for b in B[20:]], lag_ratio=.03), run_time=1.1); self.dire("À partir de la caisse 21, chaque caisse rapporte 450 dinars.", 2.6)
        # 2. le solveur choisit
        fr = VGroup(*[Rectangle(width=1.5, height=.27, stroke_width=0, fill_color=GRIS, fill_opacity=.85).move_to([2.2, -1.5 + .34 * k, 0]) for k in range(7)], Rectangle(width=1.5, height=.19, stroke_width=0, fill_color=GRIS, fill_opacity=.85).move_to([2.2, -1.54 + .34 * 7, 0])); tf = Text("7,7 de fromage", font_size=26, color=GRIS).move_to([2.2, -1.95, 0])
        self.dire("On demande le meilleur plan au solveur.", .3); self.play(LaggedStart(*[b.animate.set_fill(OPT, .9) for b in B[20:]], lag_ratio=.05), run_time=2); self.play(FadeIn(fr, tf), run_time=.6); self.gain("gain annoncé", FAUX, TEXTE); self.dire("Il vend 20 caisses, toutes à 450 dinars.", 2.4)
        cr = SurroundingRectangle(B[:20], color=ROUGE, buff=.12, stroke_width=5); self.play(Create(cr), run_time=.7); self.dire("Mais il n'a pas vendu les 20 premières. Il triche.", 2.8)
        # 3. la réalité
        self.dire("En réalité, ces 20 caisses sont les premières.", .3); self.play(*[b.animate.set_fill(OPT, 0) for b in B[20:]], *[b.animate.set_fill(ROUGE, .85) for b in B[:20]], FadeOut(cr), run_time=1.4); self.gain("gain réel", VRAI, ROUGE); self.dire("Le plan rapporte 9\u00a0171 dinars, et non 15\u00a0171.", 2.8)
        # 4. la règle
        re = Text("La règle : d'abord les caisses 1 à 20.", font_size=34, weight=SEMIBOLD, color=DOM).move_to([-1.5, 3.3, 0]); self.play(FadeIn(re), run_time=.5); self.dire("Il manquait une règle. On l'écrit, et on recommence.", 2.3); self.play(FadeOut(fr, tf), *[b.animate.set_fill(DOM, .85) for b in B[:20]], run_time=.7); self.play(LaggedStart(*[b.animate.set_fill(OPT, .9) for b in B[20:]], lag_ratio=.05), run_time=1.6); self.gain("gain réel", 12000, OPT); self.dire("Le meilleur plan est 40 caisses de yaourt : 12\u00a0000 dinars.", 3); self.vider()
        # 5. synthèse
        z = VGroup(*[Text(s, font_size=40) for s in ("Le solveur résout ce que l'on a écrit.", "Un résultat trop beau se vérifie à la main.", "Une règle oubliée se paie dans la réalité.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for m in z: self.play(FadeIn(m, run_time=.6)); self.wait(1.2)
        self.play(FadeIn(Text("OPTIM. Introduction à la recherche opérationnelle, chapitre 7. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
