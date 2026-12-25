"""Un moulin de plus (chapitre 8).   manim -qh --fps 30 INT_08_ANI.py Moulins
Données fictives du chapitre : quatre villages, moulins A et C, trois récoltes."""
import sys
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_08 import NORMALE, PLACE, RECOLTES, total
FOND, TEXTE, GRIS, DOM, OPT, ROUGE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2D21B", "#F2A08F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
nb = lambda v: f"{v:,.0f}".replace(",", "\u00a0")
X0 = {"C": -5.9, "AC": .9}
class Moulins(Scene):
    def dire(self, s, t=2.4):
        """Une phrase en bas de l'écran, remplacée par la suivante."""
        n = Text(s, font_size=32).to_edge(DOWN, buff=.35)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def vider(self): self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None
    def scene(self, c):
        """Les villages et les moulins d'un choix, à gauche ou à droite."""
        x = X0[c]; V = VGroup(*[VGroup(Circle(.3, color=GRIS, stroke_width=3).move_to([x + .3, 1.75 - .85 * j, 0]), Text(str(j + 1), font_size=24).move_to([x + .3, 1.75 - .85 * j, 0])) for j in range(4)]); M = {}
        for m, y in (("A", 1.5), ("C", -.35)):
            o = m in c; M[m] = VGroup(Rectangle(width=1.15, height=1.5, color=DOM if o else GRIS, stroke_width=4 if o else 2, stroke_opacity=1 if o else .4).move_to([x + 4.2, y, 0]), Text(m, font_size=30, weight=SEMIBOLD, color=TEXTE if o else GRIS).move_to([x + 5.05, y, 0]))
            if not o: M[m].add(Text("fermé", font_size=22, color=GRIS).move_to([x + 4.2, y, 0]))
        return V, M
    def saison(self, nom, s, dits, attente):
        """Une récolte : les olives partent, remplissent les moulins, et le coût s'affiche."""
        ti = Text(f"récolte {nom} : {round(120 * s)} tonnes", font_size=34, weight=SEMIBOLD).move_to([0, 3.35, 0]); self.play(FadeIn(ti), run_time=.4); L, R, K = VGroup(), VGroup(), VGroup()
        for c in ("C", "AC"):
            x = X0[c]; niv = {"A": 0, "C": 0}
            for j, q in enumerate(NORMALE):
                m = "A" if c == "AC" and j == 0 else "C"; L.add(Line([x + .62, 1.75 - .85 * j, 0], [x + 3.6, 1.5 if m == "A" else -.35, 0], color=DOM, stroke_width=1 + q * s * .16, stroke_opacity=.75)); niv[m] += q * s
            for m, v in niv.items():
                w = min(v, PLACE[m]); h = 1.44 * w / PLACE[m]; y = (1.5 if m == "A" else -.35) - .72
                if v: R.add(Rectangle(width=1.09, height=h, stroke_width=0, fill_color=DOM, fill_opacity=.75).move_to([x + 4.2, y + h / 2, 0]))
                if v > PLACE[m]: R.add(Text(f"{round(v - PLACE[m])} t perdues", font_size=26, color=ROUGE, weight=SEMIBOLD).move_to([x + 4.2, y - .25, 0]))
            K.add(Text(nb(total(c, s)), font_size=48, weight=SEMIBOLD, color=TEXTE).move_to([x + 2.6, -2.15, 0]))
        self.play(LaggedStart(*[Create(l) for l in L], lag_ratio=.08), run_time=1.2); self.play(FadeIn(R), run_time=.6); g = min((0, 1), key=lambda i: total(("C", "AC")[i], s)); K[g].set_color(OPT); self.play(FadeIn(K), run_time=.5); self.dire(dits, attente); self.play(FadeOut(ti, L, R, K), run_time=.5)
    def construct(self):
        a = Text("Faut-il ouvrir un moulin de plus ?", font_size=48, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.4); self.dire("On choisit les moulins avant de connaître la récolte.", 2.2); self.play(FadeOut(a, self.ph)); self.ph = None
        G = VGroup()
        for c, n in (("C", "Moulin C seul"), ("AC", "Moulins A et C")): V, M = self.scene(c); G.add(V, M["A"], M["C"], Text(n, font_size=30, weight=SEMIBOLD, color=DOM).move_to([X0[c] + 2.6, 2.7, 0]))
        G.add(Line([.15, 2.9, 0], [.15, -2.4, 0], color=GRIS, stroke_width=1.5)); self.play(FadeIn(G), run_time=.8); self.dire("Quatre villages livrent leurs olives. Comparons deux choix.", 2.4)
        self.saison("faible", .8, "Un seul moulin suffit. Le second coûte 56 de plus.", 2.4)
        self.saison("normale", 1, "Le moulin C est plein. Il suffit encore, de peu.", 2.4)
        self.saison("forte", 1.2, "Le moulin C refuse 24 tonnes. La perte est lourde.", 3)
        # moyenne
        ti = Text("coût moyen des trois récoltes, en milliers de dinars", font_size=32, weight=SEMIBOLD).move_to([0, 3.35, 0]); K = VGroup(*[Text(nb(sum(total(c, s) for s in RECOLTES.values()) / 3), font_size=60, weight=SEMIBOLD, color=k).move_to([X0[c] + 2.6, -2.1, 0]) for c, k in (("C", TEXTE), ("AC", OPT))]); self.play(FadeIn(ti, K), run_time=.6); self.dire("En moyenne, le second moulin fait gagner 44.", 2.8); self.dire("Il est comme une assurance : il coûte peu, et protège.", 2.8); self.vider()
        z = VGroup(*[Text(s, font_size=40) for s in ("Le meilleur choix d'une année normale", "n'est pas toujours le meilleur choix.", "Il faut essayer toutes les récoltes.")]).arrange(DOWN, buff=.55, aligned_edge=LEFT).shift(UP * .4)
        for m in z: self.play(FadeIn(m, run_time=.6)); self.wait(1)
        self.play(FadeIn(Text("OPTIM. Introduction à la recherche opérationnelle, chapitre 8. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.4)
