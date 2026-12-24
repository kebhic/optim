# OPTIM, Gestion des stocks, chapitre 1 : pourquoi garder un stock. Données fictives.

from itertools import accumulate, permutations
A = [100, 150, 200, 300, 250, 200]
def depart(V, p=200):
    return max(0, *(b - p * t for t, b in
                    enumerate(accumulate(V), 1)))
S = {V: depart(V) for V in permutations(A)}
print(S[tuple(sorted(A))], max(S.values()),
      S[tuple(sorted(A, reverse=True))])

entree, sortie = [0, 0, 3, 4], [2, 5, 6, 10]
sejours = [b - a for a, b in zip(entree, sortie)]
stock = [sum(a <= t < b for a, b in zip(entree, sortie))
         for t in range(10)]
print(stock, sum(stock) / 10)
print(4 / 10 * sum(sejours) / 4)
