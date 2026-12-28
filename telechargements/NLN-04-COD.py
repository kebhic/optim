# OPTIM, Algorithmes de l'optimisation non linéaire, chapitre 4 : méthodes de quasi-Newton. Données fictives.

import time
import numpy as np
from scipy.optimize import minimize
# ajuster les ventes : Gauss-Newton
t = np.array([1, 2, 3, 4, 6.0])
v = np.array([40, 62, 79, 86, 96.0])
def ecarts(q):
    return q[0]*(1 - np.exp(-q[1]*t)) - v
def jacobienne(q):
    e = np.exp(-q[1]*t)
    return np.column_stack([1 - e, q[0]*t*e])
q = np.array([80, 0.3])
for k in range(5):
    r, J = ecarts(q), jacobienne(q)
    print(k, q.round(3), "somme des carrés", round(r @ r, 2))
    q = q - np.linalg.solve(J.T @ J, J.T @ r)
# un problème de 1 000 réglages
n = 1000
w = np.linspace(1, 1000, n)
def F(x):
    return np.sum(w*(x - 1)**2)/2 + np.sum(np.diff(x)**4)
def dF(x):
    c = 4*np.diff(x)**3
    return w*(x - 1) + np.r_[0, c] - np.r_[c, 0]
for m in ("BFGS", "L-BFGS-B"):
    t0 = time.time()
    r = minimize(F, np.zeros(n), jac=dF, method=m)
    s = time.time() - t0
    print(m, ":", r.nit, "étapes, coût %.0e," % r.fun,
          "moins d'une seconde" if s < 1 else "plus d'une seconde")
