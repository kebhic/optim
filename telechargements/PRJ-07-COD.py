# OPTIM, Gestion de projet : PERT et CPM, chapitre 7 : ressources limitées. Données fictives.

import numpy as np
from scipy.optimize import milp, LinearConstraint
T = "ABCDEFGHIJ"
duree = dict(zip(T, (3, 4, 8, 2, 6, 5, 3, 2, 4, 1)))
besoin = dict(zip(T, (2, 1, 3, 1, 1, 2, 2, 3, 1, 1)))
liens = "AB AD BC BF BI CH DE EH FG GJ HJ".split()
def meilleur(K, horizon=32):
    """x[j, t] = 1 si la tâche j commence à la semaine t."""
    v = [(j, t) for j in T for t in range(horizon - duree[j] + 1)]
    v.append(("fin", 0))                 # la dernière inconnue : z
    n, regles = len(v), []
    def regle(coef, bas, haut=np.inf):
        regles.append(LinearConstraint(np.array(coef, float),
                                       bas, haut))
    debut = {j: np.array([t * (i == j) for i, t in v]) for j in T}
    z = np.array([i == "fin" for i, _ in v], float)
    for j in T:
        regle([i == j for i, _ in v], 1, 1)     # un seul début
        regle(z - debut[j], duree[j])           # la fin du projet
    for i, j in liens:                          # j attend i
        regle(debut[j] - debut[i], duree[i])
    for s in range(horizon):                    # K personnes
        regle([i != "fin" and besoin[i] * (t <= s < t + duree[i])
               for i, t in v], 0, K)
    r = milp(z, constraints=regles, integrality=1 - z)
    return round(r.fun), {j: round(r.x @ debut[j]) for j in T}
for K in (7, 6, 5, 4, 3):
    fin, debut = meilleur(K)
    print(K, "personnes :", fin, "semaines ",
          *[f"{j}{t}" for j, t in debut.items()])
