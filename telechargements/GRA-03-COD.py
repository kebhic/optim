# OPTIM, Graphes, flots et réseaux, chapitre 3 : plus courts chemins. Données fictives.

from math import inf
# Bellman-Ford, sur l'exemple avec une valeur négative
arcs = {"PQ": 4, "PS": 6, "SQ": -3, "QT": 2}
d = dict(P=0, Q=inf, S=inf, T=inf)
for tour in (1, 2, 3):
    n = dict(d)
    for (x, y), c in arcs.items():
        n[y] = min(n[y], d[x] + c)
    d = n
    print("passage", tour, ":", *d.values())
# Floyd, sur le plan des dix routes
routes = dict(RA=9, RB=6, AC=1, BC=3, AD=8, BE=3, CD=5, CE=7,
              DH=2, EH=9)
lieux = "RABCDEH"
D = {(x, y): 0 if x == y else inf for x in lieux for y in lieux}
for (x, y), km in routes.items():
    D[x, y] = D[y, x] = km
for k in lieux:                    # passer par k aide-t-il ?
    for x in lieux:
        for y in lieux:
            D[x, y] = min(D[x, y], D[x, k] + D[k, y])
print("lieu, distances, plus loin, somme")
for x in lieux:
    ligne = [D[x, y] for y in lieux]
    print(x, *(f"{v:3d}" for v in ligne), " ",
          max(ligne), sum(ligne))
