# OPTIM, Gestion des stocks, chapitre 6 : le stock de sécurité. Données fictives.

from math import exp, log, lgamma, sqrt
from statistics import NormalDist
def poisson(m, k):
    return exp(-m + k * log(m) - lgamma(k + 1))
delais = range(12, 19)
loi = [sum(poisson(4 * L, k) for L in delais) / 7
       for k in range(300)]
m = sum(k * p for k, p in enumerate(loi))
s = sqrt(sum((k - m) ** 2 * p for k, p in enumerate(loi)))
print(round(m, 2), round(s, 2))
normale = NormalDist(60, sqrt(124))
for r in (60, 73, 79, 86):
    print(r, round(normale.cdf(r), 3), round(sum(loi[:r + 1]), 3))
