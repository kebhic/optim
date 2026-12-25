# OPTIM, Programmation linéaire : méthodes et sensibilité, chapitre 1 : formuler un programme linéaire. Données fictives.

from scipy.optimize import linprog
gain = [-6, -6, -4, -4]               # sauce (A, B), jus (A, B)
M = [[1, 0, 1, 0], [0, 1, 0, 1],      # tomates A, tomates B
     [-1, 3, 0, 0], [0, 0, -3, 1]]    # note de la sauce, du jus
r = linprog(gain, M, [30, 30, 0, 0])
print("deux mélanges :", r.x.round(1), "gain", round(-r.fun))
def cuve(a, b):
    note = (9 * a + 5 * b) / (a + b)
    prix = 6 if note >= 8 else 4 if note >= 6 else 0
    return prix * (a + b)
for b in (0, 10, 11, 20, 30):
    print("une cuve, B =", b, ": gain", cuve(30, b))
