# OPTIM, Gestion des stocks, chapitre 2 : la quantité économique de commande. Données fictives.

from math import sqrt
from scipy.optimize import minimize_scalar
D, K, h = 1200, 5000, 300
C = lambda Q: D / Q * K + Q / 2 * h
r = minimize_scalar(C, bounds=(1, 1200), method="bounded")
print(sqrt(2 * K * D / h), round(r.x, 2), round(r.fun, 2))

Q = 200
for a in (0.5, 0.8, 1.25, 1.5, 2):
    print(a, round(C(a * Q) / C(Q) - 1, 4))
