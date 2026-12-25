# OPTIM, Introduction à la recherche opérationnelle, chapitre 5 : hasard ou certitude. Données fictives.

from scipy.optimize import linprog
D, p = [2, 6, 10], [1/3, 1/3, 1/3]
c = [-300, 0] + [-800 * q for q in p]
A = [[1, 2, 0, 0, 0], [3, 14, 0, 0, 0],
     [0, -1, 1, 0, 0], [0, -1, 0, 1, 0], [0, -1, 0, 0, 1]]
bornes = [(0, None), (0, None)] + [(0, d) for d in D]
r = linprog(c, A, [40, 168, 0, 0, 0], bounds=bornes)
print("yaourt, fromage :", r.x[:2].round(3))
print("ventes :", r.x[2:].round(3), " gain moyen :", round(-r.fun))
