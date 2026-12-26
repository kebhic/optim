# OPTIM, Gestion de projet : PERT et CPM, chapitre 6 : arbitrer entre temps et coût. Données fictives.

from scipy.optimize import linprog
def projet(duree, avant, gain, prix, h=0, fin=None):
    """Durée, coût, achats et prix fictif de la fin."""
    T = list(duree); n = len(T)          # débuts, gains, puis z
    A, b = [], []
    def ajoute(x, y):                    # y commence après x
        ligne = [0] * (2 * n + 1)
        ligne[T.index(x)] += 1
        ligne[n + T.index(x)] -= 1
        ligne[2 * n if y == "fin" else T.index(y)] -= 1
        A.append(ligne); b.append(-duree[x])
    for y in T:
        for x in avant.get(y, ""):
            ajoute(x, y)
        ajoute(y, "fin")
    bornes = [(0, None)] * n + [(0, gain.get(x, 0)) for x in T]
    r = linprog([0] * n + [prix.get(x, 0) for x in T] + [h],
                A, b, bounds=bornes + [(0, fin)])
    y = {x: round(r.x[n + i], 2) for i, x in enumerate(T)}
    return (round(r.x[-1], 2), round(r.fun, 2),
            *[f"{x}-{k:g}" for x, k in y.items() if k > 0],
            "prix fictif %g" % abs(round(r.upper.marginals[-1], 2)))
creche = (dict(zip("ABCDEFGHIJ", (3, 4, 8, 2, 6, 5, 3, 2, 4, 1))),
          dict(B="A", C="B", D="A", E="D", F="B", G="F", H="CE",
               I="B", J="GH"),
          dict(A=1, C=3, D=1, E=2, F=2, G=1, H=1, I=1),
          dict(A=50, C=30, D=5, E=8, F=20, G=15, H=40, I=10))
petit = (dict(P=3, Q=6, M=4, R=6, S=3), dict(M="P", R="P", S="QM"),
         dict(P=1, M=3, S=1), dict(P=20, M=10, S=20))
print("48 par semaine :", *projet(*creche, h=48)[:-1])
for F in (17.5, 15.5, 14.5, 13.5):
    print("finir en", F, ":", *projet(*creche, fin=F)[1:])
print("petit exemple :", *projet(*petit, fin=8)[1:-1])
