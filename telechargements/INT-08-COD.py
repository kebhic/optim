# OPTIM, Introduction à la recherche opérationnelle, chapitre 8 : un projet complet. Données fictives.

from scipy.optimize import linprog
F, K = [200, 400, 250], [100, 100, 120]
C = [[1, 6, 5, 9], [5, 2, 3, 2], [7, 2, 2, 4], [15] * 4]
Q = [[24, 16, 24, 32], [30, 20, 30, 40], [36, 24, 36, 48]]
n = 3 + 3 * 16
def place(s, i, j):                 # i = 3 : tonnes perdues
    return 3 + 16 * s + 4 * i + j
c, ega, rhs, lim = [0] * n, [], [], []
c[:3] = F
for s in range(3):
    for j in range(4):
        ligne = [0] * n
        for i in range(4):
            ligne[place(s, i, j)] = 1
            c[place(s, i, j)] = C[i][j] / 3
        ega.append(ligne); rhs.append(Q[s][j])
    for i in range(3):
        ligne = [0] * n
        ligne[i] = -K[i]
        for j in range(4): ligne[place(s, i, j)] = 1
        lim.append(ligne)
r = linprog(c, lim, [0] * 9, ega, rhs,
            integrality=[1] * 3 + [0] * 48,
            bounds=[(0, 1)] * 3 + [(0, None)] * 48)
print("ouvrir A, B, C :", r.x[:3].round())
print("coût moyen :", round(r.fun))
