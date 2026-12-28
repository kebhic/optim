# OPTIM, Algorithmes de l'optimisation non linéaire, chapitre 7 : conditions KKT. Données fictives.

import numpy as np
from scipy.optimize import minimize, nnls
def f(p):
    return p[0] + 2*p[1] + 32/(p[0]*p[1])
def pentes(p):
    return np.array([1 - 32/(p[0]**2*p[1]), 2 - 32/(p[0]*p[1]**2)])
def kkt(p, A, b, tol=1e-5):
    """Vérifie les conditions KKT pour les limites A p <= b."""
    marge = b - A @ p
    if marge.min() < -tol:
        return "point interdit"
    touche = marge < tol
    m = np.zeros(len(b))
    reste = np.linalg.norm(pentes(p))
    if touche.any():     # prix positifs qui équilibrent les pentes
        m[touche], reste = nnls(A[touche].T, -pentes(p))
    if reste > tol:
        return "pentes non équilibrées"
    return "conditions vérifiées, prix " + str(m.round(3))
A = np.array([[3, 2.0], [1, 0]])       # puissance, puis chauffage
for limite in (1.6, 3):
    b = np.array([10, limite])
    c = {"type": "ineq", "fun": lambda p: b - A @ p,
         "jac": lambda p: -A}
    r = minimize(f, [1, 1], jac=pentes, constraints=c,
                 method="SLSQP", bounds=[(0.1, None)]*2,
                 options={"ftol": 1e-14})
    print("x <=", limite, ":", r.x.round(3), "coût %.3f" % r.fun)
    print("   ", kkt(r.x, A, b))
b = np.array([10, 3])
for p in ([4, 2], [1, 3.5], [2, 2]):
    print(p, ":", kkt(np.array(p, float), A, b))
