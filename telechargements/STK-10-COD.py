# OPTIM, Gestion des stocks, chapitre 10 : le juste-à-temps. Données fictives.

import random
def atelier(N, c=20, L=6, quarts=8000):   # L : 6 quarts d'heure
    random.seed(10)
    pleins, ouvert, route, manque = N, 0, [], 0
    haut = bas = N * c
    for t in range(quarts):
        pleins += route.count(t)           # les bacs livrés
        route = [a for a in route if a > t]
        haut = max(haut, pleins * c + ouvert)
        ouvert -= random.choice((8, 9, 10, 11, 12))
        while ouvert < 0 and pleins > 0:   # on ouvre un bac
            pleins -= 1; ouvert += c; route.append(t + L)
        if ouvert < 0:                     # plus rien : un manque
            manque -= ouvert; ouvert = 0
        bas = min(bas, pleins * c + ouvert)
    return haut, bas, manque
for N in (2, 3, 4, 5):
    print(N, "étiquettes :", *atelier(N))
