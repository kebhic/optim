# OPTIM, Algorithmes de l'optimisation non linéaire, chapitre 2 : descente de gradient. Données fictives.

import numpy as np
def f(p):
    x, y = p
    return x + 2*y + 32/(x*y) if min(p) > 0 else np.inf
def pentes(p):
    x, y = p
    return np.array([1 - 32/(x*x*y), 2 - 32/(x*y*y)])
def adaptatif(p, s=2.0, tol=1e-3, maxi=1000):
    """Pas divisé par deux tant que le coût ne baisse pas assez."""
    p, essais, trace = np.array(p, float), 0, []
    for k in range(maxi):
        g = pentes(p)
        if np.abs(g).max() < tol:      # arrêt : pentes petites
            break
        t = s
        essais += 1
        while f(p - t*g) > f(p) - t/2 * (g @ g):
            t /= 2
            essais += 1
        p = p - t*g
        trace.append((t, p.round(3), round(f(p), 3)))
    return p, k, essais, trace
p, k, essais, trace = adaptatif((1, 1))
for t, q, c in trace[:5]:
    print("pas", t, " réglage", q, " coût", c)
print("départ (1, 1) :", k, "étapes,", essais, "essais,",
      p.round(3), "coût", round(f(p), 5))
for d in ((8, 4), (9, 0.5), (0.5, 6)):
    p, k, essais, _ = adaptatif(d)
    print("départ", d, ":", k, "étapes,", p.round(3))
# changer d'unité : v = c * y, puis descendre avec le meilleur pas
def etapes(c):
    H = np.array([[0.5, 0.5/c], [0.5/c, 2/c**2]])
    l = np.linalg.eigvalsh(H)
    pas, q = 2/l.sum(), np.array([2.0, 4.0*c])
    for k in range(1, 1000):
        g = pentes((q[0], q[1]/c))
        q = q - pas*np.array([g[0], g[1]/c])
        if max(abs(q[0] - 4), abs(q[1]/c - 2)) < 0.01:
            return l[1]/l[0], pas, k
for c in (0.5, 1, 2, 4):
    r, pas, k = etapes(c)
    print(f"unité {c} : rapport {r:.2f}, pas {pas:.3f}, {k} étapes")
