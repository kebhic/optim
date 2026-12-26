# OPTIM, Graphes, flots et réseaux, chapitre 2 : arbre couvrant minimal. Données fictives.

from itertools import combinations
routes = dict(RA=9, RB=6, AC=1, BC=3, AD=8, BE=3, CD=5, CE=7,
              DH=2, EH=9)
def km(choix):
    return sum(routes[r] for r in choix)
# la règle de Prim, à partir du réservoir
relies, arbre = {"R"}, []
while len(relies) < 7:
    sortent = [r for r in routes
               if (r[0] in relies) != (r[1] in relies)]
    r = min(sortent, key=routes.get)     # la plus courte qui sort
    arbre.append(r)
    relies |= set(r)
    print(r, routes[r], "km")
print("total :", km(arbre), "km")
# contrôle : tous les choix de six routes
def relie_tout(choix):
    vus = {"R"}
    for _ in range(6):
        for r in choix:
            if set(r) & vus:
                vus |= set(r)
    return len(vus) == 7
choix = list(combinations(routes, 6))
arbres = sorted((a for a in choix if relie_tout(a)), key=km)
print(len(choix), "choix,", len(arbres), "arbres")
print("les plus courts :", *[km(a) for a in arbres[:3]], "km")
print("le plus long :", km(arbres[-1]), "km")
