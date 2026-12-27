# OPTIM, Programmation en nombres entiers, chapitre 10 : programmes mixtes non linéaires. Données fictives.

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
def modele(centrales, besoin, tangentes, entier, forte):
    """Variables : puissances p, décisions y, carrés estimés w."""
    fixe, b, q, maxi = centrales
    n = len(fixe)
    I, O = np.eye(n), np.zeros((n, n))
    A = [np.r_[np.ones(n), np.zeros(2 * n)],
         *np.hstack([I, -maxi * I, O])]
    bas = [besoin] + [-np.inf] * n
    haut = [besoin] + [0] * n
    for i, t in tangentes:         # w >= 2 t p - t² (ou t² y)
        A.append(np.r_[2 * t * I[i], -t * t * forte * I[i], -I[i]])
        bas.append(-np.inf)
        haut.append(0 if forte else t * t)
    r = milp(np.r_[b, fixe, q],
             constraints=LinearConstraint(np.array(A), bas, haut),
             bounds=Bounds(0, np.r_[maxi, np.ones(n),
                                    np.full(n, np.inf)]),
             integrality=entier * np.repeat([0, 1, 0], n))
    return r.fun, *np.split(r.x, 3)
def repartir(centrales, besoin, S):
    """Meilleure répartition entre les centrales de S."""
    fixe, b, q, maxi = (v[S] for v in centrales)
    if maxi.sum() < besoin:
        return None
    bas, haut = 0.0, 1000.0
    for _ in range(80):
        m = (bas + haut) / 2
        p = np.clip((m - b) / (2 * q), 0, maxi)
        bas, haut = (m, haut) if p.sum() < besoin else (bas, m)
    return p, (fixe + b * p + q * p * p).sum()
def tours(centrales, besoin, forte, montrer=False):
    """Tangentes et décisions, tour après tour."""
    T, mieux, k = [], np.inf, 0
    while True:
        k += 1
        z, p, y, w = modele(centrales, besoin, T, 1, forte)
        S = np.flatnonzero(y > 0.5)
        p, cout = repartir(centrales, besoin, S)
        mieux = min(mieux, cout)
        if montrer:
            print("tour", k, ": limite", round(z, 2), " centrales",
                  "".join("ABC"[i] for i in S),
                  " coût", round(cout, 2))
        if mieux - z < 1e-4:
            return round(float(mieux), 2), k
        T += list(zip(S, p))
def relaxation(centrales, besoin, forte):
    """Limite sans décisions, avec beaucoup de tangentes."""
    T = [(i, t) for i, u in enumerate(centrales[3])
         for t in np.linspace(0, u, 241)]
    return round(modele(centrales, besoin, T, 0, forte)[0], 2)
C = tuple(map(np.array, ([160, 280, 80], [5, 7, 7], [0.1, 0.2, 0.1],
                         [40.0, 60, 60])))
print("minimum et tours :", tours(C, 60, False, montrer=True))
print("limite simple :", relaxation(C, 60, False),
      " limite forte :", relaxation(C, 60, True))
r = np.random.default_rng(4)       # 12 centrales, 300 mégawatts
C = (r.integers(80, 400, 12), r.integers(4, 10, 12),
     r.integers(5, 25, 12) / 100, r.integers(4, 9, 12) * 10.0)
print("12 centrales : limites", relaxation(C, 300, False), "et",
      relaxation(C, 300, True))
for forte in (False, True):
    z, k = tours(C, 300, forte)
    print("tangentes", "fortes" if forte else "simples", ": minimum",
          z, " tours", k)
