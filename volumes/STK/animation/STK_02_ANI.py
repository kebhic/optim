"""Le stock en dents de scie (chapitre 2).   manim -qh --fps 30 STK_02_ANI.py Stock
Données fictives du chapitre : D = 1200, K = 5000, h = 300."""
from manim import *
import numpy as np
FOND, TEXTE, GRIS, DOM, OPT, ROUGE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2D21B", "#F2A08F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE); MathTex.set_default(color=TEXTE)
D, K, H = 1200, 5000, 300
cc = lambda q: D * K / q; cg = lambda q: H * q / 2; C = lambda q: cc(q) + cg(q)
nb = lambda v: f"{v:,.0f}".replace(",", "\u00a0")
class Stock(Scene):
    def dire(self, s, t=2.6):
        """Une phrase en bas de l'écran, remplacée par la suivante."""
        n = Text(s, font_size=32).to_edge(DOWN, buff=.45)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def construct(self):
        # 1. la question
        a = Text("Combien commander à la fois ?", font_size=56, weight=SEMIBOLD); self.play(Write(a, run_time=1.4)); self.wait(.8)
        d = VGroup(*[Text(s, font_size=34) for s in ("1 200 sacs vendus par an", "5 000 dinars par camion", "300 dinars pour garder un sac un an")]).arrange(DOWN, aligned_edge=LEFT, buff=.38).next_to(a, DOWN, buff=.8)
        self.play(a.animate.shift(UP * 1.1), run_time=.6); d.next_to(a, DOWN, buff=.8)
        for x in d: self.play(FadeIn(x, run_time=.5)); self.wait(.7)
        self.wait(1.2); self.play(FadeOut(a, d))
        # 2. le stock dans le temps
        q = ValueTracker(400)
        ax = Axes(x_range=[0, 12, 2], y_range=[0, 460, 100], x_length=6.0, y_length=4.1, axis_config=dict(color=TEXTE, include_tip=False, stroke_width=2), y_axis_config=dict(include_numbers=False)).to_edge(LEFT, buff=1.05).shift(UP * .45)
        lx = Text("mois", font_size=24, color=GRIS).next_to(ax.x_axis.get_end(), DOWN, buff=.18); ly = Text("stock", font_size=24, color=GRIS).next_to(ax.y_axis.get_end(), UP, buff=.12)
        gx = VGroup(*[Text(str(m), font_size=22, color=GRIS).next_to(ax.c2p(m, 0), DOWN, buff=.15) for m in (2, 4, 6, 8, 10)]); gy = VGroup(*[Text(str(v), font_size=22, color=GRIS).next_to(ax.c2p(0, v), LEFT, buff=.15) for v in (100, 200, 300, 400)])
        def scie():
            v = q.get_value(); T = v / D * 12; p = [(0, 0), (0, v)]; t = 0
            while t + T <= 12 + 1e-9:
                t += T; p.append((t, 0))
                if t < 12 - 1e-6: p.append((t, v))
            if t < 12 - 1e-6: p += [(12, v - (12 - t) / 12 * D), (12, 0)]
            P = [ax.c2p(*z) for z in p]; L = P[1:-1] if p[-1] == (12, 0) and len(p) > 2 and p[-2][0] == 12 else P[1:]
            return VGroup(Polygon(*P, stroke_width=0, fill_color=DOM, fill_opacity=.25), VMobject(stroke_color=DOM, stroke_width=4).set_points_as_corners(L))
        dents = always_redraw(scie)
        moy = always_redraw(lambda: DashedLine(ax.c2p(0, q.get_value() / 2), ax.c2p(12, q.get_value() / 2), color=TEXTE, stroke_width=2.5, dash_length=.12))
        titre = always_redraw(lambda: Text(f"Commandes de {q.get_value():.0f} sacs", font_size=30, weight=SEMIBOLD).move_to([ax.get_center()[0], 3.45, 0]))
        self.play(Create(ax), FadeIn(lx, ly, gx, gy), run_time=1); s0 = scie(); self.play(Create(s0[1], run_time=2), FadeIn(s0[0], run_time=2)); self.remove(s0, *s0); self.add(dents, titre)
        self.dire("Le stock descend, puis le camion arrive.", 2)
        self.add(moy); self.dire("En moyenne, on garde la moitié d'une commande.", 2.4)
        self.play(q.animate.set_value(100), run_time=3); self.dire("De petites commandes : peu de stock, mais douze camions.", 2.4)
        # 3. les deux coûts
        bx = Axes(x_range=[0, 480, 100], y_range=[0, 130000, 30000], x_length=5.0, y_length=4.1, axis_config=dict(color=TEXTE, include_tip=False, stroke_width=2)).to_edge(RIGHT, buff=.75).shift(UP * .45)
        hx = VGroup(*[Text(str(v), font_size=22, color=GRIS).next_to(bx.c2p(v, 0), DOWN, buff=.15) for v in (100, 200, 300, 400)]); hy = VGroup(*[Text(nb(v), font_size=20, color=GRIS).next_to(bx.c2p(0, v), LEFT, buff=.12) for v in (30000, 60000, 90000, 120000)])
        t2 = Text("Coût d'une année, en dinars", font_size=30, weight=SEMIBOLD).move_to([bx.get_center()[0], 3.45, 0])
        self.play(Create(bx), FadeIn(hx, hy, t2), run_time=1)
        g = lambda f, c, w, a=52, b=460: bx.plot(f, x_range=[a, b, 2], color=c, stroke_width=w, use_smoothing=False)
        c1, c2, c3 = g(cc, ROUGE, 3), g(cg, GRIS, 3), g(C, DOM, 6)
        e1 = Text("camions", font_size=22, color=ROUGE).next_to(bx.c2p(425, cc(425)), UP, buff=.22); e2 = Text("garde", font_size=22, color=GRIS).next_to(bx.c2p(415, cg(415)), DR, buff=.05)
        self.play(Create(c1), FadeIn(e1), run_time=1.6); self.dire("Plus on commande à la fois, moins on paie de camions.", 1.8)
        self.play(Create(c2), FadeIn(e2), run_time=1.6); self.dire("Mais plus on commande à la fois, plus on garde de stock.", 1.8)
        self.play(Create(c3), run_time=1.8); self.dire("Le coût total est la somme des deux.", 1.4)
        pt = always_redraw(lambda: VGroup(DashedLine(bx.c2p(q.get_value(), 0), bx.c2p(q.get_value(), C(q.get_value())), color=TEXTE, stroke_width=2, dash_length=.1), Dot(bx.c2p(q.get_value(), C(q.get_value())), radius=.11, color=OPT)))
        val = always_redraw(lambda: Text(nb(round(C(q.get_value()) / 100) * 100), font_size=26, color=OPT, weight=SEMIBOLD).next_to(bx.c2p(min(max(q.get_value(), 150), 380), C(q.get_value())), UP, buff=.3))
        self.add(pt, val); self.dire("Changeons la taille des commandes.", .6)
        self.play(q.animate.set_value(400), run_time=5, rate_func=linear); self.wait(.6); self.play(q.animate.set_value(200), run_time=3); self.wait(.3)
        self.dire("Le point le plus bas : 200 sacs, 60 000 dinars.", 2.2); eg = VGroup(Dot(bx.c2p(200, 30000), radius=.09, color=TEXTE), Text("30 000 chacun", font_size=22).next_to(bx.c2p(205, 7500), RIGHT, buff=.1))
        self.play(FadeIn(eg)); self.dire("À cet endroit, les deux coûts sont égaux.", 2.6)
        # 4. la formule
        [m.clear_updaters() for m in self.mobjects]; self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None; q.clear_updaters()
        f1 = MathTex(r"C(Q)=\frac{D}{Q}\,K+\frac{Q}{2}\,h", font_size=60).shift(UP * 2.2)
        f2 = MathTex(r"C(Q)=\sqrt{2KDh}+\left(\sqrt{\frac{DK}{Q}}-\sqrt{\frac{hQ}{2}}\right)^{2}", font_size=54).shift(UP * .55)
        self.play(Write(f1), run_time=1.5); self.dire("Pour le démontrer, on écrit le coût autrement.", 1.4)
        self.play(TransformFromCopy(f1, f2), run_time=1.6); self.dire("Une constante, plus un carré. Un carré n'est jamais négatif.", 2.8)
        f3 = MathTex(r"\frac{DK}{Q}=\frac{hQ}{2}", r"\iff", r"Q^{*}=\sqrt{\frac{2KD}{h}}", font_size=58).shift(DOWN * 1.35); f3[2].set_color(OPT)
        self.dire("Le coût est minimal quand le carré est nul.", .8); self.play(Write(f3), run_time=2); self.wait(2.2)
        f4 = MathTex(r"Q^{*}=\sqrt{\frac{2\times 5\,000\times 1\,200}{300}}=\sqrt{40\,000}=200", font_size=54, color=OPT).shift(DOWN * 1.35)
        self.play(FadeOut(f3), FadeIn(f4)); self.dire("Pour notre magasin, on retrouve 200 sacs.", 2.8)
        # 5. synthèse
        [m.clear_updaters() for m in self.mobjects]; self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(s, font_size=40) for s in ("Deux coûts s'opposent.", "La meilleure taille les rend égaux.", "La formule est une racine carrée.")]).arrange(DOWN, buff=.65, aligned_edge=LEFT)
        for x in z: self.play(FadeIn(x, run_time=.6)); self.wait(1.2)
        self.play(FadeIn(Text("OPTIM. Gestion des stocks, chapitre 2. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.5))); self.wait(2.4)
