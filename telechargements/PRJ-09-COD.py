# OPTIM, Gestion de projet : PERT et CPM, chapitre 9 : choisir un portefeuille de projets. Données fictives.

import numpy as np
from scipy.optimize import milp, LinearConstraint
P = "SPTBMR"
cout = np.array([40, 50, 40, 20, 20, 10])
valeur = np.array([58, 69, 59, 25, 32, 17])
pers = np.array([2, 5, 4, 2, 4, 2])
def meilleur(budget=100, equipe=10, regles=()):
    """regles : des couples (coefficients, maximum)."""
    c = [LinearConstraint(cout, -np.inf, budget),
         LinearConstraint(pers, -np.inf, equipe)]
    c += [LinearConstraint(a, -np.inf, m) for a, m in regles]
    r = milp(-valeur, constraints=c, integrality=np.ones(6),
             bounds=(0, 1))
    garde = "".join(p for p, x in zip(P, r.x) if x > 0.5)
    return round(-r.fun), garde
def coef(**k):                     # coef(T=1, R=-1) : x_T - x_R
    return np.array([k.get(p, 0) for p in P])
print("budget 100          :", *meilleur())
print("le théâtre veut R   :",
      *meilleur(equipe=99, regles=[(coef(T=1, R=-1), 0)]))
print("9 personnes         :", *meilleur(equipe=9))
print("budget 110          :", *meilleur(110, equipe=99))
print("piscine obligatoire :",
      *meilleur(equipe=99, regles=[(coef(P=-1), -1)]))
