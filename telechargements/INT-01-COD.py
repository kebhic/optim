# OPTIM, Introduction à la recherche opérationnelle, chapitre 1 : décider sous contraintes. Données fictives.

plans = [(300 * x + 800 * y, x, y)
         for x in range(41) for y in range(15)
         if x + 2 * y <= 40 and x + 4 * y <= 56]
print(len(plans), "plans possibles")
for g, x, y in sorted(plans, reverse=True)[:4]:
    print(g, "DA :", x, "yaourt,", y, "fromage")
