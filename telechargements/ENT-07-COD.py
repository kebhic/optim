# OPTIM, Programmation en nombres entiers, chapitre 7 : couvrir et partitionner. Données fictives.

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, linprog, milp
cout = np.array([2, 7, 3, 4, 3, 2])
sert = [(2, 3, 4), (3, 4, 6), (1, 2, 5), (4, 5, 6), (1, 3), (1, 2)]
A = np.array([[int(q in s) for s in sert] for q in range(1, 7)])
def limite(A, cout, b=None):
    """Relaxation : limite, solution et prix des quartiers."""
    b = np.ones(len(A)) if b is None else b
    r = linprog(cout, A_ub=-A, b_ub=-b)
    prix = -r.ineqlin.marginals
    return round(r.fun, 2), r.x.round(2) + 0, prix.round(2) + 0
def minimum(A, cout, haut=np.inf):
    """Coût minimum ; haut = 1 pour partitionner."""
    r = milp(cout, constraints=LinearConstraint(A, 1, haut),
             integrality=np.ones(len(cout)), bounds=Bounds(0, 1))
    return round(r.fun)
def glouton(A, cout):
    """Le moins cher par nouveau quartier."""
    reste, total = np.ones(len(A), dtype=bool), 0
    while reste.any():
        neufs = A[reste].sum(axis=0)
        chacun = np.full(len(cout), np.inf)
        np.divide(cout, neufs, out=chacun, where=neufs > 0)
        s = np.argmin(chacun)
        total += cout[s]
        reste &= A[:, s] == 0
    return int(total)
z, x, y = limite(A, cout)
print("limite :", z, " sites :", x.tolist())
print("prix :", y.tolist())
print("couvrir :", minimum(A, cout),
      " partitionner :", minimum(A, cout, 1),
      " règle :", glouton(A, cout))
# la coupe : au moins deux de ces sites
coupe = np.array([1, 1, 1, 0, 1, 1])
z, x, _ = limite(np.vstack([A, coupe]), cout,
                 np.array([1] * 6 + [2]))
print("avec la coupe :", z, " sites :", x.tolist())
# un nouveau site pour Q1 et Q6, coût 4
nouveau = np.array([1, 0, 0, 0, 0, 1])
A7, cout7 = np.column_stack([A, nouveau]), np.append(cout, 4)
print("nouveau site, valeur :", y @ nouveau,
      " limite :", limite(A7, cout7)[0],
      " minimum :", minimum(A7, cout7))
# une grande ville : 80 quartiers, 150 sites
r = np.random.default_rng(1)
A = (r.random((80, 150)) < 0.06).astype(int)
A = A[:, A.sum(axis=0) > 0]
cout = 3 + A.sum(axis=0) + r.integers(0, 6, A.shape[1])
print("grande ville : limite", limite(A, cout)[0],
      " minimum", minimum(A, cout), " règle", glouton(A, cout))
print("plus grand site :", A.sum(axis=0).max())
