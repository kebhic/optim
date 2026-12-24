"""Une remise sur toute la commande (chapitre 3).   manim -qh --fps 30 STK_03_ANI.py Remise
Données fictives du chapitre : prix 1 500, 1 440 dès 300 sacs, 1 425 dès 600 sacs."""
from manim import *
FOND, TEXTE, GRIS, DOM, OPT, ROUGE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2D21B", "#F2A08F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE); MathTex.set_default(color=TEXTE)
D, K, S, C = 1200, 5000, [0, 300, 600], [1500, 1440, 1425]
F = lambda j, q: (D * C[j] + D * K / q + (.12 * C[j] + 120) * q / 2) / 1000
rang = lambda q: sum(q >= s - 1e-6 for s in S) - 1
nb = lambda v: f"{v:,.0f}".replace(",", "\u00a0")
class Remise(Scene):
    def dire(self, s, t=2.4):
        """Une phrase en bas de l'écran, remplacée par la suivante."""
        n = Text(s, font_size=32).to_edge(DOWN, buff=.4)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def arc(self, j, a, b, c, w): return self.ax.plot(lambda q: F(j, q), x_range=[a, b, 4], color=c, stroke_width=w, use_smoothing=False)
    def construct(self):
        # 1. la question
        a = Text("Le prix le plus bas est-il le meilleur ?", font_size=52, weight=SEMIBOLD).shift(UP * 1.6); self.play(Write(a), run_time=1.5); self.wait(.5)
        g = VGroup(*[Text(x, font_size=34) for x in ("1 500 dinars le sac", "1 440 dinars à partir de 300 sacs", "1 425 dinars à partir de 600 sacs")]).arrange(DOWN, aligned_edge=LEFT, buff=.42).next_to(a, DOWN, buff=.85)
        for x in g: self.play(FadeIn(x, run_time=.5)); self.wait(1)
        self.dire("La remise porte sur toute la commande.", 2); self.play(FadeOut(a, g, self.ph)); self.ph = None
        # 2. trois courbes
        self.ax = ax = Axes(x_range=[80, 800, 100], y_range=[1760, 1900, 20], x_length=10.2, y_length=4.9, axis_config=dict(color=TEXTE, include_tip=False, include_ticks=False, stroke_width=2)).shift(RIGHT * .5 + UP * .5)
        o = ax.c2p(80, 1760); gx = VGroup(*[Text(str(q), font_size=22, color=GRIS).move_to([ax.c2p(q, 0)[0], o[1] - .28, 0]) for q in (200, 300, 400, 500, 600, 700)]); gy = VGroup(*[Text(nb(v * 1000), font_size=22, color=GRIS).move_to([o[0] - .75, ax.c2p(80, v)[1], 0]) for v in (1800, 1840, 1880)])
        ly = Text("coût total d'une année, en dinars", font_size=24, color=GRIS).next_to(ax.c2p(80, 1900), RIGHT, buff=.2); lx = Text("sacs par commande", font_size=22, color=GRIS).move_to([ax.c2p(720, 0)[0], o[1] - .62, 0])
        self.play(Create(ax), FadeIn(gx, gy, ly, lx), run_time=1.1)
        T = [self.arc(j, x, 800, GRIS, 2.5) for j, x in ((0, 100), (1, 95), (2, 95))]; e = [Text(f"{nb(c)} DA", font_size=24, color=GRIS).next_to(ax.c2p(800, F(j, 800)), RIGHT, buff=.12) for j, c in enumerate(C)]
        T[0] = self.arc(0, 100, 465, GRIS, 2.5); e[0].next_to(ax.c2p(465, F(0, 465)), RIGHT, buff=.15)
        for j, s in enumerate(("Au prix de 1 500, voici le coût total : achats, camions et garde.", "Au prix de 1 440, toute la courbe descend.", "Au prix de 1 425, elle descend encore un peu.")): self.play(Create(T[j]), FadeIn(e[j]), run_time=1.6); self.dire(s, 1.9)
        # 3. la vraie courbe
        self.dire("Mais chaque prix demande une quantité minimale.", 1.8)
        se = VGroup(*[DashedLine(ax.c2p(q, 1760), ax.c2p(q, 1892), color=TEXTE, stroke_width=2, dash_length=.1) for q in S[1:]]); self.play(Create(se), run_time=1)
        V = [self.arc(0, 100, 300, DOM, 7), self.arc(1, 300, 600, DOM, 7), self.arc(2, 600, 800, DOM, 7)]
        saut = lambda j, q: VGroup(Circle(radius=.085, color=DOM, stroke_width=4, fill_color=FOND, fill_opacity=1).move_to(ax.c2p(q, F(j - 1, q))), Dot(ax.c2p(q, F(j, q)), radius=.09, color=DOM))
        J = [saut(1, 300), saut(2, 600)]
        self.play(Create(V[0]), run_time=1.6); self.play(FadeIn(J[0], run_time=.4)); self.play(Create(V[1]), run_time=1.6); self.play(FadeIn(J[1], run_time=.4)); self.play(Create(V[2]), run_time=1.2)
        self.play(*[FadeOut(m) for m in T + e], run_time=.5); self.dire("À chaque seuil, le coût saute vers le bas.", 2.4)
        # 4. comparer
        def cand(q, col=TEXTE, d=UP): p = Dot(ax.c2p(q, F(rang(q), q)), radius=.13, color=col); return VGroup(p, Text(f"{q} sacs : {nb(F(rang(q), q) * 1000)}", font_size=24, color=col, weight=SEMIBOLD).next_to(p, d, buff=.2))
        self.dire("Comparons le meilleur choix pour chaque prix.", 1.2)
        c0 = cand(200, d=DOWN); c0[1].scale(.92).shift(LEFT * .1); c1 = cand(300, d=DOWN); c1[1].shift(RIGHT * 1.6); c2 = cand(600, d=DOWN); c2[1].shift(RIGHT * 1.6)
        self.play(FadeIn(c0)); self.dire("À 1 500 dinars : 200 sacs, comme au chapitre 2.", 2)
        self.play(FadeIn(c1)); self.dire("À 1 440 dinars : le seuil, 300 sacs.", 2)
        self.play(FadeIn(c2)); self.dire("À 1 425 dinars : le seuil, 600 sacs. C'est trop de stock.", 2.6)
        self.play(c1.animate.set_color(OPT), c0.animate.set_opacity(.45), c2.animate.set_opacity(.45)); self.play(Indicate(c1[0], color=OPT, scale_factor=1.6)); self.dire("Le meilleur choix est 300 sacs. Le magasin gagne 68 080 dinars.", 3)
        # 5. la méthode
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None
        f = MathTex(r"x_j=\max\left(\sqrt{\frac{2KD}{h_j}}\,,\;q_j\right)", font_size=64).shift(UP * 1.7); self.play(Write(f), run_time=1.6); self.dire("Pour chaque prix : la formule, ou le seuil si elle est trop petite.", 2.8)
        f2 = MathTex(r"\min\,\{F_0(x_0),\;F_1(x_1),\;F_2(x_2)\}", font_size=60, color=OPT).shift(DOWN * .6); self.play(Write(f2), run_time=1.4); self.dire("Puis on compare les coûts totaux.", 2.6)
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(x, font_size=40) for x in ("Une remise fait sauter le coût.", "La meilleure commande est souvent un seuil.", "Le prix le plus bas n'est pas toujours le meilleur.")]).arrange(DOWN, buff=.65, aligned_edge=LEFT)
        for x in z: self.play(FadeIn(x, run_time=.6)); self.wait(1.2)
        self.play(FadeIn(Text("OPTIM. Gestion des stocks, chapitre 3. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.5))); self.wait(2.4)
