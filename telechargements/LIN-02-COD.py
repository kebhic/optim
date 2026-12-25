# OPTIM, Programmation linéaire : méthodes et sensibilité, chapitre 2 : polyèdres et sommets. Données fictives.

from collections import Counter
from itertools import combinations
import numpy as np
A = np.array([[1, 2, 1, 1, 0, 0], [1, 3, 2, 0, 1, 0],
              [1, 3, 1, 0, 0, 1]], float)
def sommets(cuisson):
    b, vus = np.array([40, cuisson, 80.]), Counter()
    for J in combinations(range(6), 3):
        B = A[:, J]
        if abs(np.linalg.det(B)) > 1e-9:
            x = np.zeros(6)
            x[list(J)] = np.linalg.solve(B, b)
            if x.min() > -1e-9:
                vus[tuple(int(v) for v in x[:3].round())] += 1
    return vus
for h in (70, 60):
    print(h, "heures :", len(sommets(h)), "sommets")
    for s, k in sorted(sommets(h).items()):
        print("  ", s, ":", k, "base" + "s" * (k > 1))
