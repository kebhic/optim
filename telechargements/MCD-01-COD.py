# OPTIM, Aide multicritère à la décision, chapitre 1 : poser un problème multicritère. Données fictives.

import numpy as np
X = np.array([[55, 20, 110, 4], [60, 22, 130, 6], [70, 30, 90, 7],
              [70, 10, 100, 8], [30, 22, 90, 4.0]])
sens = np.array([-1, -1, 1, 1])
poids = np.array([35, 25, 25, 15])
def somme(X, sens, poids):
    """Note de 0 à 1 par critère, puis moyenne avec les poids."""
    Y = X*sens
    notes = (Y - Y.min(0))/(Y.max(0) - Y.min(0))
    return notes @ poids/poids.sum()
def deux_fois(k):                       # on répète le critère k
    c = [0, 1, 2, 3, k]
    return somme(X[:, c], sens[c], poids[c])
for texte, s in (("quatre critères   ", somme(X, sens, poids)),
                 ("trajet deux fois  ", deux_fois(1)),
                 ("coût deux fois    ", deux_fois(0))):
    print(texte, s.round(2), "gagnant", "ABCDE"[s.argmax()])
def restantes(U):
    """Combien d'options ne sont dominées par aucune autre ?"""
    mieux = (U[:, None] >= U[None]).all(2)    # i au moins aussi bon
    return (mieux.sum(0) == 1).sum()          # seulement soi-même
g = np.random.default_rng(1)
for k in (1, 2, 4, 6, 10):
    m = np.mean([restantes(g.random((20, k))) for _ in range(2000)])
    print(k, "critères : il reste", round(m, 1), "options sur 20")
