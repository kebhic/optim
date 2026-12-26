# OPTIM, Programmation linéaire : méthodes et sensibilité, chapitre 8 : programmation paramétrique. Données fictives.

import numpy as np
from scipy.optimize import linprog
A = np.array([[1, 2, 1], [1, 3, 2], [1, 3, 1]], float)
b, gain = np.array([40, 70, 80.]), np.array([4, 9, 6.])
eau = np.array([1, 2, 2.])
def point(c, A=A, b=b, gain=gain, eau=eau):
    x = linprog(-c, A, b).x
    return round(float(eau @ x), 6), round(float(gain @ x), 6)
def compromis(gauche, droite, **k):    # coins entre deux points
    (e1, g1), (e2, g2) = gauche, droite
    if e2 - e1 < 1e-6:
        return []
    taxe = (g2 - g1) / (e2 - e1)
    c = k.get("gain", gain) - taxe * k.get("eau", eau)
    e, g = point(c, **k)
    if g - taxe * e < g1 - taxe * e1 + 1e-6:
        return []                      # rien au-dessus de la droite
    return (compromis(gauche, (e, g), **k) + [(e, g)]
            + compromis((e, g), droite, **k))
debut, fin = (0.0, 0.0), point(gain)
coins = [debut] + compromis(debut, fin) + [fin]
print("eau et gain :", coins)
print("taxes :", [round((h[1] - k[1]) / (h[0] - k[0]), 2) + 0.0
                  for k, h in zip(coins, coins[1:])])
for quota in (20, 50, 65):
    r = linprog(-gain, np.vstack([A, eau]), np.append(b, quota))
    print("quota", quota, "gain", round(-r.fun, 2),
          "prix de l'eau", round(-r.ineqlin.marginals[3], 2))
hasard = np.random.default_rng(8)
for n in (5, 20, 50):                  # combien de coins ?
    N = []
    for _ in range(30):
        k = dict(A=hasard.integers(1, 10, (n, n)).astype(float),
                 b=hasard.integers(50, 200, n).astype(float),
                 gain=hasard.integers(1, 10, n).astype(float),
                 eau=hasard.integers(1, 10, n).astype(float))
        fin = point(k["gain"], **k)
        N.append(len(compromis(debut, fin, **k)) + 2)
    print(n, "produits :", round(np.mean(N), 1), "coins,",
          "au plus", max(N))
