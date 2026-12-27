# OPTIM, Programmation en nombres entiers, chapitre 9 : programmes mixtes linéaires. Données fictives.

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
class Usine:
    """Variables : lots x, stocks s, décisions y."""
    def __init__(self, vente, lancer=120, garder=2, M=None, mini=0):
        self.d, n = np.array(vente), len(vente)
        M = np.broadcast_to(self.d.sum() if M is None else M, n)
        self.n, self.lignes = n, []
        self.c = np.r_[np.zeros(n), np.full(n, garder),
                       np.full(n, lancer)]
        for t in range(n):
            x, s, y = np.zeros((3, n))
            x[t], s[t] = 1, -1
            if t: s[t - 1] = 1              # le stock d'avant
            self.ligne(x, s, y, self.d[t], self.d[t])
            x, y = np.eye(n)[t], np.eye(n)[t]
            self.ligne(x, 0 * x, -M[t] * y, -np.inf, 0)
            self.ligne(x, 0 * x, -mini * y, 0, np.inf)
    def ligne(self, x, s, y, bas, haut):
        self.lignes.append((np.r_[x, s, y], bas, haut))
    def calcul(self, entier=True):
        n = self.n
        A, bas, haut = map(np.array, zip(*self.lignes))
        r = milp(self.c, constraints=LinearConstraint(A, bas, haut),
                 bounds=Bounds(0, np.r_[np.full(2 * n, np.inf),
                                        np.ones(n)]),
                 integrality=entier * np.r_[np.zeros(2 * n),
                                            np.ones(n)])
        return round(r.fun, 2), *np.split(r.x, 3)
    def coupes(self):
        """Ajoute les coupes violées. Rend leur nombre."""
        _, x, s, y = self.calcul(entier=False)
        nombre = 0
        for b in range(self.n):
            # reste[t] : ventes des semaines t à b
            reste = np.cumsum(self.d[b::-1])[::-1]
            S = np.flatnonzero(x[:b + 1] > reste * y[:b + 1] + 1e-7)
            if x[S].sum() > reste[S] @ y[S] + s[b] + 1e-6:
                u, v = np.zeros((2, self.n))
                u[S], v[S] = 1, -reste[S]
                self.ligne(u, -np.eye(self.n)[b], v, -np.inf, 0)
                nombre += 1
        return nombre
vente = [40, 50, 40, 60, 40]
for M in (2300, 230, [230, 190, 140, 100, 40]):
    print("M =", M, ": limite", Usine(vente, M=M).calcul(False)[0])
u = Usine(vente)
while k := u.coupes():
    print(k, "coupes : limite", u.calcul(False)[0])
z, x, *_ = u.calcul()
print("minimum :", z, " lots :", x.round() + 0)
for nom, options in (("au plus 90", dict(M=90)),
                     ("au plus 80", dict(M=80)),
                     ("au moins 60", dict(mini=60))):
    z, x, *_ = Usine(vente, **options).calcul()
    print(nom, ": minimum", z, " lots :", x.round() + 0)
