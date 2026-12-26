"""Trois projets et une seule équipe (chapitre 8).   manim -qh --fps 30 PRJ_08_ANI.py Projets
Données fictives du chapitre."""
import sys
from pathlib import Path
from manim import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_08 import AV8, BE8, DU8, MIEUX, NOM, TACHES, fins, liste, melange, priorite, prix, qui
FOND, TEXTE, GRIS, DOM, ROUGE = "#16191C", "#E8EAE7", "#AEB7BC", "#63CCC2", "#F2A08F"
config.background_color = FOND
Text.set_default(font="IBM Plex Sans", color=TEXTE)
COUL = dict(E=(DOM, 1, FOND), C=(DOM, .36, TEXTE), S=(GRIS, .42, TEXTE))
def suite(o):
    """Chaque projet attend la fin du précédent."""
    s, b = {}, 0
    for p in o: q, D = liste(TACHES[p], 5, BE8, {x: AV8[x] for x in TACHES[p]}, DU8); s |= {x: b + v for x, v in q.items()}; b += D
    return s
ETAPES = dict(pire=suite("SCE"), smith=suite("ECS"), melange=priorite("ECS")[0], mieux=melange(MIEUX["cout"])[0])
assert [prix(fins(s)) for s in ETAPES.values()] == [2360, 2088, 1872, 1668]
W, HH, X0, B0 = .345, .6, -6.2, -2.0
nb = lambda v: f"{v // 1000} {v % 1000:03d}"
class Projets(Scene):
    def dire(self, s, t=2.2):
        n = Text(s, font_size=32).to_edge(DOWN, buff=.3)
        if getattr(self, "ph", None): self.play(FadeOut(self.ph, run_time=.25))
        self.ph = n; self.play(FadeIn(n, run_time=.35)); self.wait(t)
    def case(self, x, p):
        c, a, q = COUL[qui(x)]; return VGroup(Rectangle(width=W - .035, height=HH - .04, stroke_width=0, fill_color=c, fill_opacity=a), Text(x, font_size=17, color=q)).move_to(p)
    def places(self, s):
        P = {}
        for u in range(36):
            n = 0
            for x in sorted((x for x in s if s[x] <= u < s[x] + DU8[x]), key=lambda x: ("ECS".index(qui(x)), s[x], x)):
                for q in range(BE8[x]): P[x, u - s[x], q] = [X0 + W * (u + .5), B0 + HH * (n + .5), 0]; n += 1
        return P
    def reperes(self, s):
        f = fins(s); g = VGroup()
        for p in "ECS": x = X0 + W * f[p]; g.add(VGroup(Line([x, B0, 0], [x, B0 + 3.35, 0], stroke_width=4), Text(f"{NOM[p]} : {f[p]}", font_size=22, weight=SEMIBOLD).move_to([min(x, 6.2), B0 + 3.6, 0])))
        return g
    def cout(self, s): return Text(f"Coût : {nb(prix(fins(s)))}", font_size=40, weight=SEMIBOLD).move_to([0, 2.75, 0])
    def aller(self, s, t=2):
        P = self.places(s); self.play(*[c.animate.move_to(P[k]) for k, c in self.C.items()], *[Transform(a, b) for a, b in zip(self.r, self.reperes(s))], Transform(self.k, self.cout(s)), run_time=t)
    def construct(self):
        a = Text("Quel projet passe en premier ?", font_size=46, weight=SEMIBOLD).shift(UP * .6); self.play(Write(a), run_time=1.3); self.dire("Une école, une crèche, une salle de sport, et 5 personnes.", 2); self.play(FadeOut(a, self.ph)); self.ph = None
        s = ETAPES["pire"]; P = self.places(s); self.C = {k: self.case(k[0], p) for k, p in P.items()}
        ax = VGroup(Line([X0, B0, 0], [X0 + 36 * W, B0, 0], color=GRIS), DashedLine([X0, B0 + 5 * HH, 0], [X0 + 36 * W, B0 + 5 * HH, 0], color=GRIS), *[Text(str(v), font_size=20, color=GRIS).move_to([X0 + W * v, B0 - .25, 0]) for v in range(0, 37, 6)])
        self.play(FadeIn(ax)); self.dire("Une case est une personne, pendant une semaine.", .2); self.play(LaggedStart(*[FadeIn(c, shift=DOWN * .2) for k, c in sorted(self.C.items(), key=lambda q: P[q[0]][0])], lag_ratio=.012), run_time=2.4)
        self.r = self.reperes(s); self.k = self.cout(s); self.play(FadeIn(self.r)); self.dire("Chaque projet coûte de l'argent tant qu'il n'est pas fini.", .8); self.play(FadeIn(self.k)); self.wait(1.4)
        self.dire("Cet ordre est le pire. On change l'ordre.", .8); self.aller(ETAPES["smith"]); self.dire("L'école d'abord : elle est courte, et son attente coûte cher.", 2.6)
        self.dire("Mais il reste des places vides sous la limite.", 1.6); self.aller(ETAPES["melange"]); self.dire("Les personnes libres avancent un autre projet.", 2.4)
        self.dire("Et si l'on mélange encore mieux ?", .6); self.aller(ETAPES["mieux"]); self.dire("La salle finit avant la crèche. Personne ne peut payer moins.", 3)
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.7); self.ph = None
        z = VGroup(*[Text(q, font_size=34) for q in ("On finit vite les projets courts qui coûtent cher.", "On ne partage pas toute l'équipe entre deux projets.", "On occupe les personnes libres.")]).arrange(DOWN, buff=.75, aligned_edge=LEFT).shift(UP * .4)
        for q in z: self.play(FadeIn(q, run_time=.6)); self.wait(1.3)
        self.play(FadeIn(Text("OPTIM. Gestion de projet, chapitre 8. Données fictives, coûts en milliers de dinars.", font_size=24, color=GRIS).to_edge(DOWN, buff=.4))); self.wait(2.2)
