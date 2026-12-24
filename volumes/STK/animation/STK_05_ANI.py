"""La courbe ABC (chapitre 5).   manim -qh --fps 30 STK_05_ANI.py Courbe
Données fictives du chapitre : dix articles, 3 514 000 dinars par an, 60 commandes."""
from manim import *
FOND, TEXTE, GRIS, DOM, OPT, ROUGE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2D21B", "#F2A08F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE); MathTex.set_default(color=TEXTE)
D = [("Briques", 100), ("Carrelage", 360), ("Ciment", 1800), ("Clous", 36), ("Colle", 16), ("Fer", 900), ("Joints", 4), ("Peinture", 225), ("Pinceaux", 9), ("Robinets", 64)]
V = sum(x for _, x in D); n1 = [18, 13, 8, 7, 4, 3, 3, 2, 1, 1]
nb = lambda v: f"{v:,.0f}".replace(",", "\u00a0")
class Courbe(Scene):
    def dire(self, s, t=2.4):
        """Une phrase en bas de l'écran, remplacée par la suivante."""
        n = Text(s, font_size=32).to_edge(DOWN, buff=.4)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def construct(self):
        # 1. la question
        a = Text("Quels articles suivre de près ?", font_size=54, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.4); self.dire("Un magasin a dix articles, et un seul gérant.", 2); self.play(FadeOut(a, self.ph)); self.ph = None
        # 2. les barres, dans le désordre, puis rangées
        x = lambda k: -5.35 + k * 1.19; b0 = -1.75; H = 4.3 / 1800
        g = [VGroup(Rectangle(width=.8, height=max(.03, v * H), stroke_width=0, fill_color=DOM, fill_opacity=.85).move_to([x(k), b0 + max(.03, v * H) / 2, 0]), Text(s, font_size=20, color=GRIS).move_to([x(k), b0 - .28, 0])) for k, (s, v) in enumerate(D)]
        sol = Line([x(0) - .6, b0, 0], [x(9) + .6, b0, 0], color=TEXTE, stroke_width=2); ti = Text("valeur annuelle : ventes × prix d'achat", font_size=26, color=GRIS).move_to([2.6, 2.9, 0])
        self.play(Create(sol), FadeIn(ti), LaggedStart(*[GrowFromEdge(m[0], DOWN) for m in g], lag_ratio=.08), *[FadeIn(m[1]) for m in g], run_time=1.8); self.dire("Chaque barre est la valeur d'un article sur une année.", 2)
        o = sorted(range(10), key=lambda k: -D[k][1]); self.play(*[g[k].animate.shift(RIGHT * (x(j) - x(k))) for j, k in enumerate(o)], run_time=2.2); g = [g[k] for k in o]; w = [D[k][1] for k in o]
        self.dire("On les range, de la plus grande à la plus petite.", 2)
        # 3. la courbe cumulée
        self.play(FadeOut(ti), *[m[0].animate.set_fill(opacity=.35) for m in g], run_time=.6); Hc = 4.3 / V; c = 0; P = [[x(0) - .6, b0, 0]]; pts = []
        self.dire("Additionnons, article après article.", .5)
        for k, v in enumerate(w):
            c += v; p = [x(k), b0 + c * Hc, 0]; d = Dot(p, radius=.09, color=TEXTE); s = Line(P[-1], p, color=TEXTE, stroke_width=5); P.append(p); q = Text(f"{100 * c / V:.0f} %", font_size=24, weight=SEMIBOLD).next_to(p, UP if k else LEFT, buff=.16); 
            if k < 3: self.play(Create(s), FadeIn(d, q), run_time=.9); self.wait(.35); pts += [s, d, q]
            else: self.play(Create(s), FadeIn(d), run_time=.3); pts += [s, d]
        self.wait(.5); self.dire("Trois articles sur dix portent 87 % de la valeur.", 2.6)
        A = [Rectangle(width=1.19 * m, height=5.3, stroke_width=0, fill_color=co, fill_opacity=op).move_to([(x(i) + x(i + m - 1)) / 2, b0 + 2.45, 0]).set_z_index(-1) for i, m, co, op in ((0, 3, DOM, .22), (3, 2, DOM, .12), (5, 5, GRIS, .08))]
        L = [Text(s, font_size=40, weight=SEMIBOLD).move_to([r.get_center()[0], b0 + 1.6 if s != "A" else b0 + 4.75, 0]) for s, r in zip("ABC", A)]; L[0].move_to([x(0), b0 + 4.75, 0])
        for r, s in zip(A, L): self.play(FadeIn(r, s), run_time=.5)
        self.dire("C'est le classement A, B, C.", 2)
        # 4. partager les commandes
        self.play(*[FadeOut(m) for m in pts + A + L], *[m[0].animate.set_fill(opacity=.85) for m in g], run_time=.7)
        t0 = Text("60 commandes par an", font_size=32, weight=SEMIBOLD).move_to([1.9, 2.9, 0]); no = [Text("6", font_size=30, color=ROUGE, weight=SEMIBOLD).move_to([x(k), b0 - .72, 0]) for k in range(10)]; s0 = Text("stock moyen : 292 833 DA", font_size=32, color=ROUGE).move_to([1.9, 2.25, 0])
        self.play(FadeIn(t0), *[FadeIn(m) for m in no]); self.dire("L'habitude : 6 commandes pour chaque article.", 1.2); self.play(FadeIn(s0)); self.wait(1.4)
        f = MathTex(r"n_j\ \propto\ \sqrt{v_j}", font_size=60, color=OPT).move_to([1.9, 1.15, 0]); self.play(Write(f), run_time=1.1); self.dire("Mieux : suivre la racine carrée de la valeur.", 1.4)
        nn = [Text(str(q), font_size=30, color=OPT, weight=SEMIBOLD).move_to(m) for q, m in zip(n1, no)]; s1 = Text("stock moyen : 162 853 DA", font_size=32, color=OPT).move_to(s0); self.play(*[ReplacementTransform(a_, b_) for a_, b_ in zip(no, nn)], ReplacementTransform(s0, s1), run_time=1.6)
        self.dire("Toujours 60 commandes, mais 44 % de stock en moins.", 3)
        # 5. synthèse
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(s, font_size=40) for s in ("Peu d'articles portent presque toute la valeur.", "On partage les commandes selon la racine carrée.", "Un petit article peut quand même être vital.")]).arrange(DOWN, buff=.65, aligned_edge=LEFT)
        for m in z: self.play(FadeIn(m, run_time=.6)); self.wait(1.2)
        self.play(FadeIn(Text("OPTIM. Gestion des stocks, chapitre 5. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.5))); self.wait(2.4)
