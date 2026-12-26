# OPTIM, Gestion de projet : PERT et CPM, chapitre 2 : calculer les dates. Données fictives.

from datetime import date, timedelta
duree = dict(A=3, B=4, C=8, D=2, E=6, F=5, G=3, H=2, I=4, J=1)
avant = dict(A="", B="A", C="B", D="A", E="D",
             F="B", G="F", H="CE", I="B", J="GH")
def dates(delai={}):
    """Débuts au plus tôt ; delai["CH"] : attente entre C et H."""
    tot = {}
    for x in duree:
        tot[x] = max([tot[p] + duree[p] + delai.get(p + x, 0)
                      for p in avant[x]], default=0)
    return tot, max(tot[x] + duree[x] for x in duree)
def chemins(x):
    """Tous les chemins qui partent de x et vont jusqu'à une fin."""
    suite = [y for y in duree if x in avant[y]]
    return [x + c for y in suite for c in chemins(y)] or [x]
tot, fin = dates()
for c in chemins("A"):
    print(c.ljust(5), sum(duree[x] for x in c))
jour = lambda k: date(2027, 1, 3) + timedelta(weeks=k)
print("travaux  ", jour(tot["C"]).strftime("%d/%m/%Y"))
print("ouverture", jour(fin).strftime("%d/%m/%Y"), fin)
fin2 = dates({"CH": 2})[1]
print("séchage  ", jour(fin2).strftime("%d/%m/%Y"), fin2)
