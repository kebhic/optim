# OPTIM, Introduction à la recherche opérationnelle, chapitre 4 : le domaine réalisable et la méthode graphique. Données fictives.

from scipy.optimize import linprog
r = linprog([-300, -800], [[1, 2], [3, 14]], [40, 168])
print("laiterie :", r.x.round(3), "gain", round(-r.fun))
r = linprog([30, 40], [[-2, -1], [-1, -2], [-1, -6]],
            [-8, -10, -18])
print("cantine  :", r.x.round(3), "coût", round(r.fun))
r = linprog([-300, -800], [[1, 2], [3, 14], [0, -1]],
            [40, 168, -13])
print("13 fromages, solution trouvée :", r.success)
