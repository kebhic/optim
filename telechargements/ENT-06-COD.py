# OPTIM, Programmation en nombres entiers, chapitre 6 : le sac à dos. Données fictives.

import numpy as np
def regle(cout, gain, B):
    """Gain par million d'abord. Rend le gain et la limite."""
    total, reste, limite = 0, B, None
    for i in np.argsort(-gain / cout, kind="stable"):
        if cout[i] <= reste:
            total += gain[i]
            reste -= cout[i]
        elif limite is None:       # premier projet trop cher
            limite = total + gain[i] * reste / cout[i]
    return int(total), round(float(limite), 2)
def par_budget(cout, gain, B):
    """Meilleur gain pour chaque budget de 0 à B."""
    V = np.zeros(B + 1, dtype=int)
    for p, g in zip(cout, gain):
        V[p:] = np.maximum(V[p:], V[:B + 1 - p] + g)
    return V
def par_gain(cout, gain, B, K):
    """Tableau par gain, avec des gains arrondis à K près."""
    petit = gain // K
    W = {0: (0, 0)}                # gain arrondi : (coût, vrai gain)
    for p, g, v in zip(cout, gain, petit):
        for a, (c, vrai) in sorted(W.items(), reverse=True):
            n = (c + p, vrai + g)
            if n[0] <= B and n[0] < W.get(a + v, (B + 1, 0))[0]:
                W[a + v] = n
    return int(W[max(W)][1]), len(W)
cout = np.array([2, 2, 4, 6, 3])
gain = np.array([14, 12, 17, 21, 8])
print("règle et limite :", *regle(cout, gain, 10))
print("budgets 8 à 14 :", par_budget(cout, gain, 14)[8:].tolist())
print("gains arrondis à 5 près :", par_gain(cout, gain, 10, 5)[0])
r = np.random.default_rng(1)       # 40 projets, budget 1 000
cout = r.integers(20, 101, 40)
gain = cout + r.integers(0, 41, 40)
print("40 projets, règle et limite :", *regle(cout, gain, 1000))
print("meilleur gain :", par_budget(cout, gain, 1000)[-1])
for K in (1, 10, 30):
    g, cases = par_gain(cout, gain, 1000, K)
    print("arrondi à", K, ": gain", g, " colonnes", cases)
