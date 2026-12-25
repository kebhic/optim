# OPTIM, Programmation linéaire : méthodes et sensibilité, chapitre 3 : l'algorithme du simplexe. Données fictives.

from fractions import Fraction as F
def simplexe(A, b, c, bland=False):
    m, n = len(A), len(c)
    T = [[F(v) for v in A[i]] + [F(i == j) for j in range(m)]
         + [F(b[i])] for i in range(m)]
    T.append([F(v) for v in c] + [F(0)] * (m + 1))
    base, vues = list(range(n, n + m)), []
    while True:
        if sorted(base) in vues:
            return "tourne en rond", len(vues)
        vues.append(sorted(base))
        net = T[m][:-1]
        if max(net) <= 0:
            return "gain " + str(-T[m][-1]), len(vues) - 1
        k = (next(j for j, r in enumerate(net) if r > 0) if bland
             else net.index(max(net)))
        q = [(T[i][-1] / T[i][k], base[i], i)
             for i in range(m) if T[i][k] > 0]
        if not q:
            return "gain sans limite", len(vues) - 1
        s = min(q)[2]
        T[s] = [v / T[s][k] for v in T[s]]
        for i in set(range(m + 1)) - {s}:
            T[i] = [u - T[i][k] * v for u, v in zip(T[i], T[s])]
        base[s] = k
d = F(1, 2)
essais = {
    "conserverie": ([[1, 2, 1], [1, 3, 2], [1, 3, 1]],
                    [40, 70, 80], [4, 9, 6]),
    "cube": ([[1, 0, 0], [4, 1, 0], [8, 4, 1]],
             [5, 25, 125], [4, 2, 1]),
    "cycle": ([[d, -11 * d, -5 * d, 9], [d, -3 * d, -d, 1],
               [1, 0, 0, 0]], [0, 0, 1], [10, -57, -9, -24])}
for nom, p in essais.items():
    print(nom, simplexe(*p), "| Bland", simplexe(*p, bland=True))
