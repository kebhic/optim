# OPTIM, Introduction à la recherche opérationnelle, chapitre 2 : la démarche de la recherche opérationnelle. Données fictives.

def meilleur(b):
    return max((300 * x + 800 * y, x, y)
               for x in range(41) for y in range(21)
               if x + 2 * y <= 40 and 15 * x + b * y <= 840)
for b in (50, 60, 65, 70, 71, 80):
    g, x, y = meilleur(b)
    print(b, "minutes :", x, "yaourt,", y, "fromage,", g, "DA")
