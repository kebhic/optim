"""Figures du chapitre 1 : le réseau de la crèche.   python volumes/PRJ/figures/figures_01.py"""
from functools import lru_cache
from traits import *
NOMS = {"A": "dessiner les plans", "B": "obtenir l'autorisation", "C": "faire les travaux", "D": "commander les meubles", "E": "attendre la livraison", "F": "recruter l'équipe", "G": "former l'équipe", "H": "installer les meubles", "I": "inscrire les enfants", "J": "passer la visite de sécurité"}
DUREE = dict(zip("ABCDEFGHIJ", (3, 4, 8, 2, 6, 5, 3, 2, 4, 1)))
AVANT = dict(A="", B="A", C="B", D="A", E="D", F="B", G="F", H="CE", I="B", J="GH")
def ordre(av):
    """Enlève les tâches libres une par une. Renvoie l'ordre, et les tâches bloquées."""
    o = []
    while True:
        lib = [t for t in av if t not in o and all(p in o for p in av[t])]
        if not lib: return "".join(o), "".join(t for t in av if t not in o)
        o.append(lib[0])
def niveaux(av):
    n = {}
    for x in ordre(av)[0]: n[x] = 1 + max([n[p] for p in av[x]], default=0)
    return n
def compte(av):
    @lru_cache(None)
    def f(S): return 1 if len(S) == len(av) else sum(f(S | {x}) for x in av if x not in S and set(av[x]) <= S)
    return f(frozenset())
def cercle(av):
    """Remonte d'antécédent bloqué en antécédent bloqué, jusqu'à une tâche déjà vue."""
    B = ordre(av)[1]
    if not B: return ""
    c = B[0]
    while True:
        p = next(q for q in av[c[-1]] if q in B)
        if p in c: return c[c.index(p):][::-1]
        c += p
RANG = dict(A=2, B=1, C=2, D=3, E=3, F=1, G=1, H=2.5, I=0, J=2)
def arc(a, b, c="texte2", w=2.2, court=27, d=""):
    q = ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** .5; u = ((b[0] - a[0]) / q, (b[1] - a[1]) / q); p = (a[0] + u[0] * court, a[1] + u[1] * court); e = (b[0] - u[0] * court, b[1] - u[1] * court); r = (e[0] - u[0] * 10, e[1] - u[1] * 10)
    return l([p, r], c, w, d) + poly([e, (r[0] - u[1] * 6, r[1] + u[0] * 6), (r[0] + u[1] * 6, r[1] - u[0] * 6)], c)
def rond(p, s, plein=1, c="domaine", r=24): return f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="var(--{c if plein else "fond"})" stroke="var(--{c})" stroke-width="2.5"/>' + t(p[0], p[1] + 6, s, "middle", "fond" if plein else "texte", 1, 17)
if __name__ == "__main__":
    n = niveaux(AVANT); assert ordre(AVANT) == ("ABCDEFGHIJ", "") and list(n.values()) == [1, 2, 3, 2, 3, 3, 4, 4, 3, 5] and compte(AVANT) == 536 and cercle({**AVANT, "F": "BJ"}) and set(cercle({**AVANT, "F": "BJ"})) == set("FGJ")
    P = {x: (78 + 151 * (n[x] - 1), 66 + 66 * RANG[x]) for x in AVANT}
    def reseau(neuf=(), bloque=""): return "".join(arc(P[p], P[x], "erreur" if p in bloque and x in bloque else "texte2", 3.5 if p in bloque and x in bloque else 2.2) for x in AVANT for p in AVANT[x]) + "".join(rond(P[x], x, 1, "erreur" if x in bloque else "domaine") for x in AVANT)
    niv = "".join(t(78 + 151 * k, 24, f"niveau {k + 1}", "middle", "texte2") for k in range(5))
    ecrire("reseau", 304, "Dix tâches rangées en cinq niveaux ; chaque flèche va d'une tâche à une tâche qui l'attend", niv, reseau())
    # un lien inutile
    Q = {"C": (120, 120), "H": (300, 60), "J": (480, 120)}
    ecrire("inutile", 178, "Le lien de C vers J est déjà contenu dans le chemin C, H, J", arc(Q["C"], Q["H"]), arc(Q["H"], Q["J"]), arc(Q["C"], Q["J"], "erreur", 2.2, 27, "7 6"), *[rond(Q[x], x) for x in Q], t(300, 150, "lien inutile", "middle", "erreur", 1), t(530, 66, "J attend H,"), t(530, 90, "et H attend C."), t(530, 126, "J attend donc déjà C.", b=1))
    # le cercle : J avant F
    x0, y0 = P["J"]; x1, y1 = P["F"]; r = f'<path d="M{x0:.0f} {y0 - 27:.0f}C{x0:.0f} 40 {x1 + 60:.0f} 30 {x1 + 24:.0f} {y1 - 21:.0f}" fill="none" stroke="var(--erreur)" stroke-width="3.5"/>' + poly([(x1 + 19, y1 - 18), (x1 + 34, y1 - 20), (x1 + 25, y1 - 31)], "erreur")
    ecrire("cercle", 300, "Le lien de J vers F ferme un cercle : F, G, J, puis F de nouveau", reseau(bloque="FGJ"), r, t(560, 34, "nouveau lien", "start", "erreur", 1))
    # les tâches sont des flèches
    S = {1: (44, 150), 2: (164, 150), 3: (284, 116), 4: (310, 246), 5: (442, 92), 6: (474, 214), 7: (608, 150), 8: (724, 116)}; T = [("A", 1, 2), ("B", 2, 3), ("D", 2, 4), ("C", 3, 6), ("E", 4, 6), ("F", 3, 5), ("G", 5, 7), ("H", 6, 7), ("J", 7, 8)]
    assert all(a < b for _, a, b in T); o = [arc(S[a], S[b], "domaine", 3, 20) for _, a, b in T] + [arc(S[5], S[6], "erreur", 2.5, 20, "7 6"), l([(290, 97), (320, 30), (676, 30), (711, 87)], "domaine", 3), poly([(716, 98), (718, 84), (705, 89)], "domaine"), t(498, 22, "I, 4", "middle", b=1)]
    for x, a, b in T:
        p, q = S[a], S[b]; m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2); dy = 24 if x in "DEH" else -10; o.append(t(m[0] + {"C": 10, "D": -14, "H": 14}.get(x, 0), m[1] + dy, f"{x}, {DUREE[x]}", "middle", b=1))
    ecrire("fleches", 282, "Huit étapes numérotées ; les tâches sont des flèches ; une flèche en tirets, de durée nulle, va de l'étape 5 à l'étape 6", *o, *[rond(S[k], str(k), 0, "texte2", 17) for k in S], t(470, 150, "fictive, 0", "start", "erreur", 1))
