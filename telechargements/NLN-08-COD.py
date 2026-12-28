# OPTIM, Algorithmes de l'optimisation non linéaire, chapitre 8 : méthodes de pénalité. Données fictives.

import numpy as np
from scipy.optimize import minimize
A = np.array([[3, 2.0], [1, 0]])       # puissance et chauffage
b = np.array([10, 1.6])
def f(p):
    if min(p) <= 0:
        return np.inf
    return p[0] + 2*p[1] + 32/(p[0]*p[1])
def pentes(p):
    x, y = p
    return np.array([1 - 32/(x**2*y), 2 - 32/(x*y**2)])
def tour(p, m, M):
    """Un tour : minimum avec les prix m, puis nouveaux prix."""
    prix = lambda p: np.maximum(0, m + M*(A @ p - b))
    r = minimize(lambda p: f(p) + prix(p) @ prix(p)/(2*M), p,
                 jac=lambda p: pentes(p) + A.T @ prix(p),
                 method="BFGS", options={"gtol": 1e-7})
    return r.x, prix(r.x)
p, m = np.array([1, 1.0]), np.zeros(2)
for k in range(1, 7):
    p, m = tour(p, m, 10)
    print("tour", k, p.round(4), "prix", m.round(4))
# le gradient avec une amende au carré : combien d'étapes ?
def etapes(M, p=(1.5, 1.5)):
    Q = lambda p: f(p) + M/2*max(0, A[0] @ p - 10)**2
    dQ = lambda p: pentes(p) + M*max(0, A[0] @ p - 10)*A[0]
    p, k = np.array(p), 0
    while np.linalg.norm(dQ(p)) > 1e-3 and k < 100000:
        d, t = -dQ(p), 1.0
        while Q(p + t*d) > Q(p) - t/4*(d @ d):
            t = t/2
        p, k = p + t*d, k + 1
    return k
for M in (1, 10, 100, 1000):
    print("amende", M, ":", etapes(M), "étapes de gradient")
