# OPTIM, Algorithmes de l'optimisation non linéaire, chapitre 1 : conditions du premier et du second ordre. Données fictives.

import numpy as np
from scipy.optimize import minimize
def f(p):
    x, y = p
    return x + 2*y + 32/(x*y)
def pentes(p):
    x, y = p
    return np.array([1 - 32/(x*x*y), 2 - 32/(x*y*y)])
def courbures(p):
    x, y = p
    return 32*np.array([[2/(x**3*y), 1/(x*y)**2],
                        [1/(x*y)**2, 2/(x*y**3)]])
def juger(H):
    """Test du second ordre pour deux variables."""
    a, d = H[0, 0], np.linalg.det(H)
    if abs(d) < 1e-9:
        return "le test ne dit rien"
    if d < 0:
        return "point selle"
    return "minimum local" if a > 0 else "maximum local"
print("séchoir : pentes", pentes((4, 2)))
H = courbures((4, 2))
print(H, round(np.linalg.det(H), 4), juger(H))
M = np.array([[2., 3.], [3., 2.]])
print("machines :", round(np.linalg.det(M), 4), juger(M))
# quatre départs, une seule arrivée
for d in ((2, 4), (8, 4), (1, 1), (9, 0.5)):
    r = minimize(f, d, jac=pentes, bounds=[(0.1, 20)]*2)
    print("départ", d, "arrivée", r.x.round(3),
          "coût", round(r.fun, 4))
# le coût n'est jamais sous 12
r = np.random.default_rng(1)
x, y = r.uniform(0.1, 20, (2, 1_000_000))
print("plus petit coût au hasard :", round(f((x, y)).min(), 5))
# machines : le minimum est au bord
def machines(p):
    x, y = p
    return 10 + x*x + y*y + 3*x*y - 5*x - 5*y
for d in ((1.1, 1), (1, 1.1)):
    r = minimize(machines, d, bounds=[(0, 5)]*2)
    print("départ", d, "arrivée", (r.x + 0).round(3),
          "coût", round(r.fun, 4))
