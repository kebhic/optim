"""Le trajet de l'ambulance (chapitre 3).   manim -qh --fps 30 GRA_03_ANI.py Ambulance
Données fictives du chapitre."""
import sys
from math import inf
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_03 import LIEUX, LONG, XY, aretes, dijkstra, lg, remonter, voisins
FOND, TEXTE, GRIS, DOM, ROUGE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2A08F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
AV = dijkstra()[-1][2]; T = remonter(AV, "R", "H"); assert T == "RBCDH" and lg(T) == 16
Q = {x: np.array([-4.8 + 2.4 * XY[x][0], 2.2 - 1.65 * XY[x][1], 0]) for x in LIEUX}
class Ambulance(Scene):
    def dire(self, s, t=2.2):
        n = Text(s, font_size=32).to_edge(DOWN, buff=.3)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def etiq(self, x, v, c=GRIS): return Text("∞" if v == inf else str(v), font_size=30, weight=SEMIBOLD, color=c).move_to(Q[x] + dict(R=LEFT, H=RIGHT).get(x, UP if XY[x][1] == 0 else DOWN) * .65)
    def construct(self):
        a = Text("Quel est le trajet le plus court ?", font_size=44, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.3); self.dire("Une ambulance part de R. Elle va à l'hôpital H.", 2); self.play(FadeOut(a, self.ph)); self.ph = None
        L = {e: Line(Q[e[0]], Q[e[1]], stroke_width=3, color=GRIS) for e in LONG}; K = {e: VGroup(Rectangle(width=.42, height=.42, stroke_width=0, fill_color=FOND, fill_opacity=1), Text(str(w), font_size=24)).move_to((Q[e[0]] + Q[e[1]]) / 2).set_z_index(4) for e, w in LONG.items()}
        C = {x: Circle(radius=.36, stroke_width=0, fill_color=GRIS, fill_opacity=1).move_to(Q[x]).set_z_index(5) for x in LIEUX}; N = {x: Text(x, font_size=28, weight=SEMIBOLD, color=FOND).move_to(Q[x]).set_z_index(6) for x in LIEUX}
        self.play(LaggedStart(*[Create(m) for m in L.values()], lag_ratio=.08), LaggedStart(*[FadeIn(C[x], N[x]) for x in LIEUX], lag_ratio=.08), run_time=2); self.play(*[FadeIn(m) for m in K.values()], run_time=.6)
        d = {x: inf for x in LIEUX}; d["R"] = 0; E = {x: self.etiq(x, d[x]) for x in LIEUX}; self.play(*[FadeIn(m) for m in E.values()], run_time=.6); self.dire("Chaque lieu porte une étiquette : la distance trouvée depuis R.", 2.2)
        self.dire("On fixe la plus petite. Puis on améliore ses voisins.", .8); F = []
        for x in "RBACEDH":
            F.append(x); z = self.etiq(x, d[x], DOM); self.play(C[x].animate.set_fill(DOM), FadeOut(E[x]), FadeIn(z), run_time=.5); E[x] = z; V = [y for y in voisins()[x] if y not in F]
            if V:
                U = [Line(Q[x], Q[y], stroke_width=8, color=TEXTE) for y in V]; self.play(*[Create(u) for u in U], run_time=.6); A = []
                for y in V:
                    if d[x] + lg(x + y) < d[y]: d[y] = d[x] + lg(x + y); z = self.etiq(y, d[y], TEXTE); A += [FadeOut(E[y]), FadeIn(z, scale=1.5)]; E[y] = z
                if A: self.play(*A, run_time=.5)
                self.wait(.35); self.play(*[FadeOut(u) for u in U], run_time=.3)
            if x == "C": self.dire("Par C, le lieu D passe de 17 à 14.", 1.5); self.dire("On continue de la même façon.", .3)
            if x == "D": self.dire("Par D, l'hôpital passe de 18 à 16.", 1.5)
        self.dire("Tout est fixé. On remonte depuis H : par D, C et B.", .3); G = []
        for y, x in zip(T[::-1], T[::-1][1:]): g = Line(Q[y], Q[x], stroke_width=10, color=DOM); G.append(g); self.play(Create(g), run_time=.6)
        self.wait(.8); p = Dot(Q["R"], radius=.2, color=TEXTE).set_z_index(9); self.play(FadeIn(p, scale=2), run_time=.3)
        self.dire("Le trajet le plus court mesure 16 kilomètres.", .2)
        for x, y in zip(T, T[1:]): self.play(p.animate.move_to(Q[y]), run_time=.18 * lg(x + y) + .15, rate_func=linear)
        self.wait(1.8); self.play(FadeOut(p), *[FadeOut(g) for g in G[:2]], run_time=.4);
        self.play(L["CD"].animate.set_color(ROUGE), *[FadeOut(g) for g in G[2:]], *[FadeOut(m) for m in E.values()], FadeIn(Cross(K["CD"], stroke_color=ROUGE, stroke_width=7).set_z_index(7)), run_time=.6); self.dire("La route CD est fermée ? On recommence.", 1.2); W = [Line(Q[x], Q[y], stroke_width=10, color=DOM) for x, y in ("RB", "BE", "EH")]
        assert lg("RBEH") == 18
        for g in W: self.play(Create(g), run_time=.5)
        self.play(FadeIn(self.etiq("H", 18, DOM)), run_time=.4)
        self.dire("Par E, l'ambulance fait 18 kilomètres.", 2.2)
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(q, font_size=34) for q in ("On fixe toujours le lieu le plus proche.", "On retrouve le trajet en partant de la fin.", "Il ne faut pas de valeur négative.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for q in z: self.play(FadeIn(q, run_time=.6)); self.wait(1.3)
        self.play(FadeIn(Text("OPTIM. Graphes, flots et réseaux, chapitre 3. Données fictives.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
