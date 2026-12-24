"""Deux gérants, les mêmes clients (chapitre 8).   manim -qh --fps 30 STK_08_ANI.py Suivis
Données fictives du chapitre : ventes de Poisson (4 sacs par jour), délai de 15 jours."""
import random, sys
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_08 import poisson, suivre
FOND, TEXTE, GRIS, DOM, OPT, ROUGE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2D21B", "#F2A08F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE); MathTex.set_default(color=TEXTE)
class Suivis(Scene):
    def dire(self, s, t=2.4):
        """Une phrase en bas de l'écran, remplacée par la suivante."""
        n = Text(s, font_size=32).to_edge(DOWN, buff=.4)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def construct(self):
        # 1. la question
        a = Text("Surveiller, ou regarder le calendrier ?", font_size=50, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.4); self.dire("Deux magasins vendent le même ciment, aux mêmes clients.", 2.2); self.play(FadeOut(a, self.ph)); self.ph = None
        # 2. les deux suivis avancent ensemble
        g = random.Random(5); D = [poisson(4, g) for _ in range(220)]; J = 220
        S = [suivre(D, lambda j, p: 200 if p <= 75 else 0, 180), suivre(D, lambda j, p: 287 - p if j % 50 == 10 else 0, 180)]
        X = lambda j: -5.9 + j * .0555; base = (.62, -2.55); u = .0098; av = ValueTracker(0); gr = []
        for (t, com, liv), y0, nom in zip(S, base, ("Le premier surveille son dépôt.", "Le second commande tous les 50 jours.")):
            ax = VGroup(Line([X(0), y0, 0], [X(J), y0, 0], color=TEXTE, stroke_width=2), Line([X(0), y0, 0], [X(0), y0 + 2.45, 0], color=TEXTE, stroke_width=2)); gr.append((ax, Text(nom, font_size=26, weight=SEMIBOLD).move_to([X(0), y0 + 2.75, 0], aligned_edge=LEFT)))
        def courbe(t, y0):
            def f():
                m = av.get_value(); p = [(x, y) for x, y in t if x <= m]; x, y = p[-1]; q = next(((c, d) for c, d in t if c > m), None)
                if q: p.append((m, y + (q[1] - y) * (m - x) / (q[0] - x)))
                return VMobject(stroke_color=DOM, stroke_width=4).set_points_as_corners([[X(c), y0 + d * u, 0] for c, d in (p if len(p) > 1 else p * 2)])
            return always_redraw(f)
        co = [courbe(s[0], y0) for s, y0 in zip(S, base)]; seuil = DashedLine([X(0), base[0] + 75 * u, 0], [X(J), base[0] + 75 * u, 0], color=GRIS, stroke_width=2)
        self.play(*[Create(z[0]) for z in gr], *[FadeIn(z[1]) for z in gr], run_time=1); self.play(Create(seuil), FadeIn(Text("75", font_size=20, color=GRIS).move_to([X(0) - .3, base[0] + 75 * u, 0])), run_time=.6); self.add(*co)
        marques = [sorted([(j, q, y0) for (t, com, liv), y0 in zip(S, base) for j, q in com])][0]; vus = 0
        def aller(m, v):
            nonlocal vus
            while vus < len(marques) and marques[vus][0] <= m:
                j, q, y0 = marques[vus]; vus += 1
                self.play(av.animate.set_value(j), run_time=max(.15, (j - av.get_value()) / v), rate_func=linear); y = next(d for c, d in reversed(S[0 if y0 == base[0] else 1][0]) if c <= j)
                k = VGroup(Dot([X(j), y0 + y * u, 0], radius=.08, color=OPT), Text(str(q), font_size=24, color=OPT, weight=SEMIBOLD).move_to([X(j) + .05, y0 + y * u + .3, 0])); self.play(FadeIn(k), run_time=.2)
            self.play(av.animate.set_value(m), run_time=max(.15, (m - av.get_value()) / v), rate_func=linear)
        self.dire("En jaune : la quantité commandée.", .2); aller(100, 24); self.dire("En haut, toujours 200 sacs, mais à des dates variables.", .2); aller(160, 22); self.dire("En bas, des dates régulières, mais des quantités variables.", .2); aller(220, 22); self.wait(1.4)
        # 3. la réserve
        for m in co: m.clear_updaters()
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None
        def barre(y, nom, parts, tot, e=1):
            v = VGroup(Text(nom, font_size=30, weight=SEMIBOLD).move_to([-5.9, y + .75, 0], aligned_edge=LEFT)); x = -5.9
            for w, c, s in parts: r = Rectangle(width=w * e, height=.7, stroke_width=0, fill_color=c, fill_opacity=.85).move_to([x + w * e / 2, y, 0]); x += w * e; v.add(r, Text(s, font_size=24, color=FOND, weight=SEMIBOLD).move_to(r))
            return v.add(Text(tot, font_size=32, weight=SEMIBOLD).move_to([x + .25, y, 0], aligned_edge=LEFT))
        A = barre(1.6, "Suivi continu : couvrir le délai", [(15, DOM, "15 j")], "réserve : 12,7 sacs", .1); B = barre(-.4, "Tous les 50 jours : couvrir la période et le délai", [(50, GRIS, "50 jours"), (15, DOM, "15 j")], "réserve : 26,5 sacs", .1)
        self.play(FadeIn(A), run_time=.8); self.dire("Le premier gérant doit tenir 15 jours.", 1.6); self.play(FadeIn(B), run_time=.8); self.dire("Le second doit tenir 65 jours : sa réserve est double.", 2.6); self.play(FadeOut(A, B, self.ph), run_time=.6); self.ph = None
        # 4. le camion commun
        A = barre(1.6, "Deux articles surveillés, deux camions", [(60, GRIS, "commandes"), (60, DOM, "demi-lots"), (7.645, ROUGE, "")], "127 645 DA", .07); B = barre(-.4, "Un seul camion, tous les 35 jours", [(42.857, GRIS, "commandes"), (42, DOM, "demi-lots"), (13.957, ROUGE, "")], "98 814 DA", .07); B[-1].set_color(OPT)
        self.play(FadeIn(A), run_time=.8); self.dire("Avec deux articles, tout change.", 1.6); self.play(FadeIn(B), run_time=.8); self.dire("Même date, même camion : 29 000 dinars économisés par an.", 3)
        # 5. synthèse
        self.play(FadeOut(A, B, self.ph), run_time=.6); self.ph = None
        e = MathTex(r"S=d\,(R+L)+z_p\,\sigma_d\sqrt{R+L}", font_size=62, color=OPT).shift(UP * 2.2); self.play(Write(e), run_time=1.4)
        z = VGroup(*[Text(s, font_size=38) for s in ("À dates fixes, on couvre la période et le délai.", "Surveiller a une valeur, et on peut la calculer.", "Un camion partagé peut tout changer.")]).arrange(DOWN, buff=.6, aligned_edge=LEFT).shift(DOWN * .4)
        for m in z: self.play(FadeIn(m, run_time=.6)); self.wait(1.2)
        self.play(FadeIn(Text("OPTIM. Gestion des stocks, chapitre 8. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.5))); self.wait(2.4)
