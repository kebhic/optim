# OPTIM, Programmation en nombres entiers, chapitre 2 : relaxation et bornes. Données fictives.

import numpy as np
from scipy.optimize import linprog
ouvrir = np.array([10, 8, 9, 12])
livrer = np.array([[3, 9, 5, 2, 2, 8],
                   [4, 10, 8, 8, 8, 10],
                   [2, 10, 6, 12, 3, 4],
                   [8, 6, 2, 2, 11, 1]])
m, n = livrer.shape
def relaxation(M=None):
    """M : un lien par dépôt. Sans M : 24 liens."""
    c = np.r_[ouvrir, livrer.ravel()]    # y, puis x
    X = np.eye(m * n)
    E = np.hstack([np.zeros((n, m)),     # chaque commune
                   np.tile(np.eye(n), m)])
    depot = np.kron(np.eye(m), np.ones((n, 1)))
    if M:                      # somme des x <= M y
        A = np.hstack([-M * np.eye(m), depot.T])
    else:                      # chaque x <= y
        A = np.hstack([-depot, X])
    s = linprog(c, A, np.zeros(len(A)), E, np.ones(n),
                bounds=(0, 1))
    y = abs(s.x[:m]).round(2)
    return round(s.fun, 2), y.tolist()
for M in (60, 12, 6):
    print("M =", M, ":", *relaxation(M))
print("24 liens :", *relaxation())
def cout(S):
    S = sorted(S)
    return int(ouvrir[S].sum() + livrer[S].min(0).sum())
def voisins(S):
    tous = set(range(m))
    for a in [None, *S]:             # on enlève a
        for b in [None, *(tous - S)]:  # on ajoute b
            V = (S - {a}) | ({b} - {None})
            if V and V != S:
                yield V
S = {0}                              # on part de D1
while True:
    print("plan", ["D" + str(i + 1) for i in sorted(S)],
          cout(S))
    V = min(voisins(S), key=cout)
    if cout(V) >= cout(S):
        break
    S = V
