# OPTIM, Graphes, flots et réseaux, chapitre 1 : modéliser par un graphe. Données fictives.

from math import inf
routes = dict(RA=9, RB=6, AC=1, BC=3, AD=8, BE=3, CD=5, CE=7,
              DH=2, EH=9)
lieux = "RABCDEH"
def degre(x, aretes):
    return sum(x in e for e in aretes)
impairs = [x for x in lieux if degre(x, routes) % 2]
print("degrés impairs :", *impairs)
# la plus courte distance entre deux lieux, et le trajet
d = {(x, y): (0 if x == y else inf, x) for x in lieux for y in lieux}
for (x, y), km in routes.items():
    d[x, y], d[y, x] = (km, x + y), (km, y + x)
for k in lieux:                      # passer par k aide-t-il ?
    for x in lieux:
        for y in lieux:
            km = d[x, k][0] + d[k, y][0]
            if km < d[x, y][0]:
                d[x, y] = (km, d[x, k][1] + d[k, y][1][1:])
def ranger(s):                       # toutes les façons, par deux
    if not s:
        yield []
    for y in s[1:]:
        reste = [z for z in s[1:] if z != y]
        for suite in ranger(reste):
            yield [(s[0], y)] + suite
def cout(paires):
    return sum(d[p][0] for p in paires)
for paires in ranger(impairs):
    print(*[x + y for x, y in paires], ":", cout(paires), "km")
meilleur = min(ranger(impairs), key=cout)
aretes = list(routes)                # on double les routes à refaire
for p in meilleur:
    trajet = d[p][1]
    aretes += [x + y for x, y in zip(trajet, trajet[1:])]
pile, tour = ["R"], []               # construire le tour
while pile:
    x = pile[-1]
    e = next((e for e in aretes if x in e), None)
    if e:
        aretes.remove(e)
        pile.append(e.replace(x, ""))
    else:
        tour.append(pile.pop())
print("tour :", *tour[::-1])
print("longueur :", sum(routes.values()) + cout(meilleur), "km")
