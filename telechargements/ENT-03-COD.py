# OPTIM, Programmation en nombres entiers, chapitre 3 : séparation et évaluation. Données fictives.

import math
import numpy as np
from scipy.optimize import linprog
ouvrir = np.array([10, 8, 9, 12])
livrer = np.array([[3, 9, 5, 2, 2, 8],
                   [4, 10, 8, 8, 8, 10],
                   [2, 10, 6, 12, 3, 4],
                   [8, 6, 2, 2, 11, 1]])
def modele(f, C, fort):
    m, n = C.shape
    X = np.eye(m * n)
    depot = np.kron(np.eye(m), np.ones((n, 1)))
    if fort:                   # chaque x <= y
        A = np.hstack([-depot, X])
    else:                      # somme des x <= n y
        A = np.hstack([-n * np.eye(m), depot.T])
    E = np.hstack([np.zeros((n, m)), np.tile(np.eye(n), m)])
    return np.r_[f, C.ravel()], A, E
def chercher(f, C, fort, U):
    m, n = C.shape
    c, A, E = modele(f, C, fort)
    attente = [[(0, 1)] * m]       # bornes de chaque y
    etapes = 0
    while attente:
        cas = attente.pop()        # le dernier cas ajouté
        s = linprog(c, A, np.zeros(len(A)), E, np.ones(n),
                    bounds=cas + [(0, 1)] * (m * n))
        etapes += 1
        if s.status == 2 or math.ceil(s.fun - 1e-6) >= U:
            continue               # impossible, ou trop cher
        y = s.x[:m]
        part = np.where((y > 1e-6) & (y < 1 - 1e-6), y, 0)
        if part.max() == 0:        # un plan entier
            U = round(s.fun)
            continue
        k = int(part.round(6).argmax())
        for v in (0, 1):           # le cas ouvert passe avant
            attente.append(cas[:k] + [(v, v)] + cas[k + 1:])
    return U, etapes
for fort in (False, True):
    U, etapes = chercher(ouvrir, livrer, fort, 39)
    print("limite", "forte :" if fort else "faible :",
          "minimum", U, "en", etapes, "étapes")
