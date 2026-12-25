# OPTIM, Programmation linéaire : méthodes et sensibilité, chapitre 4 : deux phases et grand M. Données fictives.

from fractions import Fraction
def grand_M(A, b, C, d, c, M, nombre):   # A x <= b, C x >= d
    m, p, n = len(A), len(C), len(c); L = m + p
    T = []
    for i, (a, v) in enumerate(zip(A + C, b + d)):
        ecart = [(1 if i < m else -1) * (i == j) for j in range(L)]
        artif = [int(i == m + j) for j in range(p)]
        T.append([nombre(z) for z in a + ecart + artif + [v]])
    M = nombre(M)                        # gain - M * manque
    T.append([nombre(z) for z in c + [0] * (L + p + 1)])
    for j in [*range(n + L), -1]:
        T[L][j] += M * sum(T[i][j] for i in range(m, L))
    base = [*range(n, n + m), *range(n + L, n + L + p)]
    while max(T[L][:-1]) > 1e-9:
        k = T[L].index(max(T[L][:-1]))
        s = min((T[i][-1] / T[i][k], i)
                for i in range(L) if T[i][k] > 1e-9)[1]
        T[s] = [v / T[s][k] for v in T[s]]
        for i in set(range(L + 1)) - {s}:
            T[i] = [u - T[i][k] * v for u, v in zip(T[i], T[s])]
        base[s] = k
    x = [next((T[i][-1] for i in range(L) if base[i] == j), 0)
         for j in range(n)]
    gain = sum(u * v for u, v in zip(c, x))
    manque = sum(max(0, v - sum(q * w for q, w in zip(a, x)))
                 for a, v in zip(C, d))
    return (*map(float, x), "gain", float(gain),
            "manque", float(manque))
usine = ([[1, 2, 1], [1, 3, 2], [1, 3, 1]], [40, 70, 80],
         [[0, 1, 0], [1, 1, 0]], [5, 15], [4, 9, 6])
for M in (Fraction(1, 2), Fraction(3, 2), 3, 1000):
    print("M =", M, grand_M(*usine, M, Fraction))
petit = ([[1, 2], [1, 0]], [10, 6], [[1, 1]], [4], [2, 3])
print("exact", grand_M(*petit, 10**17, Fraction))
for M in (1e3, 1e17):
    print("arrondi, M =", M, grand_M(*petit, M, float))
