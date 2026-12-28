# OPTIM, Algorithmes de l'optimisation non linéaire, chapitre 5 : régions de confiance. Données fictives.

import numpy as np
from scipy.optimize import least_squares, minimize
# Levenberg-Marquardt sur les ventes, depuis a = 50 et b = 2
t = np.array([1, 2, 3, 4, 6.0])
v = np.array([40, 62, 79, 86, 96.0])
def ecarts(q):
    return q[0]*(1 - np.exp(-q[1]*t)) - v
def jacobienne(q):
    e = np.exp(-q[1]*t)
    return np.column_stack([1 - e, q[0]*t*e])
def S(q):
    return ecarts(q) @ ecarts(q)
q, mu = np.array([50, 2.0]), 0.01
for k in range(1, 9):
    r, J = ecarts(q), jacobienne(q)
    A = J.T @ J
    d = np.linalg.solve(A + mu*np.diag(np.diag(A)), -J.T @ r)
    if S(q + d) < S(q):
        q = q + d
        print(k, "mu = %g," % mu, "on avance :", q.round(3),
              "S = %.2f" % S(q))
        mu = mu/10
    else:
        print(k, "mu = %g," % mu, "on refuse")
        mu = 10*mu
# scipy contient cette méthode
for depart in ([50, 2], [100, 4]):
    m = least_squares(ecarts, depart, jac=jacobienne, method="lm")
    print("scipy, depuis", depart, ":", m.x.round(3))
# la fonction à deux creux : partir de (0 ; 1)
W = lambda p: (p[0]**2 - 1)**2/4 + p[1]**2/2
g = lambda p: np.array([p[0]**3 - p[0], p[1]])
H = lambda p: np.array([[3*p[0]**2 - 1, 0], [0, 1.0]])
p = np.array([0, 1.0])
print("Newton :", p - np.linalg.solve(H(p), g(p)))
m = minimize(W, p, jac=g, hess=H, method="trust-exact")
print("région de confiance :", abs(m.x).round(3), m.nit, "étapes")
