# OPTIM, Algorithmes de l'optimisation non linéaire, chapitre 10 : programmation quadratique successive. Données fictives.

import numpy as np
from scipy.optimize import minimize
r = np.array([4, 8, 12.0])               # rendements, en %
S = np.diag([1, 4, 9.0])                 # variances
E = np.array([np.ones(3), r])            # total, et rendement
def portefeuille(R, montrer=False):
    """Risque le plus petit pour un rendement R, parts >= 0."""
    w = np.array([(12 - R)/8, 0, (R - 4)/8])       # départ permis
    zero = [1]                           # parts gardées à zéro
    while True:
        F = np.vstack([E, np.eye(3)[zero]])
        n = len(F)
        K = np.block([[S, F.T], [F, np.zeros((n, n))]])
        z = np.linalg.solve(K, np.r_[np.zeros(3), 1, R, 0*F[2:, 0]])
        v, prix = z[:3], -z[5:]          # but, et prix des zéros
        if montrer:
            print(" ", w.round(3), "zéros", zero,
                  "but", v.round(3), "prix", prix.round(2))
        if np.allclose(v, w):
            if min(prix, default=0) >= 0:
                return w
            zero.pop(int(np.argmin(prix)))         # on libère
            continue
        u = [a/(a - b) if b < 0 else 1 for a, b in zip(w, v)]
        k = int(np.argmin(u))
        w = w + u[k]*(v - w)
        if u[k] < 1:
            w[k] = 0
            zero.append(k)               # une part arrive à zéro
print("rendement 11 :")
portefeuille(11, montrer=True)
for R in range(6, 13):
    w = portefeuille(R)
    s = (w @ S @ w)**0.5
    print(R, "parts", w.round(3), "risque", s.round(3))
# le séchoir avec la limite courbe, par un logiciel
f = lambda p: p[0] + 2*p[1] + 32/(p[0]*p[1])
q = minimize(f, [4, 2], method="SLSQP", bounds=[(.1, None)]*2,
             constraints={"type": "ineq", "fun":
                          lambda p: 20 - 3*p[0]**2 - 2*p[1]**2})
print("SLSQP :", q.x.round(3), "coût", round(q.fun, 3),
      "étapes", q.nit)
