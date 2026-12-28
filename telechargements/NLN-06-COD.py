# OPTIM, Algorithmes de l'optimisation non linéaire, chapitre 6 : descente par coordonnées. Données fictives.

import numpy as np
from sklearn.linear_model import Lasso
# données simulées : 100 observations, 500 variables, 5 utiles
rng = np.random.default_rng(1)
n, p = 100, 500
X = rng.normal(size=(n, p))
X = X / np.linalg.norm(X, axis=0)
vrai = np.zeros(p)
vrai[:5] = [10, -8, 6, -5, 4]
v = X @ vrai + 0.3*rng.normal(size=n)
def lasso(X, v, s, tol=1e-8):
    b, r, k = np.zeros(X.shape[1]), v.copy(), 0
    while True:
        k, plus_grand = k + 1, 0
        for j in range(len(b)):
            z = X[:, j] @ r + b[j]
            nouveau = np.sign(z)*max(abs(z) - s, 0)
            r -= X[:, j]*(nouveau - b[j])
            plus_grand = max(plus_grand, abs(nouveau - b[j]))
            b[j] = nouveau
        if plus_grand < tol:
            return b, k
print("tout est nul à partir de", round(max(abs(X.T @ v)), 2))
for s in (3, 2, 1, 0.5):
    b, k = lasso(X, v, s)
    m = Lasso(alpha=s/n, fit_intercept=False, tol=1e-12,
              max_iter=100000).fit(X, v)
    pareil = np.allclose(b, m.coef_, atol=1e-5)
    print("pénalité", s, ":", np.sum(b != 0), "variables,", k,
          "tours,", "comme scikit-learn" if pareil else "différent")
    print("   les cinq utiles :", b[:5].round(2))
