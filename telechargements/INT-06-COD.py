# OPTIM, Introduction à la recherche opérationnelle, chapitre 6 : le temps et les quantités entières. Données fictives.

from scipy.optimize import linprog
d, n = [10, 20, 15, 35], 4
c = [0] * n + [10] * n + [500] * n
eg = [[0] * 12 for _ in d]  # s[t] = s[t-1] + p[t] - d[t]
ma = [[0] * 12 for _ in d]  # p[t] <= 40 z[t]
for t in range(n):
    eg[t][t], eg[t][n + t] = 1, -1
    if t: eg[t][n + t - 1] = 1
    ma[t][t], ma[t][2 * n + t] = 1, -40
r = linprog(c, ma, [0] * n, eg, d, integrality=[0] * 8 + [1] * 4,
            bounds=[(0, None)] * 8 + [(0, 1)] * 4)
print("production :", r.x[:4].round(), " coût :", round(r.fun))
