# OPTIM, Programmation en nombres entiers, chapitre 4 : plans coupants. Données fictives.

import numpy as np
from scipy.optimize import linprog
ouvrir = np.array([10, 8, 9, 12])
livrer = np.array([[3, 9, 5, 2, 2, 8],
                   [4, 10, 8, 8, 8, 10],
                   [2, 10, 6, 12, 3, 4],
                   [8, 6, 2, 2, 11, 1]])
m, n = livrer.shape
c = np.r_[ouvrir, livrer.ravel()]
def ligne(depots, livraisons, poids=1):
    a = np.zeros(m + m * n)            # somme des x - somme des y
    a[list(depots)] = -poids
    for i, j in livraisons:
        a[m + i * n + j] = 1
    return a
E = np.hstack([np.zeros((n, m)), np.tile(np.eye(n), m)])
A = [ligne([i], [(i, j) for j in range(n)], n) for i in range(m)]
b = [0] * m                            # les 4 liens du départ
def resoudre():
    s = linprog(c, np.array(A), b, E, np.ones(n), bounds=(0, 1))
    y, x = s.x[:m], s.x[m:].reshape(m, n)
    print(round(s.fun, 2), abs(y).round(2).tolist(),
          "contraintes ajoutées :", len(A) - m)
    return y, x
while True:                            # tours de liens violés
    y, x = resoudre()
    V = [(i, j) for i in range(m) for j in range(n)
         if x[i, j] > y[i] + 1e-6]
    if not V:
        break
    for i, j in V:
        A.append(ligne([i], [(i, j)]))
        b.append(0)
# une coupe pour trois dépôts p, q, r et trois communes
def triangle(p, q, r, communes):
    u, v, w = communes
    return ligne([p, q, r], [(p, u), (q, u), (p, v), (r, v),
                             (q, w), (r, w)])
A.append(triangle(0, 2, 3, (0, 3, 5)))   # C1, C4 et C6
b.append(1)
resoudre()
