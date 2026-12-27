# OPTIM, Programmation en nombres entiers, chapitre 5 : séparation et coupes. Données fictives.

import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
def resoudre(f, C, long, **options):
    m, n = C.shape
    X = np.eye(m * n)
    depot = np.kron(np.eye(m), np.ones((n, 1)))
    if long:                   # chaque x <= y
        A = np.hstack([-depot, X])
    else:                      # somme des x <= n y
        A = np.hstack([-n * np.eye(m), depot.T])
    E = np.hstack([np.zeros((n, m)), np.tile(np.eye(n), m)])
    return milp(np.r_[f, C.ravel()],
                constraints=[LinearConstraint(A, -np.inf, 0),
                             LinearConstraint(E, 1, 1)],
                integrality=np.r_[np.ones(m), np.zeros(m * n)],
                bounds=Bounds(0, 1), options=options)
def montrer(nom, r):
    print(nom, ": coût", round(r.fun), " limite",
          round(r.mip_dual_bound, 2), " cas", r.mip_node_count)
ouvrir = np.array([10, 8, 9, 12])
livrer = np.array([[3, 9, 5, 2, 2, 8],
                   [4, 10, 8, 8, 8, 10],
                   [2, 10, 6, 12, 3, 4],
                   [8, 6, 2, 2, 11, 1]])
montrer("coopérative", resoudre(ouvrir, livrer, False))
r = np.random.default_rng(0)       # 20 dépôts, 40 communes
f, C = r.integers(20, 41, 20), r.integers(1, 31, (20, 40))
montrer("modèle court", resoudre(f, C, False))
montrer("modèle long", resoudre(f, C, True))
montrer("écart de 5 %", resoudre(f, C, False, mip_rel_gap=0.05))
