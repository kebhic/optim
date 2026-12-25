# OPTIM, Introduction à la recherche opérationnelle, chapitre 3 : variables, objectif, contraintes. Données fictives.

from scipy.optimize import linprog
besoin = [3, 2, 6, 9, 7, 4]
A = [[-1 if j in (k, (k - 1) % 6) else 0 for j in range(6)]
     for k in range(6)]
b = [-n for n in besoin]
r = linprog([1] * 6, A_ub=A, b_ub=b, integrality=[1] * 6)
print("personnes :", round(r.fun))
x = [round(v) for v in r.x]
print("couvert :",
      all(x[k] + x[k - 1] >= besoin[k] for k in range(6)))
