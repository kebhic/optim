# OPTIM, Gestion de projet : PERT et CPM, chapitre 3 : marges et chemin critique. Données fictives.

duree = dict(A=3, B=4, C=8, D=2, E=6, F=5, G=3, H=2, I=4, J=1)
avant = dict(A="", B="A", C="B", D="A", E="D",
             F="B", G="F", H="CE", I="B", J="GH")
def fin(**retard):
    """Durée du projet quand des tâches prennent du retard."""
    f = {}
    for x in duree:
        debut = max([f[p] for p in avant[x]], default=0)
        f[x] = debut + duree[x] + retard.get(x, 0)
    return max(f.values())
def marge(x):
    """Plus grand retard de x, seule, sans effet sur la fin."""
    r = 0
    while fin(**{x: r + 1}) == fin():
        r += 1
    return r
print("marges  ", *[f"{x}{marge(x)}" for x in duree])
print("E de 2  ", fin(E=2), "   C de 1 ", fin(C=1))
print("D de 4  ", fin(D=4), "   D et E de 4", fin(D=4, E=4))
print("semaine 8 :", fin(B=1, E=2))
print("travaux raccourcis de 1, 2, 3 :",
      fin(C=-1), fin(C=-2), fin(C=-3))
