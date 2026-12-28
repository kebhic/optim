# OPTIM, Algorithmes de l'optimisation non linéaire, chapitre 9 : barrières et points intérieurs. Données fictives.

import numpy as np
from scipy.optimize import linprog
def interieur(A, b, c, montrer=False):
    """Maximise c x avec A x <= b et x >= 0, par l'intérieur."""
    m, n = A.shape
    x, z = np.ones(n), np.ones(n)            # plan, et ses marges
    s, y = 10*np.ones(m), np.ones(m)         # restes, et prix
    for k in range(100):
        ecart = (x @ z + s @ y)/(m + n)
        r1, r2 = b - A @ x - s, c - A.T @ y + z
        faute = max(abs(r1).max(), abs(r2).max())
        if montrer:
            print(k, "plan", x.round(2), "prix", y.round(2),
                  "gain", round(c @ x, 2))
        if max(ecart, faute) < 1e-6:
            return x, y, k
        t = ecart/10                   # on vise plus près du but
        K = np.block([[np.diag(z/x), A.T], [A, -np.diag(s/y)]])
        d = np.linalg.solve(K, np.r_[t/x - z + r2, r1 - t/y + s])
        dx, dy = d[:n], d[n:]
        dz, ds = t/x - z - z/x*dx, t/y - s - s/y*dy
        def pas(v, dv):                # 95 % du chemin au mur
            i = dv < 0
            return min(1, 0.95*min(-v[i]/dv[i], default=2))
        u = min(pas(x, dx), pas(s, ds))
        w = min(pas(y, dy), pas(z, dz))
        x, s, y, z = x + u*dx, s + u*ds, y + w*dy, z + w*dz
# la conserverie du volume de programmation linéaire
A = np.array([[1, 2, 1], [1, 3, 2], [1, 3, 1.0]])
b, c = np.array([40, 70, 80.0]), np.array([4, 9, 6.0])
interieur(A, b, c, montrer=True)
# des problèmes de plus en plus grands
for n in (10, 50, 200, 800):
    g = np.random.default_rng(1)
    A = g.uniform(0, 1, (n, n))
    b, c = A.sum(1), A.T @ g.uniform(0, 1, n)
    x, y, k = interieur(A, b, c)
    ref = -linprog(-c, A, b).fun
    print(n, "variables :", k, "étapes, même gain que scipy :",
          np.isclose(c @ x, ref, rtol=1e-5))
