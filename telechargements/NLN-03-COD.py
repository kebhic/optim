# OPTIM, Algorithmes de l'optimisation non linéaire, chapitre 3 : méthode de Newton. Données fictives.

import numpy as np
def f(p):
    x, y = p
    return x + 2*y + 32/(x*y) if min(p) > 0 else np.inf
def pentes(p):
    x, y = p
    return np.array([1 - 32/(x*x*y), 2 - 32/(x*y*y)])
def hessienne(p):
    x, y = p
    return 32*np.array([[2/(x**3*y), 1/(x*y)**2],
                        [1/(x*y)**2, 2/(x*y**3)]])
def newton_prudent(f, pentes, hessienne, p, but, maxi=50):
    p, pas = np.array(p, float), []
    while np.abs(p - but).max() >= 0.01 and len(pas) < maxi:
        g = pentes(p)
        d = np.linalg.solve(hessienne(p), -g)
        t = 1.0
        while f(p + t*d) > f(p) + t/4 * (g @ d):
            t /= 2
        p = p + t*d
        pas.append(t)
    return p, pas
but = np.array([4, 2])
for d in ((2, 4), (8, 4), (1, 1), (9, 0.5)):
    p, pas = newton_prudent(f, pentes, hessienne, d, but)
    print("départ", d, ":", len(pas), "étapes, pas", pas[:3], "...")
# la selle des deux machines
def machines(p):
    x, y = p
    return 10 + x*x + y*y + 3*x*y - 5*x - 5*y
M = np.array([[2., 3.], [3., 2.]])
def pm(p):
    return M @ p - 5
p = np.array([1.5, 1.0])
q = p + np.linalg.solve(M, -pm(p))
print("Newton pur :", q, "coût", round(machines(q), 3))
l = np.linalg.eigvalsh(M)
mu = 1 - l[0]        # la plus petite courbure devient 1
print("courbures :", l.round(3), " on ajoute", round(mu, 3))
for k in range(2):
    p = p + np.linalg.solve(M + mu*np.eye(2), -pm(p))
    print("corrigé  :", p.round(3), "coût", round(machines(p), 3))
# avec les logarithmes : trois parts A, B et C
def newton_log(p, but, maxi=50):
    p, k = np.array(p, float), 0
    while np.abs(p - but).max() >= 0.01 and k < maxi:
        A, B, C = p[0], 2*p[1], 32/(p[0]*p[1])
        H = np.array([[A + C, C], [C, B + C]])
        d = np.linalg.solve(H, -np.array([A - C, B - C]))
        p = p*np.exp(d)
        k += 1
        if k == 1:
            print("  première étape :", p.round(3))
    return k
for d in ((2, 4), (8, 4), (1, 1), (9, 0.5)):
    print("logarithmes", d, ":", newton_log(d, but), "étapes")
