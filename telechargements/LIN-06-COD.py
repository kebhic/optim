# OPTIM, Programmation linéaire : méthodes et sensibilité, chapitre 6 : dualité et prix fictifs. Données fictives.

from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog
A = np.array([[1, 2, 1], [1, 3, 2], [1, 3, 1]])
b, c = np.array([40, 70, 80]), np.array([4, 9, 6])
usine = linprog(-c, A, b)
acheteur = linprog(b, -A.T, -c)
x, y = usine.x.round(6) + 0.0, acheteur.x.round(6) + 0.0
print("plan", x, "gain", c @ x)
print("prix", y, "total", b @ y)
print("reste x prix ", (b - A @ x) * y + 0.0)
print("surcoût x lots", (y @ A - c) * x + 0.0)

def simplexe_dual(T, base, noms):
    T = [[F(v) for v in ligne] for ligne in T]
    while min(ligne[-1] for ligne in T[:-1]) < 0:
        s = min(range(len(base)), key=lambda i: T[i][-1])
        N = [j for j in range(len(noms)) if T[s][j] < 0]
        if not N:
            return "aucun plan"
        k = min(N, key=lambda j: T[-1][j] / T[s][j])
        print("  sort", noms[base[s]], " entre", noms[k], end="")
        T[s] = [v / T[s][k] for v in T[s]]
        for i in set(range(len(T))) - {s}:
            T[i] = [u - T[i][k] * v for u, v in zip(T[i], T[s])]
        base[s] = k
        print("  gain", -T[-1][-1])
    return {noms[j]: str(T[i][-1]) for i, j in enumerate(base)}
noms = ["x1", "x2", "x3", "e1", "e2", "e3", "s"]
def avec(nouvelle):         # dernier tableau, une ligne de plus
    return [[1, 1, 0, 2, -1, 0, 0, 10], [0, 1, 1, -1, 1, 0, 0, 30],
            [0, 1, 0, -1, 0, 1, 0, 40], nouvelle,
            [0, -1, 0, -2, -2, 0, 0, -220]]
for texte, ligne in (
        ("au moins 5 de concentré", [0, -1, 0, 0, 0, 0, 1, -5]),
        ("au plus 24 de sauce", [0, -1, 0, 1, -1, 0, 1, -6]),
        ("au moins 25 de concentré", [0, -1, 0, 0, 0, 0, 1, -25])):
    print(texte)
    print("  ", simplexe_dual(avec(ligne), [0, 2, 5, 6], noms))
