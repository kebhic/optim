# OPTIM, Gestion de projet : PERT et CPM, chapitre 8 : plusieurs projets. Données fictives.

import numpy as np
from scipy.optimize import milp, LinearConstraint
T = "ABCDEFGHIJUVWXPQR"
duree = dict(zip(T, (3,4,8,2,6,5,3,2,4,1, 2,3,2,1, 3,5,2)))
besoin = dict(zip(T, (2,1,3,1,1,2,2,3,1,1, 2,3,2,1, 3,4,2)))
liens = """AB AD BC BF BI CH DE EH FG GJ HJ
           UV UW VX WX PQ QR""".split()
projets = {"école": "UVWX", "crèche": "ABCDEFGHIJ",
           "salle": "PQR"}
attente = {"école": 20, "crèche": 48, "salle": 20}
promis = {"école": 8, "crèche": 22, "salle": 30}
def meilleur(but, K=5, horizon=32):
    v = [(j, t) for j in T for t in range(horizon - duree[j] + 1)]
    v += [(p, 0) for p in projets] + [("pire", 0)]
    regles = []
    def regle(coef, bas, haut=np.inf):
        regles.append(LinearConstraint(np.array(coef, float),
                                       bas, haut))
    debut = {j: np.array([t * (i == j) for i, t in v]) for j in T}
    fin = {p: np.array([float(i == p) for i, _ in v])
           for p in [*projets, "pire"]}
    for j in T:
        regle([i == j for i, _ in v], 1, 1)      # un seul début
    for i, j in liens:                           # j attend i
        regle(debut[j] - debut[i], duree[i])
    for p, taches in projets.items():
        for j in taches:                         # fin du projet p
            regle(fin[p] - debut[j], duree[j])
        date = promis[p] if but == "dates" else 0
        regle(fin["pire"] - fin[p], -date)
    for s in range(horizon):                     # K personnes
        regle([i in duree and besoin[i] * (t <= s < t + duree[i])
               for i, t in v], 0, K)
    if but == "coût":
        c = sum(attente[p] * fin[p] for p in projets)
    else:
        c = fin["pire"]
    entier = np.array([float(i in duree) for i, _ in v])
    bas = np.array([-99.0 if i == "pire" else 0 for i, _ in v])
    r = milp(c, constraints=regles, integrality=entier,
             bounds=(bas, np.inf))
    return round(r.fun)
print("coût le plus bas        :", meilleur("coût"))
print("fin de tous les projets :", meilleur("fin"))
print("pire retard             :", meilleur("dates"))
