"""Le dernier coin (chapitre 4).   manim -qh --fps 30 INT_04_ANI.py Droite
Données fictives du chapitre : la laiterie, x + 2y <= 40 et 3x + 14y <= 168."""
import sys
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_04 import DOM as COINS
FOND, TEXTE, GRIS, DOM, OPT, ROUGE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2D21B", "#F2A08F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
P = lambda x, y: np.array([-5.6 + .215 * x, -2.3 + .25 * y, 0])
nb = lambda v: f"{v:,.0f}".replace(",", "\u00a0")
class Droite(Scene):
    def dire(self, s, t=2.4):
        """Une phrase en bas de l'écran, remplacée par la suivante."""
        n = Text(s, font_size=32).to_edge(DOWN, buff=.35)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def vider(self):
        for m in self.mobjects: m.clear_updaters()
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None
    def zone(self, pts, o=.3): return Polygon(*[P(*p) for p in pts], stroke_width=0, fill_color=DOM, fill_opacity=o)
    def construct(self):
        a = Text("Où est le meilleur plan ?", font_size=52, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.3); self.dire("Une laiterie fabrique du yaourt et du fromage.", 2); self.play(FadeOut(a, self.ph)); self.ph = None
        # 1. les axes
        ax = VGroup(Line(P(0, 0), P(53, 0), stroke_width=3), Line(P(0, 0), P(0, 21.5), stroke_width=3), *[Text(str(v), font_size=22, color=GRIS).move_to(P(v, 0) + DOWN * .27) for v in (0, 10, 20, 30, 40)], *[Text(str(v), font_size=22, color=GRIS).move_to(P(0, v) + LEFT * .35) for v in (10, 20)], Text("yaourt", font_size=26).move_to(P(50, 0) + DOWN * .3), Text("fromage", font_size=26).move_to(P(0, 22.6) + RIGHT * .3))
        self.play(FadeIn(ax), run_time=.7); d = Dot(P(10, 14), color=TEXTE, radius=.1); e = Text("10 yaourt, 14 fromage", font_size=26).next_to(d, RIGHT, buff=.15); self.play(FadeIn(d, e), run_time=.5); self.dire("Un plan est un point.", 1.8); self.play(FadeOut(e), run_time=.3)
        # 2. le domaine
        z = self.zone([(0, 0), (52, 0), (52, 20.5), (0, 20.5)], .18); self.play(FadeIn(z), run_time=.5); L = Line(P(0, 20), P(40, 0), color=DOM, stroke_width=4); tl = Text("lait", font_size=26, color=DOM).move_to(P(20, 11.7)); self.play(Create(L), FadeIn(tl), run_time=.8); z2 = self.zone([(0, 0), (40, 0), (28, 6), (0, 20)], .24); self.play(FadeOut(z), FadeIn(z2), run_time=.7); self.dire("D'un côté le lait suffit, de l'autre il manque.", 1.9)
        T = Line(P(0, 12), P(51, 168 / 14 - 3 * 51 / 14), color=DOM, stroke_width=4); tt = Text("travail", font_size=26, color=DOM).move_to(P(48, 3.6)); self.play(Create(T), FadeIn(tt), run_time=.8); D = self.zone(COINS, .34); self.play(FadeOut(z2), FadeIn(D), d.animate.set_color(ROUGE), run_time=.7); self.dire("Le travail coupe aussi. Ce point n'est plus possible.", 2.1); self.play(FadeOut(d), L.animate.set_stroke(opacity=.45), T.animate.set_stroke(opacity=.45), run_time=.4); self.dire("Il reste tous les plans possibles.", 1.6)
        # 3. pousser la droite
        c, g = ValueTracker(3200), ValueTracker(300); self.suivre = False; haut = lambda: max(g.get_value() * x + 800 * y for x, y in COINS); val = lambda: haut() if self.suivre else c.get_value()
        def droite():
            u, v = g.get_value(), val(); y0 = v / 800; x1 = v / u; A = (0, y0) if y0 <= 21 else ((v - 800 * 21) / u, 21); B = (x1, 0) if x1 <= 53 else (53, (v - u * 53) / 800); return Line(P(*A), P(*B), color=TEXTE, stroke_width=6)
        l = always_redraw(droite); cadre = always_redraw(lambda: Text(f"{nb(round(val(), -2))} DA", font_size=46, weight=SEMIBOLD, color=OPT if abs(val() - haut()) < 40 else TEXTE).move_to([4.6, 2.6, 0])); lg = Text("gain du plan", font_size=24, color=GRIS).move_to([4.6, 3.2, 0])
        self.play(FadeIn(l, cadre, lg), run_time=.5); self.dire("Sur cette droite, tous les plans rapportent 3\u00a0200 dinars.", 2.3); self.dire("On pousse la droite pour gagner plus.", .3); self.play(c.animate.set_value(13200), run_time=5, rate_func=linear)
        o = Dot(P(28, 6), color=OPT, radius=.15); eo = Text("28 yaourt, 6 fromage", font_size=30, color=OPT, weight=SEMIBOLD).move_to(P(28, 6) + np.array([2.25, .75, 0])); self.play(FadeIn(o, eo), run_time=.4); self.dire("Le dernier point touché est un coin.", 2.8)
        # 4. tourner
        self.play(FadeOut(eo), run_time=.3); lx = always_redraw(lambda: Text(f"yaourt : {g.get_value():.0f} DA la caisse", font_size=28, color=GRIS).move_to([4.3, 1.9, 0])); self.play(FadeIn(lx), run_time=.3); self.dire("Si le yaourt rapporte plus, la droite tourne.", .3); self.suivre = True; self.play(g.animate.set_value(400), run_time=3); s = Line(P(28, 6), P(40, 0), color=OPT, stroke_width=12); self.play(FadeIn(s), run_time=.4); self.dire("À 400 dinars, elle touche tout un côté.", 2.2)
        self.play(FadeOut(s, o), run_time=.3); self.play(g.animate.set_value(500), run_time=2); o2 = Dot(P(40, 0), color=OPT, radius=.15); self.play(FadeIn(o2), run_time=.3); self.dire("Au-delà, le meilleur coin change : 40 yaourt.", 2.6); self.vider()
        # 5. synthèse
        z = VGroup(*[Text(s, font_size=40) for s in ("Dessiner tous les plans possibles.", "Pousser la droite jusqu'au dernier coin.", "Calculer ce coin avec deux équations.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for m in z: self.play(FadeIn(m, run_time=.6)); self.wait(1.1)
        self.play(FadeIn(Text("OPTIM. Introduction à la recherche opérationnelle, chapitre 4. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
