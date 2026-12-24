"""La position de stock (chapitre 4).   manim -qh --fps 30 STK_04_ANI.py Position
Données fictives du chapitre : 4 sacs par jour, commandes de 200, délai de 70 jours."""
from manim import *
FOND, TEXTE, GRIS, DOM, OPT, ROUGE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2D21B", "#F2A08F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE); MathTex.set_default(color=TEXTE)
d, Q, T, L = 4, 200, 50, 70
dep = lambda t: Q - d * ((t - 20) % T) if t >= 20 else 80 - d * t
pos = lambda t: 480 - d * (t % T)
class Position(Scene):
    def dire(self, s, t=2.4):
        """Une phrase en bas de l'écran, remplacée par la suivante."""
        n = Text(s, font_size=32).to_edge(DOWN, buff=.4)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def construct(self):
        # 1. la question
        a = Text("Quand faut-il commander ?", font_size=56, weight=SEMIBOLD).shift(UP * 1.6); self.play(Write(a), run_time=1.3); self.wait(.4)
        g = VGroup(*[Text(x, font_size=34) for x in ("On vend 4 sacs par jour.", "On commande 200 sacs à la fois.", "Le camion met 70 jours.")]).arrange(DOWN, aligned_edge=LEFT, buff=.42).next_to(a, DOWN, buff=.85)
        for x in g: self.play(FadeIn(x, run_time=.5)); self.wait(.9)
        self.wait(.6); self.play(FadeOut(a, g))
        c = MathTex(r"4\times 70=280", font_size=76).shift(UP * .6); self.play(Write(c), run_time=1.2); self.dire("Pendant le délai, on vend 280 sacs.", 2); self.dire("Mais le dépôt n'en contient jamais plus de 200 !", 2.4); self.play(FadeOut(c, self.ph)); self.ph = None
        # 2. les axes, le temps avance
        self.ax = ax = Axes(x_range=[0, 200, 50], y_range=[0, 520, 100], x_length=9.6, y_length=5.2, axis_config=dict(color=TEXTE, include_tip=False, include_ticks=False, stroke_width=2)).shift(LEFT * .55 + UP * .45)
        gx = VGroup(*[Text(str(q), font_size=22, color=GRIS).next_to(ax.c2p(q, 0), DOWN, buff=.15) for q in (50, 100, 150, 200)]); gy = VGroup(*[Text(str(v), font_size=22, color=GRIS).next_to(ax.c2p(0, v), LEFT, buff=.15) for v in (0, 200, 280, 480)]); lx = Text("jours", font_size=22, color=GRIS).next_to(ax.c2p(200, 0), RIGHT, buff=.3); ly = Text("sacs", font_size=24, color=GRIS).next_to(ax.c2p(0, 520), RIGHT, buff=.2)
        self.play(Create(ax), FadeIn(gx, gy, lx, ly), run_time=1)
        t = ValueTracker(.01)
        ld = always_redraw(lambda: self.dents_dep(t.get_value()))
        ed = Text("dépôt", font_size=28, color=DOM).next_to(ax.c2p(200, 80), RIGHT, buff=.25); self.add(ld); self.play(FadeIn(ed), t.animate.set_value(200), run_time=5, rate_func=linear)
        self.dire("Voici le dépôt. Les camions arrivent tous les 50 jours.", 2.2)
        # 3. la position
        self.dire("Ajoutons ce qui est déjà sur la route.", 1)
        lp = VMobject(stroke_color=TEXTE, stroke_width=5).set_points_as_corners([ax.c2p(*z) for i in range(4) for z in ((50 * i, 280), (50 * i, 480))] + [ax.c2p(200, 280)]); ep = Text("position", font_size=28).next_to(ax.c2p(200, 280), RIGHT, buff=.25)
        ld.clear_updaters(); route = VGroup(*[Polygon(*[ax.c2p(*z) for z in q], stroke_width=0, fill_color=TEXTE, fill_opacity=.13) for q in self.bandes()])
        self.play(FadeIn(route), run_time=1.2); self.play(Create(lp), FadeIn(ep), run_time=2.6); self.dire("Dépôt, plus commandes en route : c'est la position de stock.", 2.8)
        # 4. la règle
        lr = DashedLine(ax.c2p(0, 280), ax.c2p(200, 280), color=OPT, stroke_width=4, dash_length=.14); self.play(Create(lr), run_time=1); self.play(gy[2].animate.set_color(OPT)); self.dire("La règle : commander quand la position atteint 280.", 2.4)
        for u in (50, 100):
            p1 = Dot(ax.c2p(u, 280), radius=.12, color=OPT); p2 = Dot(ax.c2p(u + L, 0), radius=.12, color=DOM); f = CurvedArrow(p1.get_center(), p2.get_center(), angle=-.55, color=OPT, stroke_width=4, tip_length=.2)
            self.play(FadeIn(p1, scale=2), run_time=.4); self.play(Create(f), run_time=1.3); self.play(FadeIn(p2, scale=2), run_time=.4)
            self.dire("On commande le jour 50. Le camion arrive le jour 120, à dépôt vide." if u == 50 else "On commande le jour 100. Le camion arrive le jour 170, à dépôt vide.", 2.4 if u == 50 else 2)
        # 5. la preuve
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None
        f1 = MathTex(r"S(t+L)=P(t)-V(t,t+L)", font_size=64).shift(UP * 1.8); self.play(Write(f1), run_time=1.6); self.dire("Le dépôt de demain, c'est la position d'aujourd'hui moins les ventes.", 3)
        f2 = MathTex(r"0=r-d\,L\quad\iff\quad r=d\,L", font_size=68, color=OPT).shift(DOWN * .2); self.play(Write(f2), run_time=1.4); self.dire("La même règle vaut pour tous les délais.", 2.6)
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(x, font_size=40) for x in ("On compte aussi les camions en route.", "Le point de commande couvre les ventes du délai.", "Un long délai ne remplit pas le dépôt.")]).arrange(DOWN, buff=.65, aligned_edge=LEFT)
        for x in z: self.play(FadeIn(x, run_time=.6)); self.wait(1.2)
        self.play(FadeIn(Text("OPTIM. Gestion des stocks, chapitre 4. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.5))); self.wait(2.4)
    def dents_dep(self, fin):
        p = [(0, 80)]
        for s in (20, 70, 120, 170):
            if s >= fin: break
            p += [(s, 0), (s, 200)]
        p.append((fin, max(0, p[-1][1] - d * (fin - p[-1][0])))); P = [self.ax.c2p(*z) for z in p]
        return VGroup(Polygon(self.ax.c2p(0, 0), *P, self.ax.c2p(fin, 0), stroke_width=0, fill_color=DOM, fill_opacity=.25), VMobject(stroke_color=DOM, stroke_width=5).set_points_as_corners(P))
    def bandes(self):
        """Ce qui est en route : entre le dépôt et la position, morceau par morceau."""
        e = [0, 20, 50, 70, 100, 120, 150, 170, 200]; o = []
        for a, b in zip(e, e[1:]): m = (a + b) / 2; k = d * (b - a) / 2; o.append([(a, dep(m) + k), (b, dep(m) - k), (b, pos(m) - k), (a, pos(m) + k)])
        return o
