# OPTIM, Introduction à la recherche opérationnelle, chapitre 7 : hypothèses et limites d'un modèle. Données fictives.

from scipy.optimize import linprog
c = [-150, -450, -800, 0]
A = [[1, 1, 2, 0], [3, 3, 14, 0]]
b = [40, 168]
lim = [(0, 20), (0, 20), (0, None), (0, 1)]
def reel(x, y):
    return 150 * min(x, 20) + 450 * max(x - 20, 0) + 800 * y
regle = [[-1, 0, 0, 20], [0, 1, 0, -20]]    # u >= 20 z, v <= 20 z
def essai(M, d):
    r = linprog(c, M, d, bounds=lim, integrality=[0, 0, 0, 1])
    u, v, y, z = r.x
    return round(-r.fun), round(reel(u + v, y))
print("sans z, annoncé et réel :", *essai(A, b))
print("avec z, annoncé et réel :", *essai(A + regle, b + [0, 0]))
