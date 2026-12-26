# OPTIM, Programmation en nombres entiers, chapitre 1 : modéliser avec des variables binaires. Données fictives.

import numpy as np
from scipy.optimize import (milp, LinearConstraint,
                            Bounds)
ouvrir = np.array([10, 8, 9, 12])
livrer = np.array([[3, 9, 5, 2, 2, 8],
                   [4, 10, 8, 8, 8, 10],
                   [2, 10, 6, 12, 3, 4],
                   [8, 6, 2, 2, 11, 1]])
m, n = livrer.shape
N = m + m * n + 1      # y, puis x, puis z (l'aide)
x = lambda i, j: m + i * n + j
def resoudre(liens, aide=0, regles=()):
    c = np.r_[ouvrir, livrer.ravel(), -aide]
    C = []
    def ajouter(termes, bas, haut):
        a = np.zeros(N)
        for k, v in termes:
            a[k] += v
        C.append(LinearConstraint(a, bas, haut))
    for j in range(n):               # chaque commune
        ajouter([(x(i, j), 1) for i in range(m)], 1, 1)
    for i in range(m):               # dépôt fermé
        if liens == "24 liens":
            for j in range(n):
                ajouter([(x(i, j), 1), (i, -1)], -9, 0)
        else:
            ajouter([(x(i, j), 1) for j in range(n)]
                    + [(i, -n)], -9, 0)
    for i in (0, 3):                 # z <= y1, z <= y4
        ajouter([(N - 1, 1), (i, -1)], -9, 0)
    for r in regles:
        ajouter(*r)
    s = milp(c, constraints=C, bounds=Bounds(0, 1),
             integrality=np.ones(N))
    y = np.round(s.x[:m])
    return round(s.fun), [f"D{i + 1}" for i in range(m)
                          if y[i]]
print("24 liens :", *resoudre("24 liens"))
print("4 liens  :", *resoudre("4 liens"))
print("aide de 2 :", *resoudre("24 liens", 2))
b = [(i, ouvrir[i]) for i in range(m)]     # budget
print("budget 20 :", *resoudre("24 liens", 0,
                               [(b, 0, 20)]))
b[0] = (0, 10 - 19)       # + 19 si D1 est ouvert
print("budget 20, sauf avec D1 :",
      *resoudre("24 liens", 0, [(b, -9, 20)]))
