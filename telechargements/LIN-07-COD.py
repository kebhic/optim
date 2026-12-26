# OPTIM, Programmation linéaire : méthodes et sensibilité, chapitre 7 : analyse de sensibilité. Données fictives.

import numpy as np
from scipy.optimize import linprog
A = np.array([[1, 2, 1], [1, 3, 2], [1, 3, 1]], float)
b, c = np.array([40, 70, 80.]), np.array([4, 9, 6.])
Tout = np.hstack([A, np.eye(3)])
def tient(base, b, c):                 # la base est-elle la bonne ?
    g = np.append(c, [0, 0, 0])
    plan = np.linalg.solve(Tout[:, base], b)
    prix = np.linalg.solve(Tout[:, base].T, g[base])
    net = g - prix @ Tout
    return bool(plan.min() > -1e-9 and net.max() < 1e-9)
def meilleur(b, c):
    r = linprog(-c, A, b)
    return [round(float(v), 2) + 0.0 for v in r.x], round(-r.fun, 2)
base = [0, 2, 5]                       # jus, sauce, écart de mise
baisse, hausse = np.array([5, 30, 40]), np.array([30, 10, np.inf])
def part(d):                           # la règle des 100 %
    return float(sum(np.where(d > 0, d / hausse, -d / baisse)))
print("ressources en plus")
for d in ([15, 5, 0], [10, -15, 0], [30, 30, 0], [-3, 6, 0]):
    d = np.array(d, float)
    print(d, f"part {part(d):.0%}", "prix gardés :",
          tient(base, b + d, c), *meilleur(b + d, c))
print("un sommet dégénéré, avec 35 tonnes")
b35 = np.array([35, 70, 80.])
for base in ([0, 2, 5], [2, 4, 5]):
    g = np.append(c, [0, 0, 0])
    prix = np.linalg.solve(Tout[:, base].T, g[base])
    bons = [s for s in np.arange(0, 12.01, 0.25)
            if tient(base, b35, np.array([4, 9, s]))]
    print("prix", prix.round(6) + 0.0,
          "sauce de", bons[0], "à", bons[-1])
