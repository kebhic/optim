# OPTIM, Gestion des stocks, chapitre 5 : classer les articles, ABC et XYZ. Données fictives.

from math import sqrt
v = [1800, 900, 360, 225, 100, 64, 36, 16, 9, 4]   # milliers de DA
N = 60
n = [1] * len(v)
while sum(n) < N:
    gains = [x / (2 * k * (k + 1)) for x, k in zip(v, n)]
    n[gains.index(max(gains))] += 1
stock = lambda n: 1000 * sum(x / (2 * k) for x, k in zip(v, n))
borne = 1000 * sum(map(sqrt, v)) ** 2 / (2 * N)
print(n)
print(round(stock(n)), round(borne), round(stock([6] * 10)))
