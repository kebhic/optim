# OPTIM, Programmation en nombres entiers, chapitre 8 : localiser des installations. Données fictives.

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
def plan(ouvrir, livrer, camions, taille, liens=True, coupes=(),
         partage=True, entier=True):
    """Coût minimum, ou limite de la relaxation si entier=False."""
    m, n = livrer.shape
    L, bas, haut = [], [], []          # lignes du modèle
    def ligne(y, x, a, b):
        L.append(np.r_[y, x.ravel()]); bas.append(a); haut.append(b)
    for j in range(n):                 # chaque commune est servie
        x = np.zeros((m, n)); x[:, j] = 1
        ligne(np.zeros(m), x, 1, 1)
    groupes = [[j] for j in range(n) if liens] + list(coupes)
    for i in range(m):
        y, x = np.zeros(m), np.zeros((m, n))
        y[i], x[i] = -taille, camions  # la taille du dépôt i
        ligne(y, x, -np.inf, 0)
        for groupe in groupes:
            y, x = np.zeros(m), np.zeros((m, n))
            y[i], x[i, groupe] = -max(1, len(groupe) - 1), 1
            ligne(y, x, -np.inf, 0)
    seul = np.full(m * n, not partage)
    r = milp(np.r_[ouvrir, livrer.ravel()], bounds=Bounds(0, 1),
             constraints=LinearConstraint(np.array(L), bas, haut),
             integrality=np.r_[np.ones(m), seul] * entier)
    return round(r.fun, 2)
ouvrir = np.array([10, 8, 9, 12])
livrer = np.array([[3, 9, 5, 2, 2, 8], [4, 10, 8, 8, 8, 10],
                   [2, 10, 6, 12, 3, 4], [8, 6, 2, 2, 11, 1]])
camions = np.array([6, 4, 3, 7, 2, 4])
D = (ouvrir, livrer, camions, 14)
print("limite faible :", plan(*D, liens=False, entier=False))
print("limite forte :", plan(*D, entier=False))
print("avec la coupe C1, C4, C5 :",
      plan(*D, coupes=[[0, 3, 4]], entier=False))
print("avec partage :", plan(*D))
print("sans partage :", plan(*D, partage=False))
# une région : 10 dépôts possibles et 30 communes, au hasard
r = np.random.default_rng(1)
P, Q = 100 * r.random((10, 2)), 100 * r.random((30, 2))
camions = r.integers(2, 10, 30)
km = np.hypot(*(P[:, None] - Q).transpose(2, 0, 1))
D = (r.integers(150, 250, 10), (km * camions / 10).round(),
     camions, 44)
print("région,", camions.sum(), "camions, dépôts de 44")
print("limites :", plan(*D, liens=False, entier=False),
      "puis", plan(*D, entier=False))
print("avec partage :", plan(*D), " sans partage :",
      plan(*D, partage=False))
