"""Figures du chapitre 2 : les dates de la crèche.   python volumes/PRJ/figures/figures_02.py"""
from datetime import date, timedelta
from figures_01 import *
DEBUT = date(2027, 1, 3)
MOIS = "janvier février mars avril mai juin".split()
def jour(k): d = DEBUT + timedelta(weeks=k); return f"{d.day} {MOIS[d.month - 1]}"
def tot(av=AVANT, d=DUREE, delai={}, pas_avant={}):
    """Débuts au plus tôt, et durée du projet."""
    s = {}
    for x in ordre(av)[0]: s[x] = max([s[p] + d[p] + delai.get(p + x, 0) for p in av[x]] + [pas_avant.get(x, 0)])
    return s, max(s[x] + d[x] for x in s)
def tard(F, av=AVANT, d=DUREE):
    """Débuts au plus tard, pour une fin F."""
    T = {}
    for x in ordre(av)[0][::-1]: T[x] = min([T[y] for y in av if x in av[y]], default=F) - d[x]
    return T
def chemins(av=AVANT):
    def f(x): s = [y for y in av if x in av[y]]; return [x] if not s else [x + c for y in s for c in f(y)]
    return [c for x in av if not av[x] for c in f(x)]
P = {x: (64 + 158 * (n - 1), 40 + 62 * RANG[x]) for x, n in niveaux(AVANT).items()}
def boite(x, g, d=None, plein=1):
    """Une tâche : début au plus tôt à gauche, lettre au milieu, début au plus tard à droite."""
    X, Y = P[x]; w = 98 if d is not None else 74; x0 = X - w / 2; k = 34
    o = f'<rect x="{x0:.1f}" y="{Y - 19:.1f}" width="{w}" height="38" fill="var(--fond)" stroke="var(--domaine)" stroke-width="2.5"/>' + f'<rect x="{x0 + (32 if d is not None else 36):.1f}" y="{Y - 19:.1f}" width="{k if d is not None else 38}" height="38" fill="var(--domaine)" fill-opacity="{1 if plein else .25}"/>'
    if d is None: return o + t(x0 + 18, Y + 6, str(g), "middle", "texte", 1, 17) + t(x0 + 55, Y + 6, x, "middle", "fond", 1, 17)
    return o + t(x0 + 16, Y + 6, str(g), "middle", "texte", 1, 16) + t(x0 + 49, Y + 6, x, "middle", "fond" if plein else "texte", 1, 17) + t(x0 + 82, Y + 6, str(d), "middle", "erreur", 1, 16)
def liens(w): return "".join(arc((P[p][0] + w / 2, P[p][1]), (P[x][0] - w / 2, P[x][1]), "texte2", 2.2, 1) for x in AVANT for p in AVANT[x])
if __name__ == "__main__":
    s, D = tot(); T = tard(D); assert D == 18 and jour(18) == "9 mai" and DEBUT.strftime("%w") == "0"
    ecrire("tot", 262, "Dans chaque case, le début au plus tôt, puis la lettre de la tâche ; le projet finit à la semaine 18", liens(74), *[boite(x, s[x]) for x in AVANT], t(733, 244, "fin du projet : 18", "end", b=1))
    # les chemins
    C = sorted(chemins(), key=lambda c: -sum(DUREE[x] for x in c)); L = lambda v: 170 + 28 * v; o = [t(158, 40 + 46 * i, ", ".join(c), "end") for i, c in enumerate(C)]
    for i, c in enumerate(C):
        k = 0
        for x in c: o += [f'<rect x="{L(k):.1f}" y="{20 + 46 * i}" width="{28 * DUREE[x] - 3:.1f}" height="30" fill="var(--domaine)" fill-opacity="{1 if i == 0 else .28}"/>', t(L(k) + 14 * DUREE[x] - 1.5, 40 + 46 * i, x, "middle", "fond" if i == 0 else "texte", 1)]; k += DUREE[x]
        o.append(t(L(k) + 8, 40 + 46 * i, str(k), b=1))
    ecrire("chemins", 206, "Quatre chemins mis bout à bout : 18, 16, 14 et 11 semaines", *o)
    # le diagramme en barres
    X = lambda v: 60 + 36 * v; o = [l([(X(v), 14), (X(v), 304)], "filet", 1.2) for v in range(0, 19, 2)] + [t(X(v), 324, str(v), "middle") for v in range(0, 19, 2)] + [t(X(0), 350, "3 janvier", "start", "texte2"), t(X(18), 350, "9 mai", "end", "texte2")]
    for i, x in enumerate(AVANT): o += [t(44, 34 + 29 * i, x, "end", b=1), f'<rect x="{X(s[x]):.1f}" y="{18 + 29 * i}" width="{36 * DUREE[x]:.1f}" height="22" fill="var(--domaine)"/>']
    ecrire("barres", 372, "Une barre par tâche, de sa date de début à sa date de fin, sur dix-huit semaines", *o)
    # les deux dates
    ecrire("deux-dates", 262, "Dans chaque case, le début au plus tôt, la lettre, puis le début au plus tard", liens(98), *[boite(x, s[x], T[x], s[x] == T[x]) for x in AVANT], t(745, 24, "à gauche : au plus tôt", "end"), t(745, 48, "à droite : au plus tard", "end", "erreur"))
