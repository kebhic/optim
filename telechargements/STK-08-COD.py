# OPTIM, Gestion des stocks, chapitre 8 : suivi continu, suivi périodique. Données fictives.

from math import sqrt
K, h, d, sd, L, J, z = 5000, 300, 4, 2, 15, 300, 1.645
def cout(R, m):
    reserve = z * sd * sqrt(R + L)
    return K * J / R + m * h * (d * R / 2 + reserve)
for m in (1, 2, 3):
    R = min(range(5, 101), key=lambda R: cout(R, m))
    print(m, R, round(50 / sqrt(m), 1), round(cout(R, m)))
