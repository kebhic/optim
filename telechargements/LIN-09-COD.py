# OPTIM, Programmation linéaire : méthodes et sensibilité, chapitre 9 : études de cas. Données fictives.

import numpy as np
from scipy.optimize import linprog, milp, LinearConstraint
# l'atelier : 4 mois ; normales, supplementaires, stocks
d = [80, 90, 130, 140]
cout = [10] * 4 + [14] * 4 + [1] * 4
R = np.hstack([np.eye(4), np.eye(4), np.eye(4, k=-1) - np.eye(4)])
bornes = [(0, 100)] * 4 + [(0, 30)] * 4 + [(0, None)] * 4
r = linprog(cout, A_eq=R, b_eq=d, bounds=bornes)
z = np.round(r.x).astype(int)
print("normales", z[:4], "suppl.", z[4:8], "stocks", z[8:])
print("cout", round(r.fun), " prix", np.round(r.eqlin.marginals))
# le magasin : un employe commence le jour j, pour 5 jours
D = np.array([13, 11, 8, 11, 7, 11, 12])
A = np.array([[(i - j) % 7 < 5 for j in range(7)]
              for i in range(7)], float)
r = linprog(np.ones(7), -A, -D)
haut = np.ceil(r.x - 1e-9)
print("lineaire", round(r.fun, 2), " arrondi", int(haut.sum()))
e = milp(np.ones(7), integrality=np.ones(7),
         constraints=LinearConstraint(A, D, np.inf))
print("entier  ", round(e.fun))
x = np.array([1, 3, 0, 5, 0, 5, 2])
print("presents", (A @ x).astype(int), " total", x.sum())
