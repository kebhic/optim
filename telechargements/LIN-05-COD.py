# OPTIM, Programmation linéaire : méthodes et sensibilité, chapitre 5 : le simplexe révisé. Données fictives.

import numpy as np
from scipy.optimize import linprog
def pivoter(inverse, d, s):       # une seule colonne change
    ligne = inverse[s] / d[s]
    inverse = inverse - np.outer(d, ligne)
    inverse[s] = ligne
    return inverse
hasard = np.random.default_rng(1)
m, n = 50, 5000                   # 4 ressources par produit
A = np.zeros((m, n))
for j in range(n):
    lignes = hasard.choice(m, 4, replace=False)
    A[lignes, j] = hasard.integers(1, 10, 4)
b, c = hasard.integers(200, 400, m), hasard.integers(5, 30, n)
base, inverse, pas = list(range(n, n + m)), np.eye(m), 0
gains = np.concatenate([c, np.zeros(m)])
while True:
    plan, prix = inverse @ b, gains[base] @ inverse
    net = np.concatenate([c - prix @ A, -prix])
    k = int(net.argmax())
    if net[k] < 1e-9:
        break
    d = inverse @ (A[:, k] if k < n else np.eye(m)[k - n])
    q = np.where(d > 1e-9, plan / np.where(d > 1e-9, d, 1), np.inf)
    s = int(q.argmin())
    inverse, pas = pivoter(inverse, d, s), pas + 1
    base[s] = k
print("gain", round(float(prix @ b), 3), "en", pas, "pas")
print("autre solveur", round(-linprog(-c, A, b).fun, 3))
print("multiplications par pas, tableau :", (m + 1) * (n + m + 1))
print("multiplications par pas, révisé  :",
      4 * n + 4 * m + (m + 1) ** 2)

# un pivot presque nul, puis trois pas ordinaires
for petit in (1e-3, 1e-6, 1e-9, 1e-12):
    B, inverse = np.eye(3), np.eye(3)
    for s, a in ((0, [petit, 2, 3]), (1, [1, 3, 1]),
                 (2, [1, 1, 2]), (0, [2, 1, 1])):
        inverse = pivoter(inverse, inverse @ np.array(a), s)
        B[:, s] = a
    faute = abs(inverse @ B - np.eye(3)).max()
    neuf = abs(np.linalg.inv(B) @ B - np.eye(3)).max()
    print(f"pivot {petit:.0e} : erreur {faute:.0e},",
          "recalculé sous 1e-14 :", neuf < 1e-14)
